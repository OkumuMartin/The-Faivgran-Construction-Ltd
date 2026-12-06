THE FAIV GRAN CONSTRUCTION LTD - WEBSITE
========================================

HOW TO UPLOAD
Upload everything in this folder (including the hidden .htaccess file and the
"assets" folder) to your hosting's public folder (usually public_html),
replacing the old files. Keep the folder structure exactly as it is.

BEFORE YOU GO LIVE
1. contact.php   - replace youradmin@email.com with the email that should
                   receive enquiries, and update the database login if yours
                   is not root with no password.
2. view_messages.php - change "change-this-password" to your own password.
                   This page now asks for a login (user: admin) so the public
                   can't read your customers' messages.

WHAT'S IN HERE
index.html, about.html, services.html, gallery.html, blog.html, contact.html
assets/css/site.css   - all the styling
assets/js/site.js     - menu, gallery viewer, blog "Read More", contact form
assets/img/           - optimised photos (WebP + JPG backup, several sizes)
assets/fonts/         - Montserrat font (self-hosted, SIL Open Font License)
favicon.svg, robots.txt, sitemap.xml, .htaccess (speed and caching)

ADDING A NEW GALLERY PHOTO
Save it as WebP (about 1600px wide) in assets/img/ and copy one of the
<button class="masonry__item"> blocks in gallery.html, changing the file names.

Icons: Lucide (ISC licence). WhatsApp logo: Simple Icons (CC0).
