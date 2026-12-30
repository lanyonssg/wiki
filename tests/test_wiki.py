import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parents[1]))
import wiki


def page(path, url=None, **keys):
    name = path.rsplit("/", 1)[-1]
    stem = name.rsplit(".", 1)[0]
    return {"path": path, "name": name, "title": stem, "url": url or f"/docs/{stem}.html", **keys}


def build(*pages, directory="Notes/Docs"):
    site = {"collections": [{"name": "docs", "directory": directory, "pages": list(pages)}]}
    wiki.before_build(site)
    return site["wiki_tree"][0]["items"]


def outline(items):
    """[title, or (title, [sub pages])]"""
    return [(item["title"], outline(item["items"])) if item["items"] else item["title"] for item in items]


class TreeTest(unittest.TestCase):
    def test_sub_pages_are_in_the_folder_named_after_the_page(self):
        install = page("Notes/Docs/setup/install.md")
        items = build(install, page("Notes/Docs/setup.md"), page("Notes/Docs/setup/install/linux.md"))
        self.assertEqual(outline(items), [("setup", [("install", ["linux"])])])
        self.assertEqual(install["wiki_open"], ["docs:setup", "docs:setup/install"])

    def test_index_is_the_page_of_its_folder(self):
        items = build(page("Notes/Docs/setup/index.md", title="Setup", url="/docs/setup/"), page("Notes/Docs/setup/a.md"))
        self.assertEqual(outline(items), [("Setup", ["a"])])
        self.assertEqual(items[0]["url"], "/docs/setup/")

    def test_index_without_a_title_is_named_after_its_folder(self):
        index = page("Notes/Docs/some-page/index.md", title="Index", url="/docs/")
        own = page("Notes/Docs/other/index.md", title="Start here", url="/docs/")
        self.assertEqual(outline(build(index, own)), ["some page", "Start here"])
        self.assertEqual(index["title"], "some page")

    def test_index_of_the_collection_comes_first(self):
        items = build(page("Notes/Docs/a/index.md", title="Index"), page("Notes/Docs/b.md"), page("Notes/Docs/index.md", title="Index"))
        self.assertEqual(outline(items), ["Docs", "a", "b"])

    def test_urls_with_the_real_folders(self):
        items = build(page("Notes/Docs/Some Page/Info.md", url="/Notes/Docs/Some%20Page/Info.html"),
                      page("Notes/Docs/Some Page/index.md", url="/Notes/Docs/Some%20Page/", title="Index"))
        self.assertEqual(outline(items), [("Some Page", ["Info"])])
        self.assertEqual(items[0]["url"], "/Notes/Docs/Some%20Page/")

    def test_folder_with_only_other_files_is_left_out(self):
        items = build(page("Notes/Docs/a.md"), page("Notes/Docs/data/deep/b.yaml", url="/docs/b.yaml"))
        self.assertEqual(outline(items), ["a"])

    def test_folder_without_a_page_has_no_url_and_comes_last(self):
        items = build(page("Notes/Docs/how-to/deep/a.md"), page("Notes/Docs/z.md"))
        self.assertEqual(outline(items), ["z", ("how to", [("deep", ["a"])])])
        self.assertIsNone(items[1]["url"])

    def test_keeps_the_order_of_the_collection(self):
        self.assertEqual(outline(build(page("_docs/b.md"), page("_docs/a.md"), directory="_docs")), ["b", "a"])

    def test_leaves_out_hidden_pages_and_other_files(self):
        items = build(page("Notes/Docs/a.md", nav=False), page("Notes/Docs/b.txt", url="/docs/b.txt"), page("Notes/Docs/c.md", url="/c"))
        self.assertEqual(outline(items), ["c"])

    def test_collections_setting_of_older_lanyon(self):
        for setting in (None, ["posts"], {"posts": {"uri": "/x"}}):
            site = {"collections": setting}
            wiki.before_build(site)
            self.assertEqual(site["wiki_tree"], [])


if __name__ == "__main__":
    unittest.main()
