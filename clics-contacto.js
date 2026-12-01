(() => {
  const language = document.documentElement.lang;
  const page = location.pathname.replace(/\/index\.html$/, "/");
  const endpoint = "https://mac-server.tail011c69.ts.net/mrsalas-contactos";

  function record(event) {
    if (!event.isTrusted || event.defaultPrevented) return;
    if (event.type === "auxclick" && event.button !== 1) return;
    const link = event.target.closest?.("a[href]");
    if (!link) return;

    const destination = new URL(link.href);
    let channel;
    if (destination.protocol === "tel:") channel = "telefono";
    if (destination.protocol === "mailto:") channel = "correo";
    if (destination.protocol === "https:" && destination.hostname === "wa.me") channel = "whatsapp";
    if (!channel) return;

    fetch(endpoint, {
      method: "POST",
      body: JSON.stringify({ page, language, channel }),
      keepalive: true,
      credentials: "omit",
      referrerPolicy: "no-referrer"
    }).catch(() => {});
  }

  document.addEventListener("click", record);
  document.addEventListener("auxclick", record);
})();
