"""Lanyon plugin: the tree of pages in the wiki theme's left bar.

Adds two things for templates:

    site.wiki_tree  one entry per collection, in _config.yml order, each with a
                    `name` and its top-level `items`
    page.wiki_open  the ids of the items to show open on this page: the page
                    itself and everything above it

It also names index pages without a title of their own after their folder. Lanyon
calls all of them "Index".

An item has an `id`, a `title`, a `url` and its own `items`, the sub pages.
Sub pages come from folders: those of setup.md are the files in the folder
setup/ beside it, or beside setup/index.md. A folder with neither is an item
without a `url`, and one with no pages anywhere in it is left out.
"""
import re
from pathlib import PurePosixPath

# What the left bar links to. Other text files can be in a collection too.
WEB_PAGE = re.compile(r"(?:/|\.html?|\.xhtml|\.php|/[^/.]+)\Z", re.IGNORECASE)


def before_build(site):
    # Before Lanyon had site.collections, this was the setting itself.
    collections = [c for c in site.get("collections") or [] if isinstance(c, dict) and "pages" in c]
    for collection in collections:
        for page in collection["pages"]:
            path = PurePosixPath(page["path"])
            if path.stem == "index" and page.get("title") == "Index":
                page["title"] = _folder_title(path.parent.name)
    site["wiki_tree"] = [{"name": c["name"], "items": _tree(c)} for c in collections]


def _folder_title(name):
    return re.sub(r"[-_]+", " ", name)


def _tree(collection):
    top = {"items": []}
    items = {(): top}  # by path within the collection, without the extension
    prefix = f"{collection['name']}:"  # one collection's folder can be inside another's
    depth = len(PurePosixPath(collection["directory"]).parts)

    def add(key, title, url):
        items[key] = {"id": prefix + "/".join(key), "title": title, "url": url, "items": []}

    # Every page first, so that a folder can be matched with its page below. The
    # index of the collection itself leads the list.
    for page in sorted(collection["pages"], key=lambda page: _key(page, depth) != ("index",)):
        key = _key(page, depth)
        if page.get("nav") is not False and WEB_PAGE.search(str(page["url"])) and key not in items:
            add(key, str(page.get("title") or page["name"]), page["url"])

    # Folders without a page, after the pages and in alphabetical order.
    folders = {key[:i] for key in items for i in range(1, len(key))}
    for key in sorted(folders - items.keys(), key=lambda key: [part.casefold() for part in key]):
        add(key, _folder_title(key[-1]), None)

    for key, item in items.items():
        if key:
            items[key[:-1]]["items"].append(item)

    for page in collection["pages"]:
        key = _key(page, depth)
        page["wiki_open"] = [prefix + "/".join(key[:i]) for i in range(1, len(key) + 1)]
    return top["items"]


def _key(page, depth):
    """("setup", "install") for setup/install.md, and ("setup",) for setup/index.md."""
    path = PurePosixPath(page["path"])
    folders = path.parts[depth:-1]
    return folders if folders and path.stem == "index" else (*folders, path.stem)
