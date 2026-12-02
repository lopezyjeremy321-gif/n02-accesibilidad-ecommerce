# AGENTS.md · N2 Accesibilidad para e-commerce pyme (EE. UU. y España)

Negocio listo para vender sobre la prueba técnica PP01 (`pp01-wcag-auditor`).

| Qué | Dónde / comando |
|---|---|
| Página de venta EN/ES con el escáner por marcador | `python scripts/build_site.py` → `site/` (Vercel `n02-accesibilidad-ecommerce`, Root Directory `site`) |
| Escáner (1 página, en el navegador del dueño) | `web/escaner.js` + `web/axe.min.js` (axe-core 4.10.2, MPL 2.0) + `web/axe-es.json` |
| Verificación (axe + escáner real en la tienda demo «antes» de PP01) | `python scripts/verify_site.py` |
| Documentos del negocio | `negocio/` (SOW, runbook, declaración de accesibilidad, plan de remediación, textos de plataformas, prospección, CRM, Creem) |

## Reglas
- **Prohibido sin aprobación de Jeremy:** enviar mensajes, publicar, auditar sitios sin autorización escrita, crear cuentas o pagos.
- Nunca prometer cumplimiento ni vender certificados u overlays. Frase obligatoria en informes: «This report documents conformance findings at a point in time. It is not a legal certification or a guarantee of compliance.»
- UE: prospectar solo B2C de 10–250 empleados y más de 2 M€. EE. UU.: prioridad a tiendas de US$1–25 M con overlay.
- Clientes demandados: coordinar con su abogado.
