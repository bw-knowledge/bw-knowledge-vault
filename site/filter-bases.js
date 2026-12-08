document.addEventListener("nav", () => {
  const page = document.querySelector(".bases-page")
  if (!page || page.querySelector(".directory-filter")) return
  const input = document.createElement("input")
  input.type = "search"
  input.className = "directory-filter"
  input.placeholder = "Filter rows…"
  input.setAttribute("aria-label", "Filter rows in this table")
  page.prepend(input)
  input.addEventListener("input", () => {
    const query = input.value.trim().toLocaleLowerCase()
    for (const table of page.querySelectorAll(".bases-table")) {
      const rows = Array.from(table.tBodies[0]?.rows ?? [])
      let matches = 0
      for (const row of rows) {
        row.hidden = !row.textContent.toLocaleLowerCase().includes(query)
        if (!row.hidden) matches++
      }
      const meta = table.parentElement.querySelector(".bases-view-meta")
      if (meta) {
        meta.dataset.original ??= meta.textContent
        meta.textContent = query ? `${matches} matching rows` : meta.dataset.original
      }
    }
  })
})
