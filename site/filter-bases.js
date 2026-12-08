document.addEventListener("nav", async () => {
  const page = document.querySelector(".bases-page")
  const table = page?.querySelector(".bases-table")
  if (!table || page.querySelector(".directory-tools")) return
  const articles = document.body.dataset.slug === "bases/articles.base"
  const topicDirectory = document.body.dataset.slug === "bases/topics.base"
  const items = Array.from(table.tBodies[0].rows, row => ({
    row,
    text: Array.from(row.cells, cell => cell.textContent).join(" ").toLocaleLowerCase(),
    slug: row.querySelector("a[data-slug]")?.dataset.slug,
    topics: [],
  }))
  const tools = document.createElement("div")
  tools.className = "directory-tools"
  const search = document.createElement("input")
  search.type = "search"
  search.placeholder = topicDirectory ? "Search topics or aliases" : "Search articles by title or source"
  search.setAttribute("aria-label", search.placeholder)
  const topic = document.createElement("select")
  topic.setAttribute("aria-label", "Filter articles by topic")
  topic.add(new Option("All topics", ""))
  const reset = document.createElement("button")
  reset.type = "button"
  reset.textContent = "Clear filters"
  tools.append(search, reset)
  page.prepend(tools)
  const meta = table.parentElement.querySelector(".bases-view-meta")
  meta?.setAttribute("role", "status")
  function filter() {
    const query = search.value.trim().toLocaleLowerCase()
    let matches = 0
    for (const item of items) {
      item.row.hidden = !item.text.includes(query) || Boolean(topic.value && !item.topics.includes(topic.value))
      if (!item.row.hidden) matches++
    }
    const noun = topicDirectory ? "topic" : "article"
    if (meta) meta.textContent = matches
      ? `${matches} ${noun}${matches === 1 ? "" : "s"}`
      : `No matching ${noun}s. Try clearing the filters.`
    reset.hidden = !search.value && !topic.value
  }
  search.addEventListener("input", filter)
  topic.addEventListener("change", filter)
  reset.addEventListener("click", () => {
    search.value = topic.value = ""
    filter()
    search.focus()
  })
  filter()
  if (articles) {
    const index = await fetchData
    const linkedTopics = new Set()
    for (const item of items) {
      item.topics = (index[item.slug]?.links ?? []).filter(link => link.startsWith("topics/") && index[link])
      for (const link of item.topics) linkedTopics.add(link)
    }
    for (const link of [...linkedTopics].sort((a, b) => index[a].title.localeCompare(index[b].title))) {
      topic.add(new Option(index[link].title, link))
    }
    search.after(topic)
  }
})
