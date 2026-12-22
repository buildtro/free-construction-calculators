project = "BuildTro Construction Calculator Documentation"
author = "BuildTro"
copyright = "2026, BuildTro"
language = "en"

extensions = [
    "myst_parser",
]

source_suffix = {
    ".md": "markdown",
    ".rst": "restructuredtext",
}

root_doc = "index"
master_doc = "index"

myst_heading_anchors = 3
myst_enable_extensions = [
    "colon_fence",
    "deflist",
]

html_theme = "sphinx_rtd_theme"
html_title = "BuildTro Construction Calculator Documentation"
html_theme_options = {
    "navigation_depth": 3,
    "collapse_navigation": False,
    "sticky_navigation": True,
}

exclude_patterns = [
    "_build",
    "Thumbs.db",
    ".DS_Store",
]
