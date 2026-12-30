# Monitorización, registros y gestión de endpoints

Construyo monitorización y recogida de registros para la infraestructura que superviso como Head of IT de una empresa de servicios lingüísticos. Las herramientas son mías, escritas en PowerShell y Python: un monitor diario de buzones con base de datos histórica y alertas por umbral, un script de instantánea que consulta la API del hipervisor y compara el resultado con la topología de red documentada, y un colector central de los accesos de los administradores de sistemas.

Las diseño para que la prueba la custodie alguien distinto de quien es objeto de ella, y las pruebo fuente por fuente, además de con pruebas locales. En estos proyectos no uso una suite de monitorización comercial, así que describo herramientas a medida y no la administración de una plataforma.

## Herramientas y tecnologías

Python, PowerShell, Proxmox VE REST API, systemd, Debian, SQLite, pytest, RFC 3161, SHA-256, Windows Task Scheduler, Microsoft Graph.

## Dónde se ve

### En la empresa

*Los proyectos de empresa se describen sin los nombres de la empresa, sus clientes ni sus proveedores.*

- [Reenvío de las alertas de una plataforma RMM a Telegram](https://alesop95.github.io/projects/es/company/rmm-alert-relay/) (07/2026 - en curso): Un servicio que consulta por API las alertas de la plataforma de gestión de endpoints y las reenvía a Telegram, con deduplicación y un filtro por organización que bloquea por defecto.
- [Colector central de los accesos de los administradores de sistemas](https://alesop95.github.io/projects/es/company/admin-access-log-collector/) (09/2026 - en curso): Escribí un colector central de los registros de acceso de los administradores, dividido en recogida, prueba y análisis, con sellos de tiempo RFC 3161 y lotes sellados. Cada garantía se declara una por una.
- [Toolkit de monitorización de buzones de correo corporativos](https://alesop95.github.io/projects/es/company/mailbox-monitoring-toolkit/) (05/2026 - en curso): Un script diario que recoge 22 métricas por buzón en una base de datos histórica y envía avisos en dos niveles al departamento de TI y a los titulares de los buzones. Soy su único autor y funciona a diario desde mayo de 2026.
- [Diseño y documentación de la red corporativa](https://alesop95.github.io/projects/es/company/network-infrastructure-documentation/) (10/2024 - en curso; repositorio de documentación desde 06/2026): Mantengo la topología de red como fuente de verdad estructurada, con un script PowerShell que fotografía la infraestructura virtual mediante la API REST de Proxmox y un segundo script que señala las diferencias con el estado documentado.

### Proyectos personales

- [windows-status](https://alesop95.github.io/projects/es/personal/windows-status/) (06/2026 - en curso): El estado de la máquina se regenera con scripts de solo lectura y dos fotografías se comparan para ver qué ha cambiado; los scripts para la monitorización continua con windows_exporter, Prometheus y Grafana están escritos y aún no en servicio.
