# Ciberseguridad y gobierno de TI

Me ocupo del gobierno de la seguridad informática como IT Manager de una empresa de servicios lingüísticos, donde soy el responsable técnico de la red y de los sistemas. En la práctica documento la infraestructura como fuente de verdad verificable contra el estado real, segmento la red, mantengo los registros de acceso de los administradores con un modelo de custodia que separa a quien administra de quien conserva la prueba, y traduzco los requisitos contractuales de seguridad de un cliente en medidas técnicas con sus evidencias.

Uso ISO/IEC 27001 como referencia para la documentación y para un portal interno que mantiene el inventario de activos y lo vincula a los controles del Anexo A; el portal funciona como piloto interno. No soy auditor ni consultor de certificación: trabajo en el lado técnico. En casa tengo un proyecto de red segmentada que por ahora es diseño documentado, no infraestructura en producción.

## Herramientas y tecnologías

ISO/IEC 27001, Proxmox VE, VLAN 802.1Q, PowerShell, Python, RFC 3161, SHA-256, Keycloak, PostgreSQL, Node.js, Fastify, React, OPNsense, Microsoft 365, Markdown, Git.

## Dónde se ve

### En la empresa

*Los proyectos de empresa se describen sin los nombres de la empresa, sus clientes ni sus proveedores.*

- [Atestación criptográfica de integridad de los documentos recibidos y de las traducciones](https://alesop95.github.io/projects/es/company/document-integrity-attestation/) (10/2026 - en curso): Traduje un requisito contractual de seguridad en un prototipo que registra las huellas de los documentos recibidos y las ancla a un sello de tiempo externo. Es un estudio con prototipo, aún no adoptado como medida de la empresa.
- [Diseño y documentación de la red corporativa](https://alesop95.github.io/projects/es/company/network-infrastructure-documentation/) (10/2024 - en curso; repositorio de documentación desde 06/2026): Mantengo la documentación de la red como fuente de verdad verificable contra la infraestructura real, con enfoque ISO/IEC 27001 para la seguridad de red. Decido y aplico la segmentación en VLAN; los agentes de IA redactan gran parte del texto bajo mi control. Dirijo el camino hacia la certificación ISO/IEC 27001:2022: unas cincuenta intervenciones en cuatro fases, cada una con su prueba de cierre y los controles del Anexo A que cumple, en un registro versionado; la parte técnica es mía, la dirección aprueba el alcance y los riesgos, y la certificación aún no se ha obtenido.
- [Portal de gestión de activos de TI y cumplimiento ISO/IEC 27001](https://alesop95.github.io/projects/es/company/it-asset-management-portal/) (06/2026 - en curso): Diseñé y desarrollé yo solo el portal con el inventario de activos de TI, incidentes, revisiones y la correspondencia con los 93 controles del Anexo A, con registro de auditoría append-only. Es un piloto interno; su efecto en las auditorías aún no está medido.
- [Colector central de los accesos de los administradores de sistemas](https://alesop95.github.io/projects/es/company/admin-access-log-collector/) (09/2026 - en curso): Diseñé un colector basado en el principio de que quien administra los sistemas no custodia la prueba de sus propios accesos. El proyecto está en curso y cada garantía que ofrecerá se declara una por una y se verifica mediante pruebas de aceptación.

### Proyectos personales

- [home-lab-cybersec-networking](https://alesop95.github.io/projects/es/personal/home-lab-cybersec-networking/) (01/2026 - en curso): Diseñé una red doméstica segmentada con cortafuegos dedicado, VLAN y monitorización de seguridad, y registré 50 decisiones de arquitectura. El cortafuegos tiene el sistema operativo instalado pero la red aún no está configurada: es diseño, no operación.

### Experiencia anterior

*De documentos de trabajo anteriores a los repositorios de los proyectos; no hay una página pública que enlazar.*

- (2025-2026) Estudié para certificaciones de seguridad (CISSP, CompTIA Security+, ISO/IEC 27001 Foundation y nanodegrees de seguridad para los perfiles de analyst, engineer y architect). Son itinerarios de estudio, no experiencia laboral.
- (2025) Trabajé en los documentos de seguridad de la información de la empresa: la política de seguridad según ISO/IEC 27001:2022 y el reglamento de uso de puestos, correo, internet y contraseñas.
