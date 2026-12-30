# wiki
Everything a Markdown wiki needs in [Lanyon](https://github.com/lanyonssg/lanyon):
a theme, and the plugins that go with it

## Setup

This repository is both a theme and a plugin. In your site's `_config.yml`, use
it as the theme to get everything:

```yaml
name: My wiki
theme: https://github.com/lanyonssg/wiki.git
```

That includes the plugins, so there is no need to list it under `plugins` too.

To get the plugins with a different theme, use it as a plugin:

```yaml
theme: https://github.com/lanyonssg/bland-theme.git
plugins:
  - https://github.com/lanyonssg/wiki.git
```

A Markdown file needs front matter to become a page, even if it is empty. If your
notes don't have any, as is common in Obsidian, add this:

```yaml
markdown-mistune:
  require_front_matter: false
```

Collections, which fill the left bar, need a version of Lanyon newer than the
0.0.3 release.

## Plugins

| Plugin | What it does |
| --- | --- |
| [markdown-mistune](https://github.com/lanyonssg/markdown-mistune) | Turns Markdown files into HTML pages |
| [wikilinks](https://github.com/lanyonssg/wikilinks) | Turns `[[Page-Name]]` into a link to that page |
| [heading-ids](https://github.com/lanyonssg/heading-ids) | Gives every heading an id, so you can link to it |
| [table-of-contents](https://github.com/lanyonssg/table-of-contents) | Adds `{{ table_of_contents }}`, for a page or a layout |
| [code-highlighter](https://github.com/lanyonssg/code-highlighter) | Marks up code blocks that name their language, for the theme to colour |

They are listed in `_config.yml`. You can list more in your site. Yours load
last, so a different Markdown plugin in your site replaces the one included
here.

The left bar comes from `wiki.py` in this repository, which is a plugin as well.

## Theme

A bar at the top and three columns: collections, the page, and its table of
contents. On medium screens the table of contents folds up above the page, and
on phones the collections move below it. It follows the reader's light or dark
setting and has no JavaScript.

A page's title is its heading, unless the page has an `h1` of its own.

### Top bar

```yaml
name: My wiki
logo: /assets/logo.svg
nav:
  - title: About
    url: /about/
  - title: Source
    url: https://github.com/lanyonssg/wiki
```

The `logo` is an image to show in place of the name. Without `nav`, there is no
menu.

### Left bar

It lists the [collections](https://github.com/lanyonssg/lanyon#pages-and-collections)
in your `_config.yml`, always in that order:

```yaml
collections:
  documentation:
    directory: Notes/Documentation
  runbooks:
    directory: Notes/Runbooks
```

The collection you are in is open and shows its top-level pages. The page you
are on shows its sub pages, which are the files in a folder with the same name:

```
Notes/Documentation/
  setup.md
  setup/
    install.md      a sub page of setup.md
    upgrade.md      another one
```

- Sub pages can have sub pages of their own.
- `setup/index.md` also works as the page for `setup/`. Without a `title`, it is
  named after the folder.
- A folder with neither is listed after the pages, and opens when clicked. If
  there are no pages anywhere in it, it isn't listed.
- An `index.md` at the top of the collection comes first in its list.
- Pages are in the collection's order: newest first, then those without a
  date by filename.
- Pages that aren't in a collection aren't listed. Link to them from the menu or
  from other pages. Without collections, there is no left bar.

### Right bar

Links to the headings on the page, made by the table-of-contents plugin. It is
left out if there are none. A page that has `{{ table_of_contents }}` in it shows
the table there instead.

### All settings

All are optional.

| In `_config.yml` | |
| --- | --- |
| `name` | The wiki's name, in the top bar and the browser tab |
| `logo` | An image for the top bar, used instead of the name |
| `nav` | The menu in the top bar: a list of `title` and `url` |
| `collections` | What the left bar lists |
| `footer` | Footer text; HTML is allowed |
| `lang` | The site's language code, `en` by default |
| `baseurl` | The folder the site is served from, such as `/wiki` |

| In a page's front matter | |
| --- | --- |
| `title` | The page's title |
| `description` | The page's description for search engines |
| `nav: false` | Leaves the page out of the left bar |
| `toc: false` | Leaves out the right bar |

## Changing the theme

Put your own file at the same path in your site to replace one of these:

| File | What it does |
| --- | --- |
| `_layouts/default.html` | The HTML around every page |
| `_layouts/page.html` | The same, for pages written for bland-theme |
| `_includes/head.html` | `<head>`: page title, description and stylesheet |
| `_includes/header.html` | The top bar |
| `_includes/sidebar.html` | The left bar |
| `_includes/sidebar-items.html` | The pages in the left bar |
| `_includes/page-name.html` | The name shown for a page |
| `_includes/footer.html` | The footer |
| `assets/style.css` | All of the styling, with colours and widths at the top |

## Tests

```
python3 -m unittest discover tests
```
