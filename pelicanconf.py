from datetime import date

AUTHOR = 'Panch Mukesh'
SITENAME = 'Panch Mukesh'
SITEURL = ""

PATH = "content"

TIMEZONE = 'Asia/Kolkata'

DEFAULT_LANG = 'en'

# Static files configuration
STATIC_PATHS = ['images', 'extra']

# Feed generation
FEED_ALL_ATOM = 'feeds/all.atom.xml'
CATEGORY_FEED_ATOM = 'feeds/{slug}.atom.xml'
TRANSLATION_FEED_ATOM = None
AUTHOR_FEED_ATOM = None
AUTHOR_FEED_RSS = None

DEFAULT_PAGINATION = 10

# Client-side search index (consumed by theme JS for search + tag filters)
DIRECT_TEMPLATES = ['index', 'tags', 'categories', 'authors', 'archives', 'search']
SEARCH_SAVE_AS = 'search-index.json'

# Additional configuration
DISPLAY_PAGES_ON_MENU = True
DISPLAY_CATEGORIES_ON_MENU = True
DISPLAY_TAGS_ON_SIDEBAR = True
DISPLAY_RECENT_POSTS_ON_SIDEBAR = True
RECENT_POST_COUNT = 5

# Theme configuration
THEME = 'themes/panch'
# custom_templates/ was Flex-specific; new panch theme has all overrides built in
# THEME_TEMPLATES_OVERRIDES = ['custom_templates']

# Flex theme specific settings
SITELOGO = '/images/profile.png'  # You can add your profile image
SITETITLE = 'Panch Mukesh'
SITESUBTITLE = 'Personal Website & Blog'
SITEDESCRIPTION = 'Welcome to my personal website where I share my thoughts on technology, programming, and more.'
SITEURL = ''

# Flex theme navigation
MAIN_MENU = True
MENUITEMS = (
    ('Start Here', '/pages/start-here.html'),
    ('About Me', '/pages/about.html'),
    ('Archives', '/archives.html'),
    ('Categories', '/categories.html'),
    ('Tags', '/tags.html'),
)

# Flex theme social links
SOCIAL = (
    ('github', 'https://github.com/mukeshpanch14'),
    ('linkedin', 'https://www.linkedin.com/in/p-panch-mukesh-b59b4432/'),
)

# Flex theme additional settings
COPYRIGHT_YEAR = date.today().year  # set at build time so the footer never goes stale
COPYRIGHT_NAME = 'Panch Mukesh'
CC_LICENSE = {
    'name': 'Creative Commons Attribution-ShareAlike',
    'version': '4.0',
    'slug': 'by-sa'
}

# Short bio for the author box under each post (theme partial/author_box.html)
AUTHOR_BIO = (
    "I'm a full stack developer with a passion for building scalable systems, "
    "exploring cloud-native technologies, and sharing what I learn along the way."
)

# Flex theme sidebar
SIDEBAR_ON_INDEX = True
SIDEBAR_ON_ARTICLE = True
SIDEBAR_ON_PAGE = True

# Markdown extensions
MARKDOWN = {
    'extension_configs': {
        'markdown.extensions.codehilite': {'css_class': 'highlight'},
        'markdown.extensions.extra': {},
        'markdown.extensions.meta': {},
        'markdown.extensions.toc': {'permalink': False},
    },
    'output_format': 'html5',
}

# Use relative URLs for proper theme loading
RELATIVE_URLS = True

# Email subscription widget — set to your deployed panch-notify Worker URL
# NOTIFY_WORKER_URL = 'https://panch-notify.mukesh-panch14.workers.dev'  # hidden for now

# Utterances Comments Configuration
UTTERANCES_REPO = "mukeshpanch14/panch-portfolio"
UTTERANCES_ISSUE_TERM = "pathname"
UTTERANCES_LABEL = "Comments"
UTTERANCES_THEME = "github-light"

# SEO Configuration
ROBOTS = 'index, follow'
GOOGLE_SEARCH_CONSOLE = '2E7Fcuz0shDd0Wb-Q_7L4bjdOWnRp0DjfONR-SMeRlk'
FAVICON = '/images/favicon.png'
APPLE_TOUCH_ICON = '/images/apple-touch-icon.png'
OG_IMAGE = '/images/apple-touch-icon.png'

# Plugins
PLUGIN_PATHS = ['plugins']
PLUGINS = ['sitemap', 'og_cards', 'redirects']

# Old URLs that Google still knows but that no longer exist (plugins/redirects).
# Each gets a small page that forwards to the closest live page.
# Tags removed from posts on 2026-10-11, and listing pages left over from when
# the site showed 2 posts per page (DEFAULT_PAGINATION was 2 before Sep 2025).
REDIRECTS = {
    'tag/python-decouple.html':       'python-application-configuration.html',
    'tag/environment-variables.html': 'python-application-configuration.html',
    'tag/loki.html':                  'scaling-smarter-with-keda.html',
    'tag/hpa.html':                   'scaling-smarter-with-keda.html',
    'tag/batch.html':                 'scaling-smarter-with-keda.html',
    'tag/python2.html':               'tag/python.html',
    'category/technology3.html':      'category/technology.html',
    'category/technology4.html':      'category/technology.html',
    'index3.html':                    '',
    'index4.html':                    '',
    'index6.html':                    '',
}

# Shorter <title> for the home page, so search results show what the blog covers
HOME_SEO_TITLE = 'Claude Code, LLM Engineering and Python Notes'

SITEMAP = {
    'format': 'xml',
    # Thin listing pages are noindex (see base.html); keep them out of the sitemap
    'exclude': [
        r'(^|/)tag/', r'(^|/)tags\.html$',
        r'(^|/)category/', r'(^|/)categories\.html$',
        r'(^|/)author/', r'(^|/)authors\.html$',
        r'(^|/)index\d+\.html$',
        r'(^|/)search-index\.json$',
    ],
    'priorities': {
        'articles': 0.8,
        'indexes': 0.5,
        'pages': 0.6,
    },
    'changefreqs': {
        'articles': 'monthly',
        'indexes': 'daily',
        'pages': 'monthly',
    },
}

# Extra files (robots.txt, CNAME, .nojekyll)
EXTRA_PATH_METADATA = {
    'extra/robots.txt':       {'path': 'robots.txt'},
    'extra/CNAME':            {'path': 'CNAME'},
    'extra/.nojekyll':        {'path': '.nojekyll'},
    'extra/favicon.ico':      {'path': 'favicon.ico'},
    'extra/admin/index.html': {'path': 'admin/index.html'},
    'extra/admin/config.yml': {'path': 'admin/config.yml'},
    'extra/admin/cms.html':   {'path': 'admin/cms.html'},
}
