#!/usr/bin/env python3
"""Small patches to Quartz so the site matches Obsidian.
1. Colour graph nodes by vault folder, mirroring the Obsidian graph colour groups.
2. Do not treat things like "#4-10" as tags (Obsidian needs a letter in a tag).
3. Exclude the generated homepage from backlinks on content pages.
4. Exclude the generated homepage from the site graph.
Usage: patch-quartz.py <quartzDir>. Fails loudly if Quartz's code no longer matches (pinned version: see build.sh)."""
import sys, pathlib

q = pathlib.Path(sys.argv[1])

def patch(path, old, new):
    p = q / path
    s = p.read_text()
    assert s.count(old) == 1, f"{path}: expected snippet not found exactly once"
    p.write_text(s.replace(old, new))

# Group colours: Fieldwork palette (signal, kraft, and unused series colours).
# Keep in step with the legend colours in custom.scss.
patch("quartz/components/scripts/graph.inline.ts",
'''    const isCurrent = d.id === slug
    if (isCurrent) {
      return computedStyleMap["--secondary"]
    } else if (visited.has(d.id) || d.id.startsWith("tags/")) {
      return computedStyleMap["--tertiary"]
    } else {
      return computedStyleMap["--gray"]
    }''',
'''    if (d.id === slug) {
      return computedStyleMap["--dark"]
    }
    const groups: [RegExp, string][] = [
      [/^Clippings\\//, "#ff4b3c"],
      [/^Topics\\//, "#b6966d"],
      [/^Templates\\//, "#7a7fc1"],
      [/^(CLAUDE|AGENTS|README)/, "#449691"],
      [/(^Bases\\/|\\.base$)/, "#8e875d"],
    ]
    for (const [re, colour] of groups) {
      if (re.test(d.id)) return colour
    }
    return computedStyleMap["--gray"]''')

patch("quartz/components/Graph.tsx",
'''        <h3>{i18n(cfg.locale).components.graph.title}</h3>
''',
'''        <h3>{i18n(cfg.locale).components.graph.title}</h3>
        <ul class="graph-legend">
          <li class="clippings">Clippings</li>
          <li class="topics">Topics</li>
        </ul>
''')
patch("quartz/plugins/transformers/ofm.ts",
'''                if (/^[\/\d]+$/.test(tag)) {''',
'''                if (/^[\/\d_-]+$/.test(tag)) {''')

# The generated homepage links to every Topic and recent Article for navigation,
# so don't treat those directory links as content backlinks.
patch("quartz/components/Backlinks.tsx",
'''  const backlinkFiles = allFiles.filter((file) => file.links?.includes(slug))''',
'''  const backlinkFiles = allFiles.filter(
    (file) =>
      file.frontmatter?.title !== "Fieldwork Knowledge Hub" &&
      file.links?.some((link) => simplifySlug(link as NonNullable<typeof fileData.slug>) === slug),
  )''')

# The homepage links are for navigation; omit it and its links from graph data.
patch("quartz/components/scripts/graph.inline.ts",
'''  const validLinks = new Set(data.keys())''',
'''  data.delete(simplifySlug("index" as FullSlug))
  const validLinks = new Set(data.keys())''')
print("quartz patched")
