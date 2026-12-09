# The Cinematic Property Site Playbook

**How we built the first one - and how to build the next one in an afternoon.**
AI Injection

---

## 1. What it is

A property website that behaves like a film you can steer. The whole screen is video. Four arrows. Press one and a real ten-second camera flight carries you into the next room — through the oak doors, up the staircase, off the balcony and down onto the pool. The music shifts as you move. A quiet button in the corner opens the listing sheet (stats, twenty photographs, floor plans) and another lets a buyer request a viewing.

First build: 13 rooms, 40 flights (21 generated, 19 reversed). Higgsfield, Kling, Seedance and MiniMax H3 are all paid; confirm the prompt and cost with the user before any paid generation.

What it is **not**: a scrolling page with videos in it (we built that first — rejected), or a photo with clickable hotspots (built that second — rejected). The thing people react to is that *every press is a camera move*, and that nothing on screen looks like a website.

## 2. The parts

| Part | What it is | Made with | Cost |
|---|---|---|---|
| Room stills | one hero image per room, from the real photos | real photo, or Nano Banana Pro edit of a real photo | free to low (paid if edited) |
| Room loops | 12s silent video that plays while you stand in a room | Kling 3.0 (6s, sound off) → ping-pong loop in ffmpeg | paid, one short clip each |
| Flights | 10s camera move from room A to room B | **MiniMax H3**, start frame = A, end frame = B | paid, one 10s clip each |
| Reverse flights | going back the way you came | the same clip reversed in ffmpeg | free |
| Sound | H3 generates an audio bed with every flight | kept from the original download; rooms borrow the arriving flight's track | free |
| The page | one `index.html`, two stacked `<video>` layers, glass panels | template in the skill | — |
| Hosting | static site, unlisted URL | Vercel | free |

## 3. Before you generate anything — the room graph

Ten minutes on paper saves a lot of credits. Choose 10-14 rooms and draw arrows between them. Each arrow is a flight you will pay for, so:

- **Up** always means deeper into the house or skyward (foyer → living, stairs → landing, pool → aerial). **Down** means back.
- 2-4 exits per room. Every room reachable. Start from the aerial.
- Only draw the *forward* direction. The reverse is free.
- 13 rooms needed 21 flights on the first house. That's the budget.

For each arrow write **one sentence of camera grammar** that names real things at both ends:

> "The camera rises up the curved staircase, following the iron railing, climbing to the upper floor and settling on the landing under the round glass dome, looking down over the curved railing."

That sentence goes into the prompt. Vague moves ("fly to the bedroom") produce invented rooms.

## 4. Generating the flights

Model: **MiniMax H3** on Higgsfield (`minimax_h3`). 10 seconds, 16:9, 2K. Start image = the room you are leaving, end image = the room you are arriving in. We tested Seedance 2.0 head-to-head: Seedance keeps the façade truer but is softer and costs roughly twice as much; H3 is sharper. Both invent about a second of "in-between" space — that is the price of the trick and buyers don't notice it at 1.15× playback.

The prompt that worked, every time:

> One continuous camera move, luxury real estate walkthrough. *{your camera sentence}*, exactly as in the final frame. Fast, fluid, gimbal-stabilised, no cuts, no warping, architecture stays consistent throughout.

Submit as one batch (21 flights ≈ 12 minutes). Download the **originals** — they carry the audio. Check each one against a six-frame strip: wrong end frame, warped railings, a mouse cursor baked in, a room that doesn't exist. Re-roll only those.

## 5. The rooms themselves

While you wait for flights, make the loops. From each room still, a 6-second Kling 3.0 clip (sound off, standard). Then ffmpeg plays it forwards and backwards joined together — a 12-second loop that never jumps. Save a first-frame JPG next to it; the page shows that instantly while the video loads (no black flash).

Real photos beat generated stills for the loop source. When a room only exists as a wide agency shot, Nano Banana Pro *with the real photo attached as reference* makes a usable still for a few credits. Never text-to-image from nothing — it hallucinates a different house.

## 6. Sound — the lesson we paid for

The flights already have music and ambience. We lost it once because the download script had `-an` (strip audio) in it and nobody probed the originals. Rule now: **before you say a clip is silent, probe the raw download, not the transcode.**

Room loops are silent by nature (they're stitched from short clips), so each room borrows the soundtrack of the flight that arrives there, looped with a soft fade. Result: the music changes every time you move, which is exactly the feel we were after. Browsers won't play sound until someone clicks, so it starts on the first arrow press; a "Sound on/off" pill sits next to the price and remembers the choice.

## 7. The page

One HTML file. Two `<video>` layers stacked; the page cross-fades between them. Pressing an arrow:

1. fetches the flight clip as a blob (it's fully downloaded before it ever plays — that's what fixed the stutter),
2. plays it at 1.15× on the hidden layer, fades it in, fades the old room's volume out,
3. when it ends, loads the destination room's loop underneath and fades to it,
4. shows the room's title and one true fact, lights the arrows that lead somewhere, updates the breadcrumb ("Upper floor · Primary suite · 12 of 13").

The neighbouring flights are pre-fetched while you stand in a room, so the next press is instant.

Design: black stage, Cormorant Garamond titles, Inter captions in tracking-wide uppercase, a dark gradient across the top so the address and price stay readable over bright skies. Every panel is frosted glass (22px blur over 72% black). No white boxes anywhere.

## 8. The conversion layer (what turns a film into a listing)

- **Request a viewing** — pill button top right. Glass form: name, email, phone, preferred date, message. Posts to Formsubmit → lands in the inbox. Also repeated at the bottom of the listing sheet.
- **Full listing** — slide-in from the right: six stat tiles, two paragraphs, all photographs (tap to enlarge), floor plans with captions, documents list, viewings note.
- **Rooms** — the house by floor. "You are here" on the current room. Tap any room to fly there.
- **Share preview** — `og:image` pointing at the front-of-house photo so the link shows a picture and the price in WhatsApp/iMessage instead of a grey box.
- **Mobile** — the three buttons move to a bottom bar; the walkthrough is untouched.

For a demo: no agent names (the originals are on the floor plans — don't surface them). For a client: agent block, phone, brochure PDF, MLS link.

## 9. Checking it before anyone else sees it

Screenshots, desktop and phone, with every panel open, taken by a script — then *look at them*. Things this caught on the first build: the breadcrumb sitting on top of the price, the mobile header wrapping to three lines, the rooms list showing each name twice, a fade that pushed the volume above 100% and threw errors. Then probe two flights and two loops for an audio stream. Then deploy.

## 10. Deploying and sharing

`vercel --prod --yes` from the site folder, then point the friendly alias at the new deployment — it does **not** move by itself. Hard-refresh after a media change; the site tells browsers to cache media for a year. The URL is unlisted: share it with anyone, nobody finds it by searching.

## 11. Numbers

| | |
|---|---|
| Rooms | 13 |
| Flights generated | 21 (+21 reverse, free) |
| Generation spend | paid; the Seedance route costs roughly twice the H3 route - price it with your provider first |
| Wall-clock | ~1 day first time; ~3 hours with the skill |
| Media on disk | ~200 MB deployed |
| Page code | ~350 lines |

## 12. Round two ideas (not built)

Swipe gestures on phone · "Watch the film" auto-tour for people who won't press arrows · pinch-zoom gallery · directed 10s H3 room loops (paid) to replace the ping-pongs · brochure PDF from the same photos and plans.

---

*Rebuild with:* `/cinematic-property-site <folder of photos + listing.md>` — the skill carries the page template, the scripts, the prompts that worked and this document.
