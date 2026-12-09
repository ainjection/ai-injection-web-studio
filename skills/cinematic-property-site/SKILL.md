---
name: cinematic-property-site
description: Build a "walk through the house" cinematic property website - a full-screen looping video stage where every arrow press plays a 10s AI fly-through into the next room, with a Request-a-viewing form, full-listing slide-in (stats, photos, floor plans), rooms map, share preview and per-room sound. Use when the user says "cinematic property site", "walk-through website", "fly-through house site", or wants a property listing turned into an interactive video experience.
argument-hint: [property folder with photos + listing facts, or address]
---

# Cinematic Property Site (arrow-navigated fly-through house)

You build a walkthrough site with **no cards and no scrolling - four arrows, every move is a real 10-second camera flight between rooms, and the sound changes as you move**, plus a conversion layer (viewing form, listing sheet, rooms map). Everything lives in ONE `index.html` + a `media/` folder, deployed as a static site (Vercel or any static host).

Files in `${CLAUDE_SKILL_DIR}`:
- `templates/index.html` - a finished example page (a fictional estate, "The Oak House"). Copy it, edit `ROOMS`, the listing panel copy/stats, OG tags, and the form email. Do not rewrite the engine.
- `templates/vercel.json` - clean URLs + 1-year immutable cache on `/media/*`.
- `scripts/fetch_fly.py` - downloads finished fly-throughs (`results.json` = `{edge: url}`) to `raw/` and transcodes to 720p **with audio**.
- `scripts/build.py` - injects the `FLY` set (which edge clips exist) into `index.html`. Run after adding/removing clips.
- `scripts/make_loops.py` - silent ping-pong room loop + poster jpg from a short clip.
- `scripts/add_audio.py` - loudnorm raw audio -> `media/aud/`, mux into fly clips -> `media/fly3/`, loop arrival-edge audio under each room -> `media/loops/`.
- `scripts/qa_shots.py` - Playwright screenshots desktop + mobile, opens every panel, jumps a room, reports console errors.
- `reference/edges-example.json` - 21 camera-move prompts that worked on a real build. Copy the grammar.
- `reference/room_audio-example.json` - room -> edge audio map example.
- `reference/playbook.md` - the full written playbook.

## Design decisions that worked (keep them)
- Fluid autoplay video, **not** scroll-scrub, **not** hotspot cards. Both were built and rejected first.
- Arrows only (left/right/up/down), surprise navigation, same transition feel every time, 10s clips not 5s.
- **MiniMax H3** (via Higgsfield, paid) for flights - sharper. Seedance 2.0 (paid) keeps facades truer if H3 drifts, but is softer and costs roughly twice as much.
- Glass panels (blur 22px, rgba(8,8,10,.72)) for all UI. Cormorant Garamond + Inter. Black stage.
- Sound on by default after first interaction, toggle next to the price.
- Demo sites: strip agent names/brokerage; listing facts only. Real client sites: add agent block + real listing/brochure links.

**Paid generation:** Higgsfield, Kling, Seedance and MiniMax H3 all cost credits. Confirm the prompt and cost with the user before any paid generation.

## Workflow

### 0. Inputs (ask only if missing)
- 15-25 real listing photos (>=1200px) in a folder -> `<output-dir>/<slug>-media/real/NN.jpg`.
- Floor plans + site plan if they exist.
- Listing facts as `listing.md`: price, beds/baths, sq ft, lot, year, 10-15 true-to-property one-line facts (these become room captions).
- Where viewing requests should go (email), sent via Formsubmit.

### 1. Room graph (paper first, 10 minutes)
Pick 10-14 rooms. Each room = one real photo (or an image edit made FROM a real photo - never pure text-to-image, it hallucinates a different house). Write `ROOMS`:
```js
pool: { eyebrow:"The pool", title:"Headline for this room", text:"...", left:"cabana", up:"aerial", down:"sunroom", right:"front" }
```
Rules: every room reachable; `up` = go deeper/upstairs/skyward, `down` = back the way you came; 2-4 exits per room; the START room is the aerial. Save the edge list as `edges.json` (`{from,to,move}`) - about 1.5 edges per room; reverse directions are NOT generated, they reuse the forward clip's audio and a reversed video.

### 2. Room stills + loops
- Upload each room still to your video provider and keep the ids in `media_ids.json`.
- Room loop = 6s clip from the still (Kling 3.0 standard, sound off - locks the first frame hardest; Seedance 2.0 if you want more motion; both paid) -> `scripts/make_loops.py clip.mp4 <room>` -> silent ping-pong `media/<room>.mp4` + poster `media/<room>.jpg`.
- Free alternative: cut 2-3s shots from the agency's own tour video into loops (fine for a demo, NOT for a client deliverable - licensing).

