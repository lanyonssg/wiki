# wiki
A plugin which includes all plugins required for a markdown rendered wiki

## Setup

In the `_config.yml` of your [Lanyon](https://github.com/lanyonssg/lanyon)
site:

```yaml
theme: https://github.com/lanyonssg/bland-theme.git
plugins:
  - https://github.com/lanyonssg/wiki.git
```

Any theme works. This needs a version of Lanyon in which plugins can require
other plugins, which is newer than the 0.0.1 release.

## What's included

| Plugin | What it does |
| --- | --- |
| [markdown-mistune](https://github.com/lanyonssg/markdown-mistune) | Turns Markdown files into HTML pages |
| [wikilinks](https://github.com/lanyonssg/wikilinks) | Turns `[[Page-Name]]` into a link to that page |
| [heading-ids](https://github.com/lanyonssg/heading-ids) | Gives every heading an id, so you can link to it |
| [table-of-contents](https://github.com/lanyonssg/table-of-contents) | Adds `{{ table_of_contents }}`, for a page or a layout |

There is no code in this repository, only the list in its `_config.yml`.

## Changing it

You can list more plugins in your site next to this one. Yours load last, so
a different Markdown plugin in your site replaces the one included here.
