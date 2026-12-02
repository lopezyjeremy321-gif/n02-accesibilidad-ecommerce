# Decisiones · N2

1. **Escáner gratuito como marcador (bookmarklet)**: el dueño lo pulsa en su propia tienda, confirma que tiene autorización y axe-core corre en su navegador. Sin servidor, sin escanear a nadie desde fuera y sin recibir datos. Si la tienda bloquea scripts externos (CSP), la página ofrece revisarla con autorización escrita.
2. **axe-core alojado en el propio sitio** (4.10.2, MPL 2.0, descargado de npm) con la traducción al español; CORS abierto solo para `escaner.js`, `axe.min.js` y `axe-es.json`.
3. **El panel del escáner vive en un shadow DOM** para no heredar ni romper los estilos de la tienda.
4. **Sitio propio** en lugar de tocar `studio.jeiperdservices.com`: la integración en `/accessibility` y `/es/accesibilidad` la decide Jeremy.
5. **Identidad de PP01** (papel, tinta, violeta, lima; Syne + Atkinson Hyperlegible + Space Mono) y el anillo de foco visible como firma del titular.
6. **Precios del encargo** con los de lanzamiento de la auditoría de Muse mientras no haya reseñas.
