(() => {
  "use strict";
  const print = document.querySelector("[data-ds5-print]");
  if (print) {
    print.hidden = false;
    print.addEventListener("click", () => window.print());
  }
  for (const button of document.querySelectorAll("[data-ds5-copy]")) {
    const id = button.dataset.ds5Copy;
    const source = document.getElementById(id);
    const status = document.querySelector('[data-ds5-status="' + id + '"]');
    if (!source || !status) continue;
    button.hidden = false;
    button.addEventListener("click", async () => {
      if (navigator.clipboard && typeof navigator.clipboard.writeText === "function") {
        try {
          await navigator.clipboard.writeText(source.value);
          status.textContent = "已复制。";
          return;
        } catch (_) {}
      }
      source.hidden = false;
      source.focus();
      source.select();
      source.setSelectionRange(0, source.value.length);
      try {
        if (document.execCommand("copy")) {
          source.hidden = true;
          button.focus();
          status.textContent = "已复制。";
          return;
        }
      } catch (_) {}
      status.textContent = "已选中文本，请手动复制。";
    });
  }
})();
