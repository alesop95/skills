# Infraestructura y virtualización

En el trabajo administro el nodo Proxmox VE que aloja las máquinas virtuales de los servicios internos. A principios de 2025 pasé al nuevo host los servicios que corrían en el antiguo virtualizador: el gestor de licencias y el software de control de asistencia, reconstruidos sobre Windows Server 2022. En 2026 reconstruí sobre un sistema con soporte una aplicación de gestión histórica usada como archivo.

Para los servicios más recientes uso Docker Compose detrás de un proxy inverso: una plataforma de gestión de proyectos, el sitio web de la empresa, una aplicación de facturación y un asistente interno cuyo modelo corre en una GPU dedicada. También genero instantáneas de la infraestructura mediante la API REST de Proxmox.

Es trabajo de sistemas en una infraestructura empresarial pequeña, no ingeniería de plataformas a gran escala.

## Herramientas y tecnologías

Proxmox VE, Docker Compose, Docker, Ubuntu Server 24.04, Windows Server 2022, VMware vSphere, Nginx, Caddy, systemd, IIS, MariaDB, PostgreSQL, Ollama, PowerShell, Proxmox REST API.

## Dónde se ve

### En la empresa

*Los proyectos de empresa se describen sin los nombres de la empresa, sus clientes ni sus proveedores.*

- [Migración de un software de gestión heredado a un sistema operativo con soporte](https://alesop95.github.io/projects/es/company/legacy-management-software-migration/) (02/2026 - en curso): Reconstruí en una VM Ubuntu LTS en Proxmox una aplicación de gestión que funcionaba en un sistema sin soporte, con aplicación y base de datos en contenedores e instancias separadas de producción y pruebas.
- [Sitio web de la empresa intrawelt.com: migración, reconstrucción y puesta en producción](https://alesop95.github.io/projects/es/company/company-website-migration-containerization/) (07/2026 - en curso): Trasladé el sitio WordPress del alojamiento externo a una VM interna en tres contenedores y preparé staging en la LAN y producción cloud con SSH solo con clave y cortafuegos restringido; limité la base de datos a la interfaz local tras medir que el cortafuegos no protege los puertos publicados por Docker. El nuevo sitio está en producción desde el 16/11/2026.
- [Aplicación de integración con el ERP y parsing de datos de facturación](https://alesop95.github.io/projects/es/company/invoicing-data-integration-app/) (11/2024 - en curso): Asumí una aplicación que ya existía y la pasé de un solo puesto a una VM interna, con nginx como proxy inverso, un servicio systemd y staging separado de producción, y después endurecí la configuración de la VM.
- [Despliegue en contenedores de una plataforma de gestión de proyectos de código abierto](https://alesop95.github.io/projects/es/company/it-project-management-platform/) (10/2025, instalada y sin uso): Instalé OpenProject con Docker Compose en una VM Ubuntu 24.04 en Proxmox, configuré el correo saliente y amplié el disco cuando se llenó. La instancia está instalada pero no se usa.
- [Migración del software de control de presencia](https://alesop95.github.io/projects/es/company/time-attendance-software-management/) (02/2025, concluido): Migré el software de control de asistencia del antiguo host vSphere a Proxmox: la VM Windows entraba en bucle de reinicios tras el traslado directo, así que reconstruí IIS y MariaDB sobre Windows Server 2022. También diagnostiqué una avería del lector ligada a las VLAN.
- [Diseño y documentación de la red corporativa](https://alesop95.github.io/projects/es/company/network-infrastructure-documentation/) (10/2024 - en curso; repositorio de documentación desde 06/2026): Documento el nodo Proxmox (bridges, puertos físicos, runbook de reinicio) y un script PowerShell lee su API REST para generar instantáneas de la infraestructura; un segundo script compara la topología documentada con las instantáneas. La documentación se escribe con agentes de IA bajo mi control.
- [Migración y gestión del ciclo de vida de licencias de software](https://alesop95.github.io/projects/es/company/software-license-lifecycle-management/) (01/2025 - 03/2025): Pasé el gestor de licencias OCR de Windows Server 2012 R2 en el host antiguo a una VM Windows Server 2022 en Proxmox, eligiendo los pasos y resolviendo problemas de activación y de número de serie duplicado. El primer puesto reinstalado lee bien la licencia.
- [Plataforma interna de inteligencia artificial generativa](https://alesop95.github.io/projects/es/company/internal-generative-ai-platform/) (03/2025 - en curso): Contenedores (backend Node.js, frontend React, Qdrant) detrás de un proxy inverso, con inferencia Ollama en un host interno con una GPU compartida con otros servicios internos. Soy desarrollador y responsable del entorno; aquí el peso está en la aplicación y el host GPU más que en la virtualización.

### Experiencia anterior

*De documentos de trabajo anteriores a los repositorios de los proyectos; no hay una página pública que enlazar.*

- (2025-2026) Trabajé con un servidor Proxmox VE: conexión a las máquinas virtuales, reutilización de una imagen de disco como VM y reorganización de la red virtual en segmentos separados.
