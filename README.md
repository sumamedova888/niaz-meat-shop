# Niaz Organic Meat — website

Static 4-language site: Azerbaijani (`/`, main), Georgian (`/ka/`), English (`/en/`), Turkish (`/tr/`).

## Deploy to Vercel
1. Push this folder to a GitHub repo (or drag it into vercel.com → Add New → Project).
2. Framework preset: **Other**. No build command, output directory: `.` (root).
3. Add your domain (e.g. niaz.ge) in Vercel → Settings → Domains.

## Edit content
All texts (4 languages) + phone, WhatsApp, address, socials live in `_src/i18n.json`.
After editing run:  `python3 _src/build.py`  — it regenerates the 4 pages, sitemap.xml and robots.txt.

## Replace before launch
- `config.maps_embed` → Google Maps → Share → Embed a map → copy the `src` URL
- `config.site_url` (your real domain)
- Closing time in `hours` (currently only the 07:00 opening time is shown)
- Verify claims: "no hormones / no antibiotics / pasture-raised / delivery across Tbilisi"

## Files
- `assets/styles.css` design system · `assets/main.js` mobile menu, reveal, B2B form → WhatsApp
- `assets/fonts/` self-hosted Cormorant Garamond, Montserrat, Noto Serif/Sans Georgian (Georgian fallback)
- `assets/logo-badge.webp`, `logo-nav.webp`, `favicon.png`, `apple-touch-icon.png`, `og-image.png`
