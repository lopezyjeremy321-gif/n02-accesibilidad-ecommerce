// Escáner gratuito de accesibilidad (1 página) para usar en SU PROPIO sitio con el marcador de la página.
// Corre axe-core en su navegador, sobre la página que tiene abierta. No envía el resultado a ningún servidor.
// Antes de ejecutar pide confirmar que es el dueño o tiene autorización.
(function () {
  "use strict";
  var BASE = (document.currentScript && document.currentScript.src.replace(/\/escaner\.js.*$/, "")) || "https://n02-accesibilidad-ecommerce.vercel.app";
  var ES = /^es\b/i.test(navigator.language || "");
  var T = ES ? {
    t: "Revisión rápida de accesibilidad (1 página)", c: "Confirmo que soy el dueño de este sitio o tengo autorización para revisarlo.", go: "Revisar esta página", x: "Cerrar",
    w: "Revisando con axe-core…", r: "Problemas detectados automáticamente", n: "Ninguno detectado automáticamente. Las pruebas manuales (teclado, lector de pantalla) siguen haciendo falta.",
    nota: "Esto es una revisión automática y parcial de una sola página. No es una auditoría ni un certificado: las pruebas automáticas encuentran solo una parte de los problemas.",
    cta: "Pedir la auditoría completa", err: "Su sitio no permite cargar el revisor (política de seguridad). Escríbanos y lo revisamos con su autorización."
  } : {
    t: "Quick accessibility check (1 page)", c: "I confirm I own this site or am authorized to check it.", go: "Check this page", x: "Close",
    w: "Checking with axe-core…", r: "Issues detected automatically", n: "None detected automatically. Manual tests (keyboard, screen reader) are still needed.",
    nota: "This is an automated, partial check of one page. It is not an audit or a certificate: automated tests find only part of the issues.",
    cta: "Ask for the full audit", err: "Your site doesn't allow loading the checker (security policy). Write to us and we'll check it with your authorization."
  };
  var IMP = { critical: ES ? "crítico" : "critical", serious: ES ? "grave" : "serious", moderate: ES ? "moderado" : "moderate", minor: ES ? "menor" : "minor" };
  if (document.getElementById("n02-escaner")) return;
  var host = document.createElement("div");
  host.id = "n02-escaner";
  var root = host.attachShadow ? host.attachShadow({ mode: "open" }) : host;
  root.innerHTML = '<style>:host{all:initial}.p{position:fixed;z-index:2147483647;right:16px;bottom:16px;width:min(420px,calc(100vw - 32px));max-height:80vh;overflow:auto;background:#fffdf8;color:#121212;border:2px solid #121212;border-radius:12px;padding:16px;font:15px/1.5 system-ui,sans-serif;box-shadow:0 12px 30px rgba(0,0,0,.25)}h2{font:700 17px system-ui;margin:0 0 8px}label{display:flex;gap:8px;align-items:flex-start;margin:8px 0}button,a.b{font:700 14px system-ui;padding:8px 12px;border-radius:8px;border:2px solid #121212;background:#121212;color:#fff;cursor:pointer;text-decoration:none;display:inline-block;margin:4px 6px 0 0}button.s{background:#fff;color:#121212}li{margin:4px 0}.n{color:#4a463d;font-size:13px}:focus-visible{outline:3px solid #4b2ee0;outline-offset:2px}</style>'
    + '<section class="p" role="dialog" aria-label="' + T.t + '"><h2>' + T.t + '</h2><label><input type="checkbox" id="ok"> <span>' + T.c + '</span></label>'
    + '<div><button id="go" disabled>' + T.go + '</button><button class="s" id="x">' + T.x + '</button></div><div id="out" aria-live="polite"></div><p class="n">' + T.nota + '</p></section>';
  document.body.appendChild(host);
  var $ = function (s) { return root.querySelector(s); };
  $("#ok").addEventListener("change", function () { $("#go").disabled = !this.checked; });
  $("#x").addEventListener("click", function () { host.remove(); });
  $("#ok").focus();
  $("#go").addEventListener("click", function () {
    var out = $("#out");
    out.textContent = T.w;
    var s = document.createElement("script");
    s.src = BASE + "/axe.min.js";
    s.onerror = function () { out.textContent = T.err; };
    s.onload = function () {
      var listo = ES ? fetch(BASE + "/axe-es.json").then(function (r) { return r.json(); }).then(function (loc) { window.axe.configure({ locale: loc }); }).catch(function () {}) : Promise.resolve();
      listo.then(function () { return window.axe.run(document, { exclude: [["#n02-escaner"]], runOnly: { type: "tag", values: ["wcag2a", "wcag2aa", "wcag21a", "wcag21aa", "wcag22aa"] } }).then(function (r) {
        out.textContent = "";
        var h = document.createElement("h2");
        var nodos = r.violations.reduce(function (a, v) { return a + v.nodes.length; }, 0);
        h.textContent = r.violations.length ? T.r + ": " + r.violations.length + " (" + nodos + ")" : T.n;
        out.appendChild(h);
        var orden = { critical: 0, serious: 1, moderate: 2, minor: 3 };
        var ul = document.createElement("ul");
        r.violations.sort(function (a, b) { return orden[a.impact] - orden[b.impact]; }).slice(0, 8).forEach(function (v) {
          var li = document.createElement("li");
          li.textContent = "[" + (IMP[v.impact] || v.impact) + "] " + v.help + " · " + v.nodes.length;
          ul.appendChild(li);
        });
        out.appendChild(ul);
        var a = document.createElement("a");
        a.className = "b";
        a.href = BASE + (ES ? "/es/" : "/") + "#contacto";
        a.target = "_blank";
        a.rel = "noopener";
        a.textContent = T.cta;
        out.appendChild(a);
      }); }).catch(function () { out.textContent = T.err; });
    };
    document.head.appendChild(s);
  });
})();
