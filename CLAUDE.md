# Helle Aaen Keramik

A personal portfolio website for ceramic artist Helle Aaen, to be deployed at helleaaen.dk.

The site is not a webshop. It is an inspiration site where visitors can browse her work and contact her to commission similar pieces.

## Project goal

Present Helle Aaen as a ceramic artist and showcase her creations. She should be able to log in and manage her own items without developer help.

## Language

Danish throughout — all user-facing text, templates, and admin labels.

## Site structure (one-pager)

Everything lives on the front page (`/`, `core.views.index`, `templates/core/index.html`). The menu links to anchors:

| Section | Anchor | Description |
|---------|--------|-------------|
| Hero | (top) | Tagline and the featured item (the one marked "Vis på forsiden", otherwise the newest) |
| Værker | `#galleri` | Grid of items, filterable by category. Clicking an item opens a large view with a "Spørg til dette stykke" mail button |
| Bestil | `#bestil` | How commissions work, in three steps |
| Om Helle | `#om` | Quote, bio and photos |
| Kontakt | `#kontakt` | Phone, mail, Instagram — no contact form |

There are no separate gallery or contact pages.

## Apps

- **core** — front page view, base templates, item, category and site settings models
- **accounts** — custom user (CustomUser extends AbstractUser)

No additional apps. Keep everything in core rather than creating a gallery app.

## Item model (`core.Item`, shown as "Værk" in admin)

| Field | Type | Notes |
|-------|------|-------|
| title | CharField | Name of the piece |
| price | DecimalField | Indicative price in whole DKK (no decimals) |
| image | ImageField | One image per item. New uploads are auto-rotated, resized to max 1600 px and saved as JPEG in `Item.save()` |
| category | ForeignKey → Category | Grouping (e.g. fade, dyr, pynt) |
| is_sold | BooleanField | Sold items remain visible, marked "Solgt" |
| is_featured | BooleanField | Hero image on the front page. Only one at a time (enforced in `save()`) |
| is_hidden | BooleanField | Hides the item from the site without deleting it |
| created_at | DateTimeField | auto_now_add |

## Category model

| Field | Type | Notes |
|-------|------|-------|
| name | CharField | |
| slug | SlugField | Generated from the name, hidden in admin |

## Site settings (`core.SiteSettings`, "Indstillinger" in admin)

A single row (pk=1) with phone, email, Instagram URL, a line shown under the contact details, and the quote and bio text for "Om Helle". Available in all templates as `site` via `core.context_processors.site_settings`.

## Auth / admin

- Helle logs in via `/admin/` to add, edit, hide and delete her items and edit the site settings
- CustomUser is already set up in the accounts app
- Helle's user should be staff (not superuser) and in the group **Keramiker**, which is created automatically after `migrate` (see `core/apps.py`) and only grants access to Værker, Kategorier and Indstillinger
- She is not technical: keep admin labels and help texts in plain Danish, and hide anything she does not need

## Style

- Colourful and playful, matching the ceramics — glaze colours (cream, sun yellow, turquoise, coral, leaf green, plum) defined as CSS variables in `templates/main.html`
- Chunky ink outlines, rounded shapes, slightly tilted cards, wavy section dividers (`templates/core/_wave.html`)
- Bootstrap 5 as CSS foundation (grid, navbar); custom classes for the rest
- No heavy JavaScript frameworks
- Fonts: Fraunces for headings, Nunito for body text (Google Fonts)

## Migrations

Never run migrations. When migrations are needed, prompt the user to run them and tell them exactly which command to run.

## Collaboration style

Ask many questions before starting a task. It is better to clarify upfront than to build the wrong thing.

## Tech stack

- Django 6.x
- SQLite (development) — swap to PostgreSQL for production
- Bootstrap 5.3 (CDN)
- Pillow for image handling
- Deployment target: helleaaen.dk (host TBD)
