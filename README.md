# Accesibilidad para e-commerce pyme (N2) · negocio listo para vender

> **¿Lo quieres hecho en tu negocio?** Este repositorio es la demo de un servicio de Jeiperd Solutions:
> [Auditoría y corrección WCAG 2.2 AA, desde $1.500](https://jeiperd-servicios.vercel.app/es/accesibilidad/) · [English](https://jeiperd-servicios.vercel.app/accessibility/)

Página de venta en inglés y español con un **escáner gratuito de una página** que el dueño ejecuta en su propia tienda (marcador con axe-core, con confirmación de autorización), y todo lo necesario para vender y entregar: SOW con la cláusula de «no es certificación», runbook, declaración de accesibilidad, plan de remediación priorizado, textos para plataformas, prospección con la segmentación obligatoria, CRM y productos para Creem. Prueba técnica: [PP01 · auditor WCAG](https://pp01-wcag-auditor.vercel.app/es/).

Página: https://n02-accesibilidad-ecommerce.vercel.app/es/ · Inglés: https://n02-accesibilidad-ecommerce.vercel.app/ · Resumen: [ES](https://n02-accesibilidad-ecommerce.vercel.app/resumen-es.pdf) · [EN](https://n02-accesibilidad-ecommerce.vercel.app/resumen-en.pdf)

> Nada se envía, publica, audita ni cobra sin la aprobación de Jeremy. Ver [PENDIENTES](PENDIENTES.md).

![Escáner en la tienda demo](docs/capturas/escaner-en-tienda-demo.png)

## Verificado
| Prueba | Resultado |
|---|---|
| Escáner inyectado (como el marcador) en la tienda demo «antes» de PP01 | pide confirmar la autorización antes de ejecutar: **sí** · «Problemas detectados automáticamente: 6 (17)», en español |
| axe (WCAG 2.2 AA) en EN, ES y el alta, claro y oscuro | **0 violaciones** · sin scroll horizontal en móvil |

## Documentos (`negocio/`)
[SOW EN/ES](negocio/SOW.md) · [Runbook](negocio/RUNBOOK.md) · [Declaración de accesibilidad](negocio/DECLARACION-ACCESIBILIDAD.md) · [Plan de remediación](negocio/PLAN-REMEDIACION.md) · [Textos de plataformas](negocio/TEXTOS-PLATAFORMAS.md) · [Prospección](negocio/PROSPECCION.md) · [CRM](negocio/CRM.csv) · [Creem](negocio/CREEM-PRODUCTOS.md)

Código MIT. axe-core © Deque Systems, MPL 2.0 (`web/AXE-LICENSE.txt`). Jeremy López · Jeiperd Solutions · jeremy@jeiperdservices.com
