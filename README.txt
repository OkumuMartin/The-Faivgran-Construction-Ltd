THE FAIV GRAN CONSTRUCTION LTD - WEBSITE
========================================

HOW TO UPLOAD
Upload everything in this folder EXCEPT the "tools" folder to your hosting's
public folder (usually public_html), replacing the old files. Include the
hidden .htaccess file. Keep the folder structure exactly as it is.
(If "tools" is uploaded by accident, .htaccess blocks it from the public.)

BEFORE YOU GO LIVE
1. contact.php       - replace youradmin@email.com with the email that should
                       receive enquiries, and update the database login if
                       yours is not root with no password.
2. view_messages.php - change "change-this-password" to your own password
                       (on the server only - don't commit the real password).
3. .htaccess         - once SSL (https) works on your domain, remove the "#"
                       from the 4 HTTPS lines near the top.

GET FOUND ON GOOGLE (do these once the site is live)
1. Google Search Console (search.google.com/search-console): add the domain,
   then submit https://www.thefaivgran.com/sitemap.xml
2. Google Business Profile (business.google.com): create or claim the
   business with the same name, phone (+254 713 955 456), website and
   category "General contractor". Add project photos. This is what puts you
   on Google Maps and in "construction company near me" results.
3. Ask happy clients to leave Google reviews.
4. Bing Webmaster Tools: import the site from Search Console (2 minutes).

EDITING THE SITE
All pages are generated from one content file, so the header, footer, SEO
tags and structured data stay consistent:
  tools/content.py   - services, FAQs, blog posts, photo captions, phone...
  tools/build.py     - page layouts
  assets/css/site.css, assets/js/site.js - design and interactions
After editing, run:   python tools/build.py
New photos: put the original in tools/originals/ (named like the others),
add a line to GALLERY in tools/content.py, then run
  python tools/images.py   (needs: pip install pillow)
  python tools/build.py

WHAT'S IN HERE
index, about, services, gallery (Projects), blog (Insights), contact pages
assets/img/    - photos as AVIF + WebP (several sizes) with JPG fallback
assets/fonts/  - Manrope, Instrument Serif, JetBrains Mono (SIL Open Font License)
favicon.ico, manifest.webmanifest, robots.txt, sitemap.xml, .htaccess

Icons: Lucide (ISC licence). WhatsApp logo: Simple Icons (CC0).
