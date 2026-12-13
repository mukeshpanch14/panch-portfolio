"""Write redirect pages for old URLs that no longer exist.

GitHub Pages can't send real 301 redirects, so for each entry in the
REDIRECTS setting this writes a small HTML page at the old path that
sends readers (and search engines) straight on to the new one: an
instant meta refresh, a canonical link to the target and a JS fallback.
Google treats an instant meta refresh like a permanent redirect.

REDIRECTS maps an old path (relative to the site root, no leading
slash) to a target path. Use "" for the home page.

A redirect is skipped, with a warning, if Pelican already built a real
page at that path, so a redirect never hides live content.
"""

import html
import logging
import os

from pelican import signals

logger = logging.getLogger(__name__)

TEMPLATE = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>Moved</title>
<link rel="canonical" href="{url}">
<meta http-equiv="refresh" content="0; url={url}">
<script>window.location.replace({url_js});</script>
</head>
<body>
<p>This page has moved to <a href="{url}">{url}</a>.</p>
</body>
</html>
"""


def write_redirects(pelican):
    redirects = pelican.settings.get("REDIRECTS") or {}
    site_url = (pelican.settings.get("SITEURL") or "").rstrip("/")
    output = pelican.output_path
    written = 0
    for old, new in redirects.items():
        old = old.lstrip("/")
        dest = os.path.join(output, old)
        if os.path.exists(dest):
            logger.warning("redirects: %s is a real page now, not overwriting it", old)
            continue
        url = f"{site_url}/{new.lstrip('/')}"
        os.makedirs(os.path.dirname(dest) or output, exist_ok=True)
        with open(dest, "w", encoding="utf-8") as f:
            f.write(TEMPLATE.format(
                url=html.escape(url, quote=True),
                url_js=repr(url).replace("<", "\\x3c"),
            ))
        written += 1
    logger.info("redirects: wrote %d redirect page(s)", written)


def register():
    signals.finalized.connect(write_redirects)
