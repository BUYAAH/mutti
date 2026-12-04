# Status — Helle Aaen Keramik

_Sidst opdateret: 4. december 2026_

## Kort fortalt

Siden er **live** på https://www.helleaaen.dk og kører på PythonAnywhere (EU).
Domæne, DNS, HTTPS, statiske filer og uploadede billeder virker.

## Hosting (PythonAnywhere)

| Hvad | Værdi |
|------|-------|
| Konto | `BUYAAH` (eu.pythonanywhere.com) |
| Projektmappe | `/home/BUYAAH/mutti` |
| Web-app domæne | `www.helleaaen.dk` |
| Database | SQLite (`db.sqlite3` i projektmappen) |
| HTTPS | Let's Encrypt (fornyes automatisk) + "Force HTTPS" slået til |

**Static files-mappings (fanen Web):**

| URL | Directory |
|-----|-----------|
| `/static/` | `/home/BUYAAH/mutti/staticfiles` |
| `/media/` | `/home/BUYAAH/mutti/media` |

**`.env` på serveren** (se `.env.example`):

```
SECRET_KEY=...
DEBUG=False
ALLOWED_HOSTS=www.helleaaen.dk,helleaaen.dk
CSRF_TRUSTED_ORIGINS=https://www.helleaaen.dk,https://helleaaen.dk
```

`SECURE_SSL_REDIRECT` skal blive `False` — PythonAnywhere står for https-omdirigeringen.

## Domæne og DNS (one.com)

Domænet `helleaaen.dk` er registreret hos one.com, som også står for DNS.

| Record | Værdi | Bemærkning |
|--------|-------|------------|
| CNAME `www` | `webapp-61310.eu.pythonanywhere.com` | Under "Personlige DNS indstillinger" |
| Web-forward `helleaaen.dk` | `https://www.helleaaen.dk` | Sender det nøgne domæne videre til www (virker også med https) |
| A / AAAA for `helleaaen.dk` og `www` | slået fra | Under "Standard DNS-indstillinger" |
| MX, `_domainkey`, ftp/ssh m.m. | uændrede | Bruges til mail osv. — rør dem ikke |

**Pas på:** Fanen "Viderestil" hos one.com gælder både www og det nøgne domæne.
Da den blev gemt, slettede den www-CNAME'et, som derfor måtte oprettes igen. Hvis
viderestillingen nogensinde skal ændres, så tjek bagefter, at CNAME'et stadig er der.

## Opdatering af siden (deploy-rutine)

I en Bash-konsol på PythonAnywhere, i `/home/BUYAAH/mutti` med virtualenv aktiveret:

```
git pull
pip install -r requirements.txt   # kun hvis requirements er ændret
python manage.py migrate          # kun hvis der er nye migrationer
python manage.py collectstatic --noinput
```

Tryk derefter på **Reload** på fanen Web.

Ting, der ikke ligger i git (findes kun på serveren): `.env`, `db.sqlite3`, `media/`.

## Fejlfinding — erfaringer

- **Server Error (500):** se *error log* på fanen Web. Første gang skyldtes det, at `migrate` ikke var kørt.
- **Uploadede billeder giver 404:** tjek `/media/`-mappingen og tryk på Reload. Django viser ikke media-filer selv, når `DEBUG=False`.
- **Bad Request (400):** domænet mangler i `ALLOWED_HOSTS`.
- **Admin-login fejler med CSRF:** domænet mangler i `CSRF_TRUSTED_ORIGINS` (med `https://`).
- Tjek DNS: `nslookup www.helleaaen.dk 1.1.1.1` eller https://dnschecker.org

## Mangler / at overveje

- [ ] Tjek, at Helles bruger er oprettet som **staff** (ikke superuser) og ligger i gruppen **Keramiker**.
- [ ] Udfyld **Indstillinger** i admin (telefon, mail, Instagram, citat og bio til "Om Helle").
- [ ] **Backup** af `db.sqlite3` og `media/`. De ligger kun på PythonAnywhere og er ikke i git.
- [ ] Overvej PostgreSQL i stedet for SQLite (CLAUDE.md nævner det til produktion). SQLite er fint til en lille side med én redaktør.
- [ ] Hold øje med betalingen for PythonAnywhere-kontoen. Eget domæne kræver en betalt konto.
