THE FAIV GRAN CONSTRUCTION LTD - WEBSITE
========================================

HOW TO UPLOAD
Upload everything in this folder EXCEPT the "tools" folder to your hosting's
public folder (usually public_html), replacing the old files. Include the
hidden .htaccess file. Keep the folder structure exactly as it is.
(If "tools" is uploaded by accident, .htaccess blocks it from the public.)

BEFORE YOU GO LIVE
1. contact.php       - set $NOTIFY_EMAIL at the top to the inbox that should
                       receive enquiries (REQUIRED - until then form emails go
                       nowhere). The database copy is optional.
2. tools/content.py  - check the ESTIMATOR cost-per-m2 ranges against your own
                       pricing; the cost estimator page and the cost article
                       both use them. Then run the build.
3. view_messages.php - change "change-this-password" to your own password
                       (on the server only - don't commit the real password).
4. .htaccess         - once SSL (https) works on your domain, remove the "#"
                       from the 4 HTTPS lines near the top.

GET FOUND ON GOOGLE (do these once the site is live)
1. Google Search Console (search.google.com/search-console): add the domain,
   then submit https://www.thefaivgran.com/sitemap.xml
2. Google Business Profile (business.google.com): create or claim the
   business with the same name, phone (+254 713 955 456), website and
   category "General contractor". Add project photos. This is what puts you
   on Google Maps and in "construction company near me" results.
3. Ask happy clients to leave Google reviews. Put your "write a review" link in
   GOOGLE_REVIEW_URL in tools/content.py and a review link appears on the site.
4. Bing Webmaster Tools: import the site from Search Console (2 minutes).

ADD YOUR SOCIAL PROOF (tools/content.py, then run the build)
  TESTIMONIALS   - real client quotes; a testimonials section appears on the
                   home, about and area pages automatically.
  CREDENTIALS    - NCA registration, memberships, insurance; shown as a trust strip.
  NEXT_STEPS     - the "what happens next" steps on the contact page.

EDITING THE SITE
All pages are generated from one content file, so the header, footer, SEO
tags and structured data stay consistent:
  tools/content.py   - services, FAQs, photo captions, phone, estimator rates...
  tools/articles.py  - Insights articles (each becomes its own page)
  tools/areas.py     - neighbourhood pages (building-contractors-<area>.html)
  tools/build.py     - page layouts
  assets/css/site.css, assets/js/site.js - design and interactions
After editing, run:   python tools/build.py
New photos: put the original in tools/originals/ (named like the others),
add a line to GALLERY in tools/content.py, then run
  python tools/images.py   (needs: pip install pillow)
  python tools/build.py

WHAT'S IN HERE
index, about, services, gallery (Projects), blog (Insights), contact pages,
cost-estimator, areas + one page per neighbourhood, one page per article, 404
assets/img/    - photos as AVIF + WebP (several sizes) with JPG fallback
assets/fonts/  - Manrope, Instrument Serif, JetBrains Mono (SIL Open Font License)
favicon.ico, manifest.webmanifest, robots.txt, sitemap.xml, .htaccess

Icons: Lucide (ISC licence). WhatsApp logo: Simple Icons (CC0).
