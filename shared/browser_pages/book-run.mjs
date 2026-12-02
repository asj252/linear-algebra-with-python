// book_links.py prefixes this module with MyST's route-to-notebook mapping.
const editionBase = new URL(".", import.meta.url);
const edition = editionBase.pathname.split("/").filter(Boolean).at(-1);
const text = {
  en: ["Run on this page", "Open full notebook", "Python notebook", "Start with Run → Run All Cells. Then edit a cell and press Shift+Enter to run it again."],
  tc: ["在本頁執行", "開啟完整 Notebook", "Python 筆記本", "先選 Run → Run All Cells。修改程式格後，按 Shift+Enter 重新執行。"],
  sc: ["在本页运行", "打开完整 Notebook", "Python 笔记本", "先选 Run → Run All Cells。修改代码单元格后，按 Shift+Enter 重新运行。"],
}[edition];

function notebookControls(path) {
  const url = new URL("../lite/lab/index.html", editionBase);
  url.searchParams.set("path", path);
  const panel = document.createElement("div");
  panel.className = "book-notebook-controls";
  panel.dataset.path = path;
  const inline = document.createElement("details");
  const toggle = document.createElement("summary");
  toggle.textContent = text[0];
  inline.append(toggle);
  const link = document.createElement("a");
  link.href = url.href;
  link.textContent = text[1];
  link.target = "_blank";
  link.rel = "noopener";
  inline.addEventListener("toggle", () => {
    if (!inline.open || inline.querySelector("iframe")) return;
    const hint = document.createElement("p");
    hint.textContent = text[3];
    const frame = document.createElement("iframe");
    frame.title = text[2] + " · " + path;
    const inlineUrl = new URL(url);
    inlineUrl.searchParams.set("mode", "single-document");
    frame.src = inlineUrl.href;
    frame.addEventListener("load", () => {
      // The embedded editor gives the graph the space normally used by the file browser.
      const deadline = performance.now() + 180000;
      function fitEditor() {
        if (!frame.isConnected) return;
        const app = frame.contentWindow?.jupyterapp;
        const panel = app?.shell.currentWidget;
        if (panel?.context?.path === path && panel.sessionContext?.session?.kernel?.status === "idle") {
          app.shell.collapseLeft();
        } else if (performance.now() < deadline) {
          setTimeout(fitEditor, 250);
        }
      }
      fitEditor();
    }, {once: true});
    inline.append(hint, frame);
  });
  panel.append(inline, link);
  return panel;
}

let lastPanel;
function syncControls() {
  const heading = document.querySelector("main article h1");
  const host = heading?.parentElement;
  const route = decodeURIComponent(location.pathname.slice(editionBase.pathname.length)).replace(/\/$/, "");
  const path = notebookRoutes[route];
  if (path && lastPanel?.dataset.path === path && lastPanel.getRootNode().host === host) return;
  lastPanel?.remove();
  lastPanel = null;
  if (!path || !host) return;
  // Preserve MyST's light DOM during React hydration and client-side navigation.
  // The slot displays the original title, authors and other front matter.
  const root = host.shadowRoot ?? host.attachShadow({mode: "open"});
  if (!root.querySelector("slot")) {
    const style = document.createElement("link");
    style.rel = "stylesheet";
    style.href = new URL("book-run.css", import.meta.url).href;
    root.append(style, document.createElement("slot"));
  }
  lastPanel = notebookControls(path);
  root.append(lastPanel);
}

// The MyST theme can replace the article without reloading the document.
let pending = false;
const observer = new MutationObserver(() => {
  if (pending) return;
  pending = true;
  requestAnimationFrame(() => {
    pending = false;
    syncControls();
  });
});
observer.observe(document.body, {childList: true, subtree: true});
syncControls();
