# Decisiones · N2

1. **Escáner gratuito como marcador (bookmarklet)**: el dueño lo pulsa en su propia tienda, confirma que tiene autorización y axe-core corre en su navegador. Sin servidor, sin escanear a nadie desde fuera y sin recibir datos. Si la tienda bloquea scripts externos (CSP), la página ofrece revisarla con autorización escrita.
2. **axe-core alojado en el propio sitio** (4.10.2, MPL 2.0, descargado de npm) con la traducción al español; CORS abierto solo para `escaner.js`, `axe.min.js` y `axe-es.json`.
3. **El panel del escáner vive en un shadow DOM** para no heredar ni romper los estilos de la tienda.
4. **Sitio propio** en lugar de tocar `studio.jeiperdservices.com`: la integración en `/accessibility` y `/es/accesibilidad` la decide Jeremy.
5. **Identidad de PP01** (papel, tinta, violeta, lima; Syne + Atkinson Hyperlegible + Space Mono) y el anillo de foco visible como firma del titular.
6. **Precios del encargo** con los de lanzamiento de la auditoría de Muse mientras no haya reseñas.

## 2026-12-02 · Precios aprobados y Creem

- **Precios aprobados por delegación**: Jeremy delegó la aprobación en el chat el 2026-12-02 («sé tú el juez»). Se aprueban los precios ya publicados; se revisan tras el primer cliente real con horas medidas.
- Productos creados en Creem (merchant of record, tienda Jeiperd, modo live, categoría fiscal «Digital goods or service»). Solo productos de precio fijo; lo que es «desde» o a medida sigue por presupuesto.
- La página muestra una sección «Contratar / Buy» generada por `scripts/creem.py` a partir de `negocio/creem-links.json`.

| Producto | Precio | Enlace de pago |
|---|---|---|
| Accessibility audit · up to 10 templates | US$1,500 | https://www.creem.io/payment/prod_4AqavfS8G4L3HwLB7SxAcT |
| Accessibility audit · up to 25 templates | US$3,000 | https://www.creem.io/payment/prod_7Fc8x1SASsWUorrs5VynoL |
| Accessibility audit · large or bilingual store | US$6,000 | https://www.creem.io/payment/prod_1cofMRV1P5Hws1bTSzSCFr |
| Accessibility monitoring | US$150/mes | https://www.creem.io/payment/prod_6cGs5hfyOZXhPDRqtqR5R3 |

