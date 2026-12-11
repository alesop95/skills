# ERP y aplicaciones de gestión

Como IT Manager superviso las aplicaciones de gestión de la empresa y escribo código que se conecta a ellas. Trabajo sobre todo con un ERP de código abierto a través de su interfaz XML-RPC: lectura de las líneas de pedido para los informes de facturación mensual, extracción de datos para el análisis comercial y carga de leads en el CRM.

También migro sistemas de gestión fuera de plataformas sin soporte, como una aplicación de gestión histórica trasladada de una versión de Ubuntu sin soporte a una soportada en contenedores, y un sistema de control de presencia llevado a un nuevo Windows Server. En el portal de clientes tomé decisiones de diseño sobre la integración con el ERP, hoy suspendida. No soy consultor de ERP: no configuro contabilidad ni módulos, integro las aplicaciones y las mantengo en producción.

## Herramientas y tecnologías

Odoo, XML-RPC, Python, Flask, Next.js, DuckDB, SQL, Docker, Proxmox VE, Ubuntu, Windows Server, IIS, MariaDB, Microsoft Graph.

## Dónde se ve

### En la empresa

*Los proyectos de empresa se describen sin los nombres de la empresa, sus clientes ni sus proveedores.*

- [Análisis de impacto e integraciones en el ERP de la empresa](https://alesop95.github.io/projects/es/company/erp-integration-impact-analysis/) (05/2025 - en curso): Análisis de impacto sobre el código del ERP de la empresa antes de cambiarlo: dónde se usan un campo, una regla o una vista, con enlaces a las líneas exactas, además de personalizaciones y un prototipo de integración entre un portal web y el ERP.
- [Aplicación de integración con el ERP y parsing de datos de facturación](https://alesop95.github.io/projects/es/company/invoicing-data-integration-app/) (11/2024 - en curso): Asumí una aplicación escrita por un excolega, la documenté y la trasladé a una máquina virtual interna. Lee del ERP las líneas de pedido por XML-RPC para construir el informe de facturación mensual. Más tarde reescribí también la lógica de conversión.
- [Análisis de datos comerciales de dos sistemas de gestión y del correo, con leads para el CRM](https://alesop95.github.io/projects/es/company/commercial-data-analysis-leads/) (11/2026 - en curso): Escribí el extractor de solo lectura del ERP por XML-RPC y el paso final que prepara los leads para el CRM, asignados a comerciales; por ahora solo se han cargado en una instancia de prueba. Soy responsable de la arquitectura y reviso las pull requests de otros miembros del equipo que escriben las vistas SQL.
- [Migración de un software de gestión heredado a un sistema operativo con soporte](https://alesop95.github.io/projects/es/company/legacy-management-software-migration/) (02/2026 - en curso): Reconstruí una aplicación de gestión histórica, hoy archivo de consulta, en una máquina virtual Ubuntu soportada, con contenedores e instancias separadas de producción y pruebas. Trabajo hecho con el grupo de trabajo.
- [Scenia®: portal SaaS multilingüe para un servicio de traducción](https://alesop95.github.io/projects/es/company/translation-service-portal/) (10/2024 - en curso): En el portal de clientes, desarrollado sobre todo por el equipo, amplié la integración con el ERP y tomé las decisiones de dominio que la sostienen, registradas como ADR: créditos al usuario, factura a la empresa, pedidos de venta en borrador. Nunca en producción; suspendida.

### Experiencia anterior

*De documentos de trabajo anteriores a los repositorios de los proyectos; no hay una página pública que enlazar.*

- (2025-2026) Desarrollé sobre el ERP con un flujo controlado con el socio externo de desarrollo: rama local, push a la instancia de pruebas, revisión y luego despliegue a producción.
- (2024-2026) Administré el ERP de la empresa que se usa para pedidos, compras y facturación: cambio de año de las secuencias, configuración del servidor de correo y diagnóstico de errores de sesión comunicados por los usuarios, documentados en tickets escritos.
