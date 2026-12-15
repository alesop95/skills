# Diseño y seguridad de redes

En el trabajo soy el responsable técnico de la red: decido los cambios y los aplico yo mismo o con el proveedor de soporte. Segmenté la LAN en VLAN para personal, invitados y telefonía, sustituí los puntos de acceso por modelos Wi-Fi 7 gestionados desde la nube y administro el firewall de la sede.

También sigo el enlace IPsec con un centro de datos externo. La topología vive en un archivo JSON versionado, del que se generan el mapa de red y las comprobaciones de desviación frente a las instantáneas de los equipos. La documentación se escribe con agentes de IA bajo mi control.

He escrito procedimientos propios sobre la gestión de dominios: DNS, autenticación del correo con SPF, DKIM y DMARC, certificados wildcard y migración de sitios y alojamiento.

Fuera del trabajo diseñé una red doméstica segmentada con OPNsense y VLAN 802.1Q. Eso es solo diseño: el firewall tiene el sistema operativo instalado, pero la red aún no está configurada.

## Herramientas y tecnologías

VLAN 802.1Q, OPNsense, IPsec, firewall, cloud-managed Wi-Fi 7, PowerShell, Python, JSON, Markdown.

## Dónde se ve

### En la empresa

*Los proyectos de empresa se describen sin los nombres de la empresa, sus clientes ni sus proveedores.*

- [Diseño y documentación de la red corporativa](https://alesop95.github.io/projects/es/company/network-infrastructure-documentation/) (10/2024 - en curso; repositorio de documentación desde 06/2026): VLAN para personal, invitados y telefonía, puntos de acceso Wi-Fi 7 gestionados desde la nube, firewall de la sede y túnel IPsec a un centro de datos externo. Decido y aplico los cambios con el proveedor; la topología es un JSON que genera el mapa.

### Proyectos personales

- [home-lab-cybersec-networking](https://alesop95.github.io/projects/es/personal/home-lab-cybersec-networking/) (01/2026 - en curso): Diseño de una red doméstica segmentada con firewall OPNsense, VLAN 802.1Q y DNS interno, con alternativas comparadas y decisiones registradas. Es diseño: el firewall tiene el sistema operativo instalado, la red no está configurada y el switch y los puntos de acceso no están comprados.

### Experiencia anterior

*De documentos de trabajo anteriores a los repositorios de los proyectos; no hay una página pública que enlazar.*

- (2026) Revisé la configuración de la red de la oficina y del firewall y diseñé la segmentación para el servidor de virtualización, dejando el firewall en la capa 3 y llevando el etiquetado de VLAN al switch y al hipervisor.
- (2025-2026) Mantuve el acceso remoto del personal (guía del cliente VPN, escritorio remoto en los puestos) y los procedimientos de la centralita telefónica, incluidos el desvío de grupo y las comprobaciones del tráfico saliente.
