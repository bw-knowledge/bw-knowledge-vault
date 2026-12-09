"""Preserve the vault's graph and backlink conventions in pinned Quartz 5.4.2."""
import json
import sys
from pathlib import Path

packages = Path(sys.argv[1]) / "node_modules" / "@quartz-community"

def replace_once(path, old, new):
    source = path.read_text(encoding="utf-8")
    if source.count(old) != 1:
        raise ValueError(f"Unexpected Quartz plugin at {path}: {old[:80]}")
    path.write_text(source.replace(old, new), encoding="utf-8")

# The npm packages publish bundled components. Keep edits confined to the build copy.
graph = packages / "graph/dist/components/index.js"
replace_once(graph, "tu=ju(await fetchData)", 'tu=ju(await fetchData);tu.delete($("index"));tu.delete($("bases/topics.base"));tu.delete($("bases/articles.base"))')
replace_once(graph, 'return g?nt:D.id.startsWith("tags/")?rt:W.has(D.id)?it:tt',
             'return g?{color:Ju,alpha:1}:D.id.startsWith("clippings/")?{color:0xff4b3c,alpha:1}:D.id.startsWith("topics/")?{color:0xb6966d,alpha:1}:D.id.startsWith("tags/")?rt:tt')
title = 'jsx("h3", { children: i18n(cfg.locale ?? "en-US").components.graph.title }),'
replace_once(graph, title, title + '''
      jsxs("ul", { class: "graph-legend", children: [
        jsx("li", { class: "clippings", children: "Clippings" }),
        jsx("li", { class: "topics", children: "Topics" })
      ] }),''')
backlinks = packages / "backlinks/dist/components/index.js"
replace_once(backlinks, "file.unlisted !== true && file.links?.includes(currentSlug)",
             '!["index","bases/topics.base","bases/articles.base"].includes(file.slug) && file.unlisted !== true && file.links?.some(link => simplifySlug(link) === currentSlug)')
parser = packages / "obsidian-flavored-markdown/dist/index.js"
replace_once(parser, r"/^[/\d]+$/.test(tagNode", r"/^[/\d_-]+$/.test(tagNode")
replace_once(parser, r"/^[\d/]+$/.test(tag2)", r"/^[\d/_-]+$/.test(tag2)")

# Register the directory filter alongside BasesPage's own sort and saved-view controls.
bases, = (p for p in (packages / "bases-page/dist").glob("*.js")
          if "Component.afterDOMLoaded = [bases_inline_default, ...viewScripts]" in p.read_text(encoding="utf-8"))
# Keep long bylines compact while retaining the full value for table sorting.
row_cell = 'return /* @__PURE__ */ jsx("td", { "data-value": display, style, children: isPrimary'
replace_once(bases, row_cell, '''if ((column === "author" || column === "note.author") && Array.isArray(value) && value.length > 2) {
      return jsx("td", { "data-value": display, style, children: jsxs("details", {
        class: "byline-list",
        children: [
          jsx("summary", { children: `${value.length} authors` }),
          jsx("ul", { tabIndex: 0, "aria-label": "Authors", children:
            value.map(author => jsx("li", { children: renderCellValue(author, ctx) }))
          })
        ]
      }) });
    }
    ''' + row_cell)
# The directory has one browsable article list. Topic embeds still use their named views.
replace_once(bases, "const views = basesData.views ?? [];",
             'const views = slug === "bases/articles.base" && basesData.views?.length > 1 '
             '? basesData.views.filter(view => view.name === "Table") : basesData.views ?? [];')
client = Path(__file__).with_name("filter-bases.js").read_text(encoding="utf-8")
replace_once(bases, "[bases_inline_default, ...viewScripts];",
             "[bases_inline_default, ...viewScripts, " + json.dumps(client) + "];")
