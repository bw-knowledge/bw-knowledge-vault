import { QuartzConfig } from "./quartz/cfg"
import * as Plugin from "./quartz/plugins"

/**
 * Quartz 4 Configuration
 *
 * See https://quartz.jzhao.xyz/configuration for more information.
 */
const config: QuartzConfig = {
  configuration: {
    pageTitle: "Fieldwork Knowledge Hub",
    pageTitleSuffix: "",
    enableSPA: true,
    enablePopovers: true,
    analytics: null,
    locale: "en-GB",
    baseUrl: "fieldwork-knowledge-hub.lively-haze-8c82.workers.dev",
    ignorePatterns: ["private", "templates", ".obsidian"],
    defaultDateType: "modified",
    theme: {
      fontOrigin: "googleFonts",
      cdnCaching: true,
      typography: {
        header: "Hanken Grotesk",
        body: "Quattrocento",
        code: "IBM Plex Mono",
      },
      colors: {
        lightMode: {
          light: "#fcf5ed",
          lightgray: "#ddd5c7",
          gray: "#a49a87",
          darkgray: "#3a3a38",
          dark: "#111111",
          secondary: "#d8331f",
          tertiary: "#ff4b3c",
          highlight: "rgba(255, 75, 60, 0.10)",
          textHighlight: "#ffe4e0aa",
        },
        darkMode: {
          light: "#111111",
          lightgray: "#38342d",
          gray: "#7d7566",
          darkgray: "#ddd5c7",
          dark: "#fcf5ed",
          secondary: "#ff6a5c",
          tertiary: "#ff4b3c",
          highlight: "rgba(255, 75, 60, 0.14)",
          textHighlight: "rgba(255, 75, 60, 0.30)",
        },
      },
    },
  },
  plugins: {
    transformers: [
      Plugin.FrontMatter(),
      Plugin.CreatedModifiedDate({
        priority: ["frontmatter", "filesystem"],
      }),
      Plugin.SyntaxHighlighting({
        theme: {
          light: "github-light",
          dark: "github-dark",
        },
        keepBackground: false,
      }),
      Plugin.ObsidianFlavoredMarkdown({ enableInHtmlEmbed: false }),
      Plugin.GitHubFlavoredMarkdown(),
      Plugin.TableOfContents(),
      Plugin.CrawlLinks({ markdownLinkResolution: "shortest" }),
      Plugin.Description(),
    ],
    filters: [Plugin.RemoveDrafts()],
    emitters: [
      Plugin.AliasRedirects(),
      Plugin.ComponentResources(),
      Plugin.ContentPage(),
      Plugin.FolderPage(),
      Plugin.TagPage(),
      Plugin.ContentIndex({
        enableSiteMap: true,
        enableRSS: true,
      }),
      Plugin.Assets(),
      Plugin.Static(),
      Plugin.Favicon(),
      Plugin.NotFoundPage(),
      // Comment out CustomOgImages to speed up build time
    ],
  },
}

export default config
