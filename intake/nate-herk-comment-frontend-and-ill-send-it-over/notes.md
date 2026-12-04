# 5 free frontend tools for Claude ("Comment FRONTEND")
**Source:** Nate Herk (@nateherkai) · https://www.instagram.com/reel/DdT_OwyFeoj/ · intake 2026-12-04 (read in Chrome: caption + frames; no transcript)

**What it actually shows:** A 38-second countdown of five free tools for better AI-built frontends, summarised on a final card: **Taste, Impeccable, Playwright CLI, Awesome Design, img2threejs** (the card misspells the last one as "Image 23.js"). Frames show before/after redesigns, a design being edited directly in the browser, a DESIGN.md-style token sheet ("pulling design references... real websites") and the img2threejs GitHub page.

**Named things to verify (checked 2026-12-04):**
- **Impeccable**: `pbakaus/impeccable`, Apache-2.0, ~86k stars. One skill with 23 sub-commands (`craft`, `critique`, `audit`, `polish`, `bolder`, `quieter`, `distill`, `harden`, `document`, `extract`, `live` ...). It's a successor to Anthropic's `frontend-design`. One static scan flagged `reference/doctor.md` for telling the agent to skip permission prompts, so review it before installing.
- **Taste**: `Leonxlnx/taste-skill` (`design-taste-frontend`), MIT. Another anti-slop build skill with dials for variance, motion and density.
- **Awesome Design**: `VoltAgent/awesome-design-md`, about 70 DESIGN.md files extracted from real sites (Stripe, Linear, Vercel, Apple ...). You drop one in the project and the agent builds to that design system.
- **Playwright CLI**: browser automation for screenshot checks. site-design-kit already does this.
- **img2threejs**: `img2threejs/img2threejs`. Rebuilds an object from one reference image as procedural Three.js code.

**Engagement bait?** Yes ("Comment FRONTEND"), but the final card names all five.

**Verdict:** INSTALL Impeccable after review: it adds critique, audit and polish of *existing* pages, which site-design-kit doesn't do. FOLD awesome-design-md into site-design-kit's references. SKIP Taste (it would be a fourth overlapping build skill) and Playwright CLI (already covered). img2threejs: later, only if a job needs a 3D hero.
