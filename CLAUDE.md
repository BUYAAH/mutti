# Helle Aaen Keramik

A personal portfolio website for ceramic artist Helle Aaen, to be deployed at helleaaen.dk.

The site is not a webshop. It is an inspiration site where visitors can browse her work and contact her to commission similar pieces.

## Project goal

Present Helle Aaen as a ceramic artist and showcase her creations. She should be able to log in and manage her own items without developer help.

## Language

Danish throughout — all user-facing text, templates, and admin labels.

## Site structure (multi-page)

| Page | URL | App | Description |
|------|-----|-----|-------------|
| Forside | `/` | core | Artist presentation — photo, short bio, welcome text |
| Galleri | `/galleri/` | core | Grid of ceramic items, filterable by category |
| Kontakt | `/kontakt/` | core | Phone number and email address only — no contact form |

## Apps

- **core** — forside, galleri og kontakt views, base templates, ceramic item and category models
- **accounts** — custom user (CustomUser extends AbstractUser)

No additional apps. Keep everything in core rather than creating a gallery app.

## Ceramic item model (gallery app)

| Field | Type | Notes |
|-------|------|-------|
| title | CharField | Name of the piece |
| note | TextField | Description / inspiration text |
| price | DecimalField | Indicative price in DKK |
| image | ImageField | One image per item |
| category | ForeignKey → Category | Grouping (e.g. skåle, vaser, figurer) |
| is_sold | BooleanField | Sold items remain visible, marked "Solgt" |
| created_at | DateTimeField | auto_now_add |

## Category model

| Field | Type |
|-------|------|
| name | CharField |
| slug | SlugField |

## Auth / admin

- Helle logs in via `/admin/` to add, edit, and delete her items
- CustomUser is already set up in the accounts app
- Only one user needed (Helle herself)

## Style

- Minimalist and warm — think natural clay tones, generous whitespace
- Bootstrap 5 as CSS foundation
- No heavy JavaScript frameworks
- Fonts: consider a clean serif for headings (e.g. Google Fonts)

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
