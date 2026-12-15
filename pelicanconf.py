AUTHOR = "Tung Nguyen"
SITENAME = "Hoang Tung Nguyen"
SITEURL = ""
RELATIVE_URLS = True
PATH = "content"
TIMEZONE = "Europe/Paris"
DEFAULT_LANG = "en"
ARTICLE_EXCLUDES = ["pages", "images", "static"]
USE_FOLDER_AS_CATEGORY = False
DEFAULT_CATEGORY = "Articles"
# Existing articles keep their original category-based permalinks.
ARTICLE_URL = ARTICLE_SAVE_AS = "{category}/{slug}.html"
PAGE_URL = PAGE_SAVE_AS = "{slug}.html"
STATIC_PATHS = ["images", "static"]
THEME = "themes/simple"
THEME_TEMPLATES_OVERRIDES = ["templates"]
DEFAULT_PAGINATION = False
DIRECT_TEMPLATES = ["index", "archives"]
FEED_ALL_ATOM = CATEGORY_FEED_ATOM = TRANSLATION_FEED_ATOM = None
AUTHOR_FEED_ATOM = AUTHOR_FEED_RSS = None
