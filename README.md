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

This page describes Lanyon 0.0.6 and newer.

## Writing pages

### Front matter decides what is rendered

Front matter is the block between two `---` lines at the top of a file. A file
that has it is rendered: Liquid runs, Markdown is converted, and the page gets
the theme's layout. The block can be empty:

```markdown
---
---
# Setup

This becomes a page.
```

A file **without** front matter is never rendered. It is copied to the site as it
is, at the same path. That lets you publish scripts, downloads and finished HTML
without Lanyon touching them, and it applies to Markdown too: a `setup.md`
without front matter stays a `.md` file, and isn't in the left bar.

If your notes have no front matter, as is common in Obsidian, this setting
renders every Markdown file anyway:

```yaml
markdown-mistune:
  require_front_matter: false
```

### Pretty links

HTML and Markdown pages get an address without an extension:

| Source | Address |
| --- | --- |
| `docs/setup.md` | `/docs/setup/` |
| `docs/index.md` | `/docs/` |
| `docs/diagram.png` | `/docs/diagram.png` |
| `tool.php` | `/tool.php` |

- Write relative links as if the page is where its source file is. In
  `docs/setup.md`, both `![Diagram](diagram.png)` and `[Install](install.md)`
  work, because Lanyon changes them to fit the page's address.
- To choose the address of one page, set `uri` in its front matter:
  `uri: /start/`. An error page needs this, as web servers look for it by name:
  `uri: 404.html`.
- `prettify_extensions` in `_config.yml` lists the file types that get pretty
  links. The default is `[html, htm, md, markdown]`. An empty list turns them off
  for the whole site, so `docs/setup.md` is at `/docs/setup.html`:

```yaml
prettify_extensions: []
```

### No layout

> [!TIP]
> `layout: null` renders a page without any layout: no top bar, no side bars, and
> no HTML around it at all. Liquid still runs, and Markdown is still converted.

Use it for a page that brings its own complete HTML, or for a file that isn't a
web page:

```html
---
layout: null
---
<!doctype html>
<title>{{ site.name }}</title>
<h1>A page with its own design</h1>
```

Stylesheets and scripts (`.css` and `.js`) never get a layout unless they set one
themselves, so they don't need this.

## Plugins

These are the plugins available for Lanyon. Those marked "yes" come with this
repository, so you have them already. To add another, list it in your site's
`_config.yml`:

```yaml
plugins:
  - https://github.com/lanyonssg/cheekylinks.git
```