### 3. Fly-throughs (the product)
For each edge in `edges.json`, submit a batch video job (on Higgsfield: `generate_video_batch`) with:
- `model: minimax_h3`, `duration: 10`, `aspect_ratio: 16:9`, `resolution: 2K`
- `medias`: `start_image` = FROM room still, `end_image` = TO room still
- If the provider pushes an upsell preset that blocks submission, decline it explicitly (Higgsfield: `declined_preset_id`).
- Prompt template (proven):
  > One continuous camera move, luxury real estate walkthrough. **{move}**, exactly as in the final frame. Fast, fluid, gimbal-stabilised, no cuts, no warping, architecture stays consistent throughout.
  `{move}` = one sentence of concrete camera grammar naming real features at both ends (see `reference/edges-example.json`). A batch of 21 takes about 12 minutes.
- Wait for the jobs -> write `results.json` `{edge: url}` -> `python scripts/fetch_fly.py` -> check the QA strips in `qa/fly-*.jpg` (look for: invented rooms, warped railings, cursor/UI baked in, a wrong end frame). Re-roll only the bad edges.
- Build the reverse clips into `media/fly2/`: forward = copy, reverse = `ffmpeg -i fwd.mp4 -vf reverse -an ...` (both directions must exist as real files - the page fetches each flight to a blob before playing, so there is never a stutter).
- `python scripts/build.py` to inject the FLY set.

### 4. Sound (do this BEFORE anyone hears silence)
H3/Seedance clips **come with an audio bed**. `fetch_fly.py` keeps it; never add `-an` to a transcode. Then `python scripts/add_audio.py` with `room_audio.json` = room -> the edge whose audio plays while you stand there (the arriving flight). The page unmutes on the first arrow press, fades on every switch, toggle = `#snd`.

### 5. Conversion layer (edit the template)
- OG tags: `og:image` = absolute URL of the front-of-house jpg (1280x720). Without it the link is a grey card in messaging apps.
- Listing panel: stat tiles, 2 paragraphs, `media/photos/NN_t.jpg` (900px thumbs) + `NN.jpg` full for the lightbox, `media/plans/N_t.jpg` + full. Make thumbs with PIL (`quality=80`).
- Rooms panel: three `<ul class="rooms" data-rooms="...">` groups (Grounds / Ground floor / Upper floor). Breadcrumb shows `floor · room · n of N`.
- Form: Formsubmit ajax endpoint (replace `hello@example.com`), `_subject`, honeypot `_honey`. The first submission to a new email needs the Formsubmit activation click in that inbox.
- Mobile: the three buttons drop to a bottom bar automatically (`@media (max-width:640px)`).

### 6. QA gate (mandatory, before the user sees it)
`python -m http.server 8799` in the site root, then `python scripts/qa_shots.py`. Look at every PNG: header legible over bright sky, panels open, "You are here" marks the right room, mobile bottom bar fits, `ERRORS: []`. Then `ffprobe` two fly3 clips and two loops for an `aac` stream.

### 7. Deploy
```
cd <your-site>  &&  vercel --prod --yes
vercel alias set <Production URL it printed> <slug>.vercel.app     # the alias does NOT move by itself
curl -s https://<slug>.vercel.app/v3/ | grep -c "Request a viewing"
```
`.vercelignore` must exclude `qa`, `raw`, `src`, superseded `media/fly*`/silent loops, or the upload is >300 MB. New Vercel projects on a hobby team may get deployment protection - turn it off in project settings if the alias returns 401.

## Costs
The flights are the bulk of the spend: roughly 1.5 paid 10s clips per room, plus one short paid clip per room loop and re-rolls. A 13-room house is 21 flights + 13 loops. Check your provider's current per-clip prices, multiply out, and confirm the total with the user before generating.

## Known failure modes
- "No audio" claimed from a transcode -> probe `raw/` and grep the pipeline for `-an` first.
- Blob fetch of a 3 MB flight on slow Wi-Fi shows the breathing-arrow loading state for 2-4s - acceptable; do not swap to streaming (that is what stuttered).
- Reverse playback via `playbackRate < 0` is not supported in Chrome - that is why reverse clips are pre-rendered.
- Headless Chrome for screenshots: `--autoplay-policy=no-user-gesture-required`; never `--virtual-time-budget`.
