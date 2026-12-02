// Formulario de alta: no envía nada a ningún servidor; arma un correo que el cliente revisa y envía desde su programa.
"use strict";
const f = document.getElementById("form-alta");
if (f) {
  const es = document.documentElement.lang === "es";
  f.addEventListener("submit", (ev) => {
    ev.preventDefault();
    const d = new FormData(f);
    const lineas = [...d.entries()].map(([k, v]) => `${f.querySelector(`[name="${k}"]`).dataset.etiqueta}: ${String(v).trim() || "—"}`);
    const asunto = encodeURIComponent((es ? "Alta accesibilidad: " : "Accessibility onboarding: ") + (d.get("url") || ""));
    const cuerpo = encodeURIComponent(lineas.join("\n"));
    window.location.href = `mailto:jeremy@jeiperdservices.com?subject=${asunto}&body=${cuerpo}`;
  });
}
