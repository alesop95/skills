# Copias de seguridad, almacenamiento y recuperación ante desastres

En el trabajo configuré la copia de seguridad de las máquinas virtuales en un NAS de red con trabajos programados y realicé pruebas de restauración aislada: la VM se restaura apagada y sin red, y el contenido se comprueba con hashes SHA-256. También investigué la velocidad de las copias con mediciones sucesivas.

Escribí un script PowerShell que maneja con AutoHotkey el exportador de memorias de traducción, que no tiene interfaz programable, creando carpetas con fecha y una política de retención. En 2026 preparé en el NAS un recurso compartido cifrado para una nueva exportación cuyo código es de un colega.

En proyectos personales construí una copia local con robocopy que comprueba el disco de destino, y copias cifradas con age en almacenamiento de objetos para un gestor de contraseñas autoalojado, con una restauración probada. Un NAS doméstico con pool ZFS en espejo sigue en montaje.

## Herramientas y tecnologías

Proxmox VE, PowerShell, AutoHotkey, Windows Task Scheduler, robocopy, age, rclone, SQLite, TrueNAS SCALE, ZFS.

## Dónde se ve

### En la empresa

*Los proyectos de empresa se describen sin los nombres de la empresa, sus clientes ni sus proveedores.*

- [Automatizaciones para la producción lingüística](https://alesop95.github.io/projects/es/company/translation-production-automation/) (10/2024 - en curso): Escribí los scripts de PowerShell y AutoHotkey que exportan las memorias de traducción a carpetas fechadas con retención, como tarea programada. En 2026 preparé el nuevo destino en un NAS de la empresa con acceso restringido y transporte cifrado.
- [Diseño y documentación de la red corporativa](https://alesop95.github.io/projects/es/company/network-infrastructure-documentation/) (10/2024 - en curso; repositorio de documentación desde 06/2026): Configuré los trabajos de copia de las VM de Proxmox en un NAS de red y realicé pruebas de restauración aislada: VM restaurada apagada y sin red, contenido verificado con hashes SHA-256. Investigué la velocidad de las copias con mediciones sucesivas.

### Proyectos personales

- [sync-dev](https://alesop95.github.io/projects/es/personal/sync-dev/) (06/2026 - en curso): Copia local de mis proyectos de desarrollo solo con herramientas nativas de Windows: instantáneas con fecha mediante robocopy, retención por ventana y comprobaciones de modelo, salud y espacio del disco en cada copia. Escribí pruebas de regresión y un código de salida por fallo.
- [home-lab-cybersec-networking](https://alesop95.github.io/projects/es/personal/home-lab-cybersec-networking/) (01/2026 - en curso): Estoy montando un NAS TrueNAS SCALE con pool ZFS en espejo a partir de cuatro equipos de sobremesa retirados, y planifiqué el crecimiento del pool y la exportación y recuperación de la configuración del sistema. Las pruebas de recuperación están planificadas, aún no hechas.
- [pw-manager](https://alesop95.github.io/projects/es/personal/pw-manager/) (06/2026 - en curso): Copias de la base de datos de un Vaultwarden autoalojado: copia coherente de SQLite, cifrado con age, subida a almacenamiento de objetos con rclone y retención de 30 días. Verifiqué la recuperación de la clave SSH desde el paquete cifrado tras reiniciar la VM.

### Experiencia anterior

*De documentos de trabajo anteriores a los repositorios de los proyectos; no hay una página pública que enlazar.*

- (2025-2026) Estudié continuidad de negocio y recuperación ante desastres: el papel del responsable de seguridad, los estándares de gestión de la continuidad y las certificaciones relacionadas.
- (2025) Documenté y probé la restauración de un puesto desde una copia cifrada de la plataforma de gestión de endpoints y la creación de archivos de buzones de Exchange Online con comprobación de cuota.
