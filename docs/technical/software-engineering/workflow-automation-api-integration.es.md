# Automatización de flujos e integración de API

Automatizo el trabajo repetitivo y conecto sistemas que no se comunican entre sí. En la empresa significa un backend que enlaza un portal de clientes con un sistema de gestión de proyectos y un motor de traducción automática, scripts que preparan el material a traducir, una copia de seguridad diaria de las memorias de traducción manejada a través de una herramienta sin interfaz programable, y un kit de monitorización de buzones con tareas programadas y alertas.

En proyectos personales escribí un bot de Telegram y un script que actualiza una lista de precios en Excel desde una API REST pública. Escribo sobre todo Python y PowerShell, con tareas programadas para ejecutarlos. Parte del trabajo es de otros miembros del equipo y digo qué parte es mía; algunos proyectos personales están parados.

## Herramientas y tecnologías

Python, PowerShell, FastAPI, Microsoft Graph, Exchange Online PowerShell, Windows Task Scheduler, AutoHotkey, SQLite, openpyxl, REST API, python-telegram-bot, xlwings, Docker.

## Dónde se ve

### En la empresa

*Los proyectos de empresa se describen sin los nombres de la empresa, sus clientes ni sus proveedores.*

- [Automatizaciones para la producción lingüística](https://alesop95.github.io/projects/es/company/translation-production-automation/) (10/2024 - en curso): Scripts de Python que preparan el material para traducir y una copia diaria en PowerShell de las memorias de traducción, con AutoHotkey que maneja la herramienta de exportación, retención y tarea programada. Escritos por mí, con el equipo en una carpeta. El flujo se está llevando ahora a un nuevo destino de red.
- [Backend de integración para un servicio de traducción](https://alesop95.github.io/projects/es/company/translation-integration-backend/) (11/2025 - en curso): Backend REST que enlaza el portal de clientes con un sistema de gestión de proyectos de traducción y un motor de traducción automática, del presupuesto al primer borrador. Sobre todo obra del equipo. Creé el repositorio, hice la revisión de seguridad y corregí los créditos.
- [Análisis de impacto e integraciones en el ERP de la empresa](https://alesop95.github.io/projects/es/company/erp-integration-impact-analysis/) (05/2025 - en curso): La integración entre el portal y el ERP crea los registros automáticamente en lugar de a mano; es un prototipo, documentado como aún no apto para producción.
- [Reenvío de las alertas de una plataforma RMM a Telegram](https://alesop95.github.io/projects/es/company/rmm-alert-relay/) (07/2026 - en curso): Se ejecuta como tarea programada y está cubierto por pruebas contra servicios simulados, así que se puede cambiar sin tocar la plataforma real.
- [Toolkit de monitorización de buzones de correo corporativos](https://alesop95.github.io/projects/es/company/mailbox-monitoring-toolkit/) (05/2026 - en curso): Un kit en PowerShell, escrito y operado por mí, que lee todos los buzones con Microsoft Graph y autenticación por certificado, guarda 22 métricas en SQLite y envía alertas por umbral. Los informes Excel los produce Python. En uso diario desde mayo de 2026.

### Proyectos personales

- [telegram-bot](https://alesop95.github.io/projects/es/personal/telegram-bot/) (09/2025 - 06/2026, en pausa): Un bot de Telegram en Python con botones inline, plantillas y ajustes por usuario, con SQLite en local y PostgreSQL en la nube, archivos Docker y un workflow de GitHub Actions. La programación de mensajes sigue en desarrollo. El proyecto está parado.

### Experiencia anterior

*De documentos de trabajo anteriores a los repositorios de los proyectos; no hay una página pública que enlazar.*

- (2024-2026) Automaticé la entrada de pedidos de servicio desde el portal de un cliente en el ERP: un asistente que carga sus listas de trabajo, un wrapper que crea pedidos de venta e informes de servicios.
