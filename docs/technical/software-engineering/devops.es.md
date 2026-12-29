# Pruebas, CI/CD y despliegue

Configuro pruebas, integración continua y despliegues repetibles para el software que escribo. En los proyectos personales uso pipelines de GitHub Actions, pruebas unitarias y de extremo a extremo con Vitest y Playwright, contenedores con Docker e infraestructura descrita como código con Terraform.

En la empresa despliego herramientas internas en máquinas virtuales y VPS: Nginx o Caddy delante, systemd o PM2 como gestores de procesos, sondas de solo lectura que comprueban el servidor antes y después de cada despliegue, y linters y comprobación de tipos como puerta de la pipeline. En Scenia el procedimiento de despliegue es mío, mientras que el código de la aplicación es en su mayor parte del equipo.

Mi nivel es el de un desarrollador que también opera lo que entrega, no el de un release engineer dedicado. Varias pipelines cubren proyectos parados o aún sin producción, y los marco como tales.

## Herramientas y tecnologías

GitHub Actions, Docker, Docker Compose, Terraform, Playwright, Vitest, pytest, Nginx, Caddy, systemd, PM2, Ruff, Mypy, Firebase Hosting, Proxmox VE, Lighthouse CI, Prometheus, Grafana.

## Dónde se ve

### En la empresa

*Los proyectos de empresa se describen sin los nombres de la empresa, sus clientes ni sus proveedores.*

- [Sitio web de la empresa intrawelt.com: migración, reconstrucción y puesta en producción](https://alesop95.github.io/projects/es/company/company-website-migration-containerization/) (07/2026 - en curso): En el sitio web de la empresa intrawelt.com, del que soy coautor, dirijo los entornos y el despliegue: tres ramas para tres máquinas, staging en la LAN, producción en un servidor cloud, las pull requests de despliegue incluida la puesta en producción del 16/11/2026, y la regla de que cada corrección pasa por staging con una sola pull request.
- [Verificación de calidad de traducciones con LLM locales y vía API](https://alesop95.github.io/projects/es/company/translation-qa-verifier/) (10/2026 - en curso): Añadí la puerta de CI con Ruff y Mypy sin avisos, un banco de pruebas por idioma con defectos inyectados y comprobaciones deterministas. Solo el código de las primeras fases es de otro autor. La instalación en el servidor está pendiente.
- [Atestación criptográfica de integridad de los documentos recibidos y de las traducciones](https://alesop95.github.io/projects/es/company/document-integrity-attestation/) (10/2026 - en curso): Definí la política de firma de código y distribución, creé la autoridad de firma de la empresa y el certificado y publiqué la primera versión firmada del prototipo, en versiones fechadas. La herramienta sigue siendo una propuesta, no una medida adoptada.
- [Aplicación de integración con el ERP y parsing de datos de facturación](https://alesop95.github.io/projects/es/company/invoicing-data-integration-app/) (11/2024 - en curso): Asumí una aplicación que funcionaba en un solo puesto, la documenté paso a paso y la puse en servicio en una máquina virtual interna detrás de un proxy inverso, con entornos de prueba y de producción separados.
- [Colector central de los accesos de los administradores de sistemas](https://alesop95.github.io/projects/es/company/admin-access-log-collector/) (09/2026 - en curso): Escribí los módulos Python y una suite pytest que incluye mutaciones introducidas a propósito para comprobar que las pruebas las detectan, más un runbook por cada fuente de logs. La prueba de aceptación real se mantiene separada de las pruebas locales.
- [Scenia®: portal SaaS multilingüe para un servicio de traducción](https://alesop95.github.io/projects/es/company/translation-service-portal/) (10/2024 - en curso): Escribí el procedimiento de despliegue repetible, con sondas de solo lectura antes y después, califiqué el nuevo runtime de Node.js y añadí la observación de los límites de frecuencia en Nginx. La mayor parte del código de la aplicación es del equipo.

### Proyectos personales

- [trader-bot](https://alesop95.github.io/projects/es/personal/trader-bot/) (06/2026, en pausa): Un stack Docker con IB Gateway, PostgreSQL, Prometheus y Grafana, comprobaciones de salud y un workflow de despliegue por SSH, con pruebas unitarias. Parado: el bot nunca entró en operación, así que la ruta de despliegue nunca se usó en producción.
- [blog](https://alesop95.github.io/projects/es/personal/blog/) (05/2026 - en curso): Una pipeline de GitHub Actions que compila y publica el sitio estático en GitHub Pages, con una puerta de calidad de TypeScript, Biome, Vitest, Playwright con comprobaciones de accesibilidad axe-core y Lighthouse CI. La prueba de accesibilidad aún tiene fallos de contraste conocidos.
- [frontend-evolution-drum-machine](https://alesop95.github.io/projects/es/personal/frontend-evolution-drum-machine/) (12/2026, finalizado): Un flujo de GitHub Actions con siete trabajos que contrasta 27 módulos con su código fuente, ejecuta 26 laboratorios con y sin la solución, y prueba y compila seis aplicaciones, con cada acción fijada a un commit. Verifica el curso; no publica nada.
- [civitanext](https://alesop95.github.io/projects/es/personal/civitanext/) (07/2026 - en curso): Una suite de pruebas con Vitest y Playwright sobre un Postgres real y una CI que arranca también la app en el runtime de Cloudflare Workers. El despliegue está preparado pero no hecho, en la plataforma elegida, Cloudflare Workers con Neon.
- [my-wedding-day](https://alesop95.github.io/projects/es/personal/my-wedding-day/) (04/2026 - en curso): Una pipeline de CI de cuatro trabajos (app, funciones, reglas de Firestore, extremo a extremo con Playwright sobre emuladores), dos entornos descritos en Terraform con el plan leído antes de aplicarlo y scripts de despliegue y migración de datos. Todo escrito por mí.
