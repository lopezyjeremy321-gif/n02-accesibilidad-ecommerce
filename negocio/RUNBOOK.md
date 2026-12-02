# Runbook de entrega · Auditoría y remediación de accesibilidad

Herramienta: `pp01-wcag-auditor` (motor con Playwright + axe-core, checklist manual guiado, informe EN/ES).

1. **Arranque** — [ ] SOW y autorización escrita firmados · [ ] formulario de alta completo (URL, plataforma, plantillas, staging, fecha límite, ¿demanda o carta?) · [ ] si hay demanda: contacto con su abogado antes de empezar.
2. **Automático (día 1–2)** — [ ] `python -m auditor.cli` sobre cada plantilla y estado (menú abierto, modal, error de formulario) · [ ] contraste · [ ] árbol de accesibilidad.
3. **Manual (día 2–5)** — [ ] solo teclado: comprar un producto de principio a fin · [ ] NVDA (Windows) y VoiceOver (iPhone) en inicio, producto, carrito y pago · [ ] zoom 200 % y 400 %, reflujo 320 px · [ ] contenido en español (alt, subtítulos, idioma de página). **Anotar las horas reales** (para ajustar precios).
4. **Informe (día 5–7)** — [ ] hallazgos por criterio y gravedad, con captura y arreglo sugerido · [ ] plan de remediación priorizado (`PLAN-REMEDIACION.md`) · [ ] frase obligatoria de «no es certificación».
5. **Reunión por escrito** — [ ] resumen de 1 página: los 5 arreglos que más reducen riesgo y esfuerzo estimado.
6. **Remediación** — [ ] por bloques, un commit por arreglo citando el criterio WCAG · [ ] nunca overlays.
7. **Nueva prueba** — [ ] mismas plantillas y estados · [ ] informe de antes y después.
8. **Monitoreo** — [ ] re-auditoría automática semanal + muestreo manual mensual + informe · [ ] proponer la declaración de accesibilidad (`DECLARACION-ACCESIBILIDAD.md`).
9. **Venta cruzada** — corrección de cookies/Consent Mode (N15 / PP10) y protección del checkout.

Reglas: nunca auditar sin autorización escrita; nunca prometer cumplimiento; con clientes demandados, el abogado manda.
