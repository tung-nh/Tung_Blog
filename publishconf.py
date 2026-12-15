from pathlib import Path
import sys

# The Pelican CLI loads this file without adding its directory to sys.path.
sys.path.insert(0, str(Path(__file__).resolve().parent))
from pelicanconf import *

SITEURL = "https://tung-nh.github.io/Tung_Blog"
RELATIVE_URLS = False
FEED_ALL_ATOM = "feeds/all.atom.xml"
DELETE_OUTPUT_DIRECTORY = True
