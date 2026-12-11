"""Full-page screenshots after scrolling through (so scroll reveals have fired), plus a reduced-motion shot.

Usage: python fullpage.py <html> <outdir>

Saves full-desktop.png, full-mobile.png and full-reduced-motion.png, and reports per shot:
page height, horizontal overflow, real console errors, and blocked network loads.
Blocked loads (CDN or media hosts the sandbox can't reach) are listed apart from real errors,
so a cloud session doesn't mistake "couldn't download GSAP here" for a broken page.
"""
import sys, time
from pathlib import Path
from playwright.sync_api import sync_playwright

NET_MARKERS = ("net::ERR", "Failed to load resource", "ERR_CONNECTION", "ERR_NAME_NOT_RESOLVED", "ERR_TUNNEL", "403", "407")

SHOTS = (
    # name, width, height, mobile, reduced motion
    ("full-desktop", 1440, 900, False, False),
    ("full-mobile", 390, 844, True, False),
    ("full-reduced-motion", 1440, 900, False, True),
)


def launch(p):
    # Real Chrome on Noah's PC if present; plain Playwright Chromium everywhere else (cloud, fresh installs).
    try:
        return p.chromium.launch(channel="chrome")
    except Exception:
        return p.chromium.launch()


def main():
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    page_path = Path(sys.argv[1]).resolve()
    out = Path(sys.argv[2]); out.mkdir(parents=True, exist_ok=True)
    any_blocked = False
    with sync_playwright() as p:
        b = launch(p)
        for name, vw, vh, mobile, reduced in SHOTS:
            ctx = b.new_context(viewport={"width": vw, "height": vh}, device_scale_factor=1,
                                is_mobile=mobile, has_touch=mobile,
                                reduced_motion="reduce" if reduced else "no-preference")
            pg = ctx.new_page()
            errs, blocked = [], []
            pg.on("console", lambda m: (blocked if any(k in m.text for k in NET_MARKERS) else errs).append(m.text)
                  if m.type == "error" else None)
            pg.on("pageerror", lambda e: errs.append(f"uncaught: {e}"))
            pg.on("requestfailed", lambda r: blocked.append(f"{r.url} ({r.failure})"))
            try:
                pg.goto(page_path.as_uri(), wait_until="networkidle", timeout=30000)
            except Exception:
                pg.goto(page_path.as_uri(), wait_until="load")  # blocked hosts can stall networkidle
            time.sleep(2.5)
            h = pg.evaluate("document.documentElement.scrollHeight")
            for y in range(0, h, vh // 2):
                pg.evaluate(f"window.scrollTo(0,{y})"); time.sleep(0.25)
            time.sleep(1.2)
            pg.evaluate("window.scrollTo(0,0)"); time.sleep(0.6)
            overflow = pg.evaluate("document.documentElement.scrollWidth > window.innerWidth")
            pg.screenshot(path=str(out / f"{name}.png"), full_page=True)
            print(f"{name}: height {h} | overflow {overflow} | console errors {errs or 'none'}")
            if blocked:
                any_blocked = True
                print(f"  blocked loads (not page bugs; check on the live page): {sorted(set(blocked))}")
            ctx.close()
        b.close()
    if any_blocked:
        print("NOTE: some resources could not load here. Anything that depends on them is NOT checked.")


if __name__ == "__main__":
    main()
