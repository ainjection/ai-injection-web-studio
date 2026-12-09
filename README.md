# AI Injection Web Studio

Claude Code skills for building premium marketing sites, scroll-driven cinematic pages, walk-through property sites and 3D floor-plan pages, plus a final browser check before anything goes live.

## What it makes

Our own bookshop built as a walk-through site: every click is a short AI camera flight into the next space.

| | |
|---|---|
| ![Shopfront](assets/w-front.jpg) | ![Door flight](assets/w-door-flight.jpg) |
| The landing stage: a full-screen shopfront with one call to action (`cinematic-property-site`). | "Come inside" plays a camera flight through the doors (`cinematic-property-site`). |
| ![Lobby](assets/w-lobby.jpg) | ![Aisle flight](assets/w-aisle-flight.jpg) |
| The lobby, where hanging signs are the navigation (`cinematic-property-site`). | Choosing an aisle flies down it to the shelf (`cinematic-property-site`). |
| ![Shelf](assets/w-shelf.jpg) | ![Book detail](assets/w-book.jpg) |
| The shelf: real book covers on a lit shelf (`cinematic-property-site`). | Picking up a book opens its details and store link (`cinematic-property-site`). |

## Who it's for

- Freelancers and small agencies who build websites for local businesses and want a premium result without starting from a blank file.
- Marketers who want a landing page that feels like an experience rather than a brochure.
- Anyone selling property who wants a listing people actually explore: a site where every click is a camera move between rooms.

You describe the business or drop in a folder of photos; Claude asks a few focused questions, builds the site, checks it at desktop and phone sizes, and tells you what it verified.

## Skills

| Skill | What it does | Needs |
|---|---|---|
| `build-premium-website` | Builds a single-page animated marketing site (React 19 + Vite + Tailwind + GSAP) for any industry. Runs an intake interview, then builds nine sections (hero, interactive feature cards, stats, sticky-stack process, services grid, trust badges, contact form, footer) and re-skins the signature animation to the industry. Ships with a complete reference app (a fictional Danish plumbing firm) to copy patterns from. | Node.js, npm. Unsplash images (free to use). |
| `scroll-craft` | Plans and builds scroll-driven cinematic landing pages: visitor journey, page grammar, one emotional peak, a bespoke signature move, layered heroes and separate mobile composition. Includes a scroll engine, encoding scripts and a screenshot verifier that checks desktop, mobile and reduced-motion states. | Node.js, ffmpeg, playwright-core + Chrome. Optional asset generation through kie.ai (paid) or another image/video generator (usually paid). |
| `flat-to-3d` | Turns a 2D floor plan into a single-file scroll page where the plan rises into a 3D dollhouse, then room buttons fly the camera into each room. three.js, no 3D models needed. | A browser; three.js from a CDN; ffmpeg for preview videos |
| `hallmark-audit` | Final check on any page before it goes live: runs the Hallmark linter at 8 screen widths and reports only what a visitor would notice. | Node.js, [Hallmark](https://github.com/Nutlope/hallmark) (MIT) and puppeteer-core |
| `cinematic-property-site` | Turns a property listing into a full-screen walk-through site: four arrows, every press plays a 10-second AI camera flight into the next room, the sound changes as you move. Adds a viewing request form, full listing slide-in, rooms map and share preview. Includes the page template, download/loop/audio scripts, a Playwright QA script and a written playbook. | Python 3, ffmpeg, Playwright (Python). Higgsfield (paid) for MiniMax H3, Kling or Seedance clips. Formsubmit for the viewing form. Vercel or any static host. |

Every skill that can spend money on generation tells Claude to confirm the prompt and cost with you first.

## Install

Copy the folders from `skills/` into your Claude Code skills folder, then restart Claude Code.

macOS / Linux:

```sh
git clone <this-repo-url> ai-injection-web-studio
mkdir -p ~/.claude/skills
cp -R ai-injection-web-studio/skills/* ~/.claude/skills/
```

Windows (PowerShell):

```powershell
git clone <this-repo-url> ai-injection-web-studio
New-Item -ItemType Directory -Force "$env:USERPROFILE\.claude\skills" | Out-Null
Copy-Item -Recurse -Force .\ai-injection-web-studio\skills\* "$env:USERPROFILE\.claude\skills\"
```

Then ask for what you want, for example "build a premium website for a bakery", "make a scroll craft page for my coffee brand", "cinematic property site from this folder of photos", "flat to 3D from this floor plan" or "hallmark this page".

## Tools used

Several skills here generate images and video through Higgsfield. [Get Higgsfield here](https://higgsfield.ai?fpr=robert-284fc7). New accounts through this link can get a discount.

Affiliate disclosure: this is an affiliate link. We may earn a commission if you sign up, at no extra cost to you.

## Requirements

Tools:
- Node.js 18+ and npm (`build-premium-website`, `scroll-craft`).
- Python 3.10+ with `playwright` and `Pillow` (`cinematic-property-site`). Run `python -m playwright install chromium` once.
- `playwright-core` (run `npm i playwright-core` inside each build folder) plus an installed Chrome or Chromium, for the `scroll-craft` verification scripts.
- ffmpeg and ffprobe on your PATH (`scroll-craft`, `cinematic-property-site`).
- Vercel CLI if you want to deploy previews the way the skills describe (any static host works).

Paid services (only needed if you generate assets rather than using real photos and footage):
- Higgsfield (paid): MiniMax H3, Kling and Seedance video clips for `cinematic-property-site`.
- kie.ai (paid): optional image and video generation for `scroll-craft`. Set `KIE_AI_API_KEY` in your environment or in a `.env` file at your project root.

## Credits

- `flat-to-3d` takes its idea and starter prompts from [Sam1983Aing/flat-to-3d](https://github.com/Sam1983Aing/flat-to-3d) by Samnang Aing (MIT); the licence is kept with the starter prompts.
- `hallmark-audit` runs [Hallmark](https://github.com/Nutlope/hallmark) by Together AI (MIT). It is a separate install and is not included here.
- `scroll-craft` is adapted from [nateherkai/scroll-craft](https://github.com/nateherkai/scroll-craft) by Nate Herk, MIT licence. The original licence and changelog are kept in `skills/scroll-craft/`. Our changes are a short set of adaptation notes at the top of its `SKILL.md`.

## Licence

MIT, see [LICENSE](LICENSE). The `scroll-craft` folder carries its own MIT licence from its original author.

---

Built by AI Injection. If you want to see how these skills are used on real client work, and pick up new ones as they are built, join the AI Injection community on Skool: https://www.skool.com/ai-injection-4241
