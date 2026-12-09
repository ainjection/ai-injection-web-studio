---
name: flat-to-3d
description: Turn an estate agent's 2D floor plan into a scroll-driven web page where the plan rises into a 3D dollhouse, then room buttons fly into each room. three.js, one HTML file, no 3D models. Use for "flat to 3D", "floor plan rises into 3D", "scroll floor plan page", "3D dollhouse from floor plan", or a listing-page add-on. Not a video generator (for floor-plan VIDEOS use floorplan-walkthrough).
---

# Flat to 3D (floor plan -> scroll dollhouse page)

Proven on a real two-bed top-floor flat listing. The format that works is the DOLLHOUSE + ROOM BUTTONS
view. Do NOT build a first-person walk-through: tested, it feels cramped and empty in small UK flats.

Idea from Samnang Aing's MIT repo github.com/Sam1983Aing/flat-to-3d. His 7 other techniques
and starter prompts are in `references/sam-starter-prompts/` (MIT, credit him; licence in that folder).
Some of his other public demo repos carry NO licence: study only, never copy their code.

## Steps (one listing)
1. Make a folder `<work-dir>/<property>-flat3d/`. Copy `template/index.html` there, and the agent's floor
   plan PNG as `plan.png` (one floor per page; a clean black-wall plan works best).
2. Walls: `python scripts/extract_walls.py plan.png walls.json` (path relative to this skill folder).
   Look at `walls_mask.png`: only walls should be white. Specks from dimension arrows are
   fine if small; drop rects < 14px in both directions that touch nothing.
   If text or fixtures survive, raise k (filter size) in the script.
3. Scale: S = pixels per metre = a room's pixel width / its stated metres (check two rooms).
   Set `S, IMG_W, IMG_H` in index.html.
4. Hand-place in PIXEL coords on plan.png (open it, read positions off it). Every coordinate in the
   template is an example from the test plan and must be replaced:
   - `// floors per room`: rect + wood / carpet / tile, matched to the listing photos
   - `// windows`: outer-wall gaps that are windows; front door gap + door
   - `// fixtures`: kitchen runs, bath, basin, WC from the plan; beds/sofa/table indicative
   - skylights (ceiling block), `ROOMS` = one rect per room button
   - header text: address, price, beds, sq m, agency line
5. Serve: `python -m http.server <free port>` (check the port is free first).
   Check `?p=0.2`, `?p=1`, `?room=<key>` for every room. Slice-check every frame.
6. Preview video for the user: a Playwright capture script (swiftshader) that drives
   `window.__p`, `__now`, `__room` on a fixed 40 ms clock. Run ONE browser only (parallel runs can be
   killed for low memory), ~2-3 s per frame. Stitch the frames with ffmpeg
   (`-pix_fmt yuv420p -movflags +faststart`).

## Rules
- Keep the on-page disclaimer: illustrative, room sizes follow the plan, furniture indicative.
  Never invent rooms or change the layout.
- No ceilings or slopes are modelled from the plan; stairs are level. Say so if asked.
- Known weak spot: white units on white walls (kitchen) barely read. Give units a darker
  plinth/handle line or a contrasting worktop edge. Furniture is still simple blocks;
  better furniture = next improvement.
- Going live (deploying the page publicly) only on the user's explicit go.