| Plugin | What it does | Included |
| --- | --- | --- |
| [markdown-mistune](#markdown-mistune) | Turns Markdown files into HTML pages | yes |
| [wikilinks](#wikilinks) | Turns `[[Page title]]` into a link to that page | yes |
| [heading-ids](#heading-ids) | Gives every heading an id, so you can link to it | yes |
| [table-of-contents](#table-of-contents) | Lists a page's headings | yes |
| [code-highlighter](#code-highlighter) | Colours code blocks | yes |
| [sitemap](#sitemap) | Lists your pages for search engines and AI tools | yes |
| [cheekylinks](#cheekylinks) | Opens links to other sites in a new tab | no |

Your own plugins load last, so a different Markdown plugin in your site replaces
the one included here. The left bar comes from `wiki.py` in this repository, which
is a plugin as well.

### markdown-mistune

Converts `.md` and `.markdown` files to HTML. It supports CommonMark, plus tables,
strikethrough, footnotes, task lists and definition lists. HTML in a Markdown
file is kept.

```markdown
- [x] Install Lanyon
- [ ] Write a page

| Name | Port |
| --- | --- |
| web | 8000 |
```

| Setting | Default | |
| --- | --- | --- |
| `require_front_matter` | `true` | With `false`, Markdown files without front matter are rendered too |

Settings go under `markdown-mistune:` in `_config.yml`, as shown
[above](#front-matter-decides-what-is-rendered).
[Full documentation](https://github.com/lanyonssg/markdown-mistune)

### wikilinks

Links to a page by its title or filename, in Markdown files. It has no settings.

| Markdown | Links to |
| --- | --- |
| `[[About us]]` | the page titled "About us", or `about-us.md` |
| `[[About us\|who we are]]` | the same page, with "who we are" as the text |
| `[[About us#our-team]]` | the heading "Our team" on that page |
| `[[#our-team]]` | the heading "Our team" on the same page |
| `[[docs/Setup]]` | `setup.md` in a `docs` folder |

Capitals, spaces, hyphens and underscores don't matter. If no page matches, the
text stays as it is and the build prints a warning. A file has to be a page to be
found, so it needs front matter. The links don't include `baseurl` yet, so they
don't work on a site in a subfolder of its domain.
[Full documentation](https://github.com/lanyonssg/wikilinks)

### heading-ids

Gives every `h1` to `h6` an `id` made from its text, wherever the heading comes
from. `## What's new?` in `news.md` can be linked to as `/news/#whats-new`. A
heading that already has an `id` keeps it, and a repeated one ends in `-1`. It has
no settings.
[Full documentation](https://github.com/lanyonssg/heading-ids)

### table-of-contents

Adds `{{ table_of_contents }}`, a nested list of links to the page's headings. The
theme shows it in the right bar. To have it somewhere else on a page, put it on a
line of its own:

```markdown
---
title: Setup
---
{{ table_of_contents }}

## Requirements

## Install
```

It works in layouts and includes too, and has no settings. It requires
heading-ids, which Lanyon loads for you.
[Full documentation](https://github.com/lanyonssg/table-of-contents)

### code-highlighter

Colours code blocks when the site is built, without JavaScript. Name the language
after the backticks:

````markdown
```python
print("Hello")
```
````

It knows the [languages of Pygments](https://pygments.org/languages/), such as
`js`, `bash` and `yaml`. A block without a language is left as it is. It has no
settings. This theme has the colours in `assets/style.css`. With a theme that has
none, copy the plugin's
[`highlight.css`](https://github.com/lanyonssg/code-highlighter/blob/main/highlight.css)
into your site.
[Full documentation](https://github.com/lanyonssg/code-highlighter)

### sitemap

Writes `/sitemap.xml` for search engines, `/llms.txt` for AI tools, and a line in
`robots.txt` that points to the sitemap. `sitemap.xml` needs your site's address:

```yaml
url: https://example.com
sitemap:
  exclude:
    - drafts
```

All settings are optional, and go under `sitemap:`. These are the main ones:

| Setting | Default | |
| --- | --- | --- |
| `paths` | `/sitemap.xml` and `/llms.txt` | The files to write |
| `include`, `exclude` | everything | Which pages to list, as patterns |
| `urls` | none | Extra addresses to list, such as a PDF |
| `robots` | `true` | Whether to add the sitemap to `robots.txt` |
| `lastmod` | `last_modified_at`, `lastmod`, `updated`, `date` | The front matter keys to take a page's date from |

`sitemap: false` turns it off in `_config.yml`, and leaves out one page in that
page's front matter. Pages with a `noindex` tag are left out by themselves.
[Full documentation](https://github.com/lanyonssg/sitemap), with the other settings

### cheekylinks

Makes links to other sites open in a new tab. Links within your site open as
usual. It isn't included, so add it to `plugins`:

```yaml
url: https://example.com
plugins:
  - https://github.com/lanyonssg/cheekylinks.git
cheekylinks:
  exceptions:
    - https://github.com/lanyonssg
```

| Setting | |
| --- | --- |
| `url` | Your site's address, so that full links to it open as usual |
| `cheekylinks.exceptions` | Other addresses that open in the same tab, with every page below them |

[Full documentation](https://github.com/lanyonssg/cheekylinks)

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
| `layout: null` | Leaves out the whole theme (see [No layout](#no-layout)) |
| `uri` | The page's address (see [Pretty links](#pretty-links)) |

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
