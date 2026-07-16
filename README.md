# Hope For Hearing

The website for Hope For Hearing, a student-led nonprofit raising funds and
awareness for hearing loss across Canada, in support of Sunnybrook's Cochlear
Implant Program.

## What's here

A static website — plain HTML, styled with Tailwind CSS (loaded from a CDN), with
all images stored locally in `assets/images/`. No build step or server is needed
to view or host it.

| Page | File |
| --- | --- |
| Home | `index.html` |
| Our Mission | `about.html` |
| Executive Team | `team.html` |
| More on Hearing Loss | `hearing-loss.html` |
| Chapters | `chapters.html` |
| Highlights | `highlights.html` |
| Contact | `contact.html` |

## Viewing it locally

Open `index.html` in any web browser.

## Hosting it

Because it's a fully static site, it can be published on any static host
(GitHub Pages, Netlify, Vercel, or traditional web hosting) by uploading these
files as-is.

## Authoring tools (optional)

The pages are generated from `build.py`, and `download_assets.py` is a one-time
helper that saved the images into `assets/images/`. These are for regenerating
the site and are **not** required to host it — the `.html` files are the
finished product.
