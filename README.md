# Swarna Nagalu jewellery website

Static site: no build step and no server code. It loads three.js (jsDelivr) and fonts (Google Fonts), so visitors need internet.

## Before going live
Edit `config.js`: shop name, WhatsApp number, photos, and `sample: false`.
Check the sample weights and purity text in `index.html` (`PIECES` and `METALS`).

## Test on your computer
    python3 -m http.server 8080
Open http://localhost:8080

## Deploy (choose one)
**Netlify (easiest):** open https://app.netlify.com/drop and drag this folder onto the page.

**GitHub Pages:** push these files to a repository, then Settings > Pages > Deploy from a branch > main / root.

**AWS S3 + CloudFront:**
    aws s3 sync . s3://YOUR-BUCKET --exclude "Dockerfile" --exclude "README.md" --exclude "images/README.txt"
Keep the bucket private and serve it through a CloudFront distribution with Origin Access Control. Set the default root object to `index.html`.

**Docker:**
    docker build -t jewellery-site .
    docker run -p 8080:80 jewellery-site

## What works on your own hosting
- Cinematic photo hero, model lookbook, collection, tray, WhatsApp order and sign up.
- The assistant gives ready-made answers. Live AI answers need your own small backend that keeps the API key secret. Never put a key in `index.html` or `config.js`.
- Sign-up details go to WhatsApp. Nothing is stored on a server.

## Daily metal rates
`rates.json` is refreshed at 09:00 and 15:00 IST by `.github/workflows/update-rates.yml`
(world spot price converted to INR, with Indian duty and GST). Adjust `PREMIUM` in
`scripts/update_rates.py` if your local rate differs. The numbers in `config.js` are only a backup.

## Credits
Model photos in `images/models/` are original AI-generated images made with Canva for this site (no real people).
To use your own shop photos, replace those files or edit `models` in `config.js`.
