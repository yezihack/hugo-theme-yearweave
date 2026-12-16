document.addEventListener("DOMContentLoaded", function() {

  function copyText(text) {
    if (navigator.clipboard && typeof navigator.clipboard.writeText === "function") {
      return navigator.clipboard.writeText(text);
    }
    return new Promise((resolve, reject) => {
      try {
        const ta = document.createElement("textarea");
        ta.value = text;
        ta.style.position = "fixed";
        ta.style.opacity = "0";
        document.body.appendChild(ta);
        ta.select();
        document.execCommand("copy");
        document.body.removeChild(ta);
        resolve();
      } catch (err) {
        reject(err);
      }
    });
  }

  // Get code blocks
  const codeblocks = document.querySelectorAll("pre code");

  // Iterate over each to perform modifications
  codeblocks.forEach((codeblock) => {
    // Create copy button and container element
    const copyButton = document.createElement("button");
    copyButton.type = "button";
    copyButton.className = "copy-button";
    copyButton.setAttribute("aria-label", "Copy code");
    const container = document.createElement("div");
    container.className = "code-container";

    // Copy clicked closure
    copyButton.addEventListener("click", () => {
      const code = codeblock.textContent || "";
      copyText(code).then(() => {
        copyButton.className = "copy-success";
        setTimeout(() => {
          copyButton.className = "copy-button";
        }, 1000);
      }).catch(() => {
        // Ignore clipboard permission errors cleanly
      });
    });

    // Wrap the codeblock with the container
    codeblock.parentNode.insertBefore(container, codeblock);
    container.appendChild(codeblock);
    // Add the copy button to the container
    container.appendChild(copyButton);
  });
});
