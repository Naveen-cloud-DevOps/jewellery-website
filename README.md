# Jewellery 3D website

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
- 3D viewer, collection, tray, WhatsApp order and sign up.
- The assistant gives ready-made answers. Live AI answers need your own small backend that keeps the API key secret. Never put a key in `index.html` or `config.js`.
- Sign-up details go to WhatsApp. Nothing is stored on a server.
