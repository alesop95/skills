# Administración de sistemas y diagnóstico de averías

Administro servidores e infraestructura virtual como IT Manager de una empresa de servicios lingüísticos, donde también soy quien diagnostica las averías. El trabajo que puedo documentar es sobre todo de migración: llevar máquinas Windows Server más antiguas y una aplicación histórica a sistemas con soporte, en un host de virtualización Proxmox VE.

Trabajo aislando la causa con mediciones antes de cambiar nada, por ejemplo separando un síntoma de segmentación de red de un fallo de hardware, y prefiero reconstruir un servicio antes que recuperar una máquina que no arranca. En mis proyectos aplico los mismos hábitos a la administración de Windows con PowerShell y tareas programadas.

## Herramientas y tecnologías

Proxmox VE, Windows Server 2022, Ubuntu Server 24.04 LTS, Docker, PowerShell, robocopy, Windows Task Scheduler, IIS, MariaDB, VMware vSphere.

## Dónde se ve

### En la empresa

*Los proyectos de empresa se describen sin los nombres de la empresa, sus clientes ni sus proveedores.*

- [Migración del software de control de presencia](https://alesop95.github.io/projects/es/company/time-attendance-software-management/) (02/2025, concluido): Diagnostiqué un lector biométrico que dejó de sincronizar atribuido a la segmentación en VLAN, y luego lo sustituí. Cuando la máquina virtual entró en un bucle de reinicios, migré sus servicios IIS y MariaDB a un nuevo Windows Server 2022.
- [Migración y gestión del ciclo de vida de licencias de software](https://alesop95.github.io/projects/es/company/software-license-lifecycle-management/) (01/2025 - 03/2025): Trasladé un gestor de licencias de red de Windows Server 2012 R2 a 2022 durante la sustitución del hipervisor, decidiendo yo los pasos. Descarté un instalador incompatible, activé en línea y reinstalé los puestos desde un punto de instalación administrativa para no superar las licencias.
- [Migración de un software de gestión heredado a un sistema operativo con soporte](https://alesop95.github.io/projects/es/company/legacy-management-software-migration/) (02/2026 - en curso): Reconstruí una aplicación de gestión heredada en una máquina virtual con un sistema con soporte, con contenedores e instancias separadas de producción y pruebas.

### Proyectos personales

- [sync-dev](https://alesop95.github.io/projects/es/personal/sync-dev/) (06/2026 - en curso): Una copia de seguridad personal para Windows hecha solo con herramientas nativas: robocopy, el Programador de tareas y PowerShell. Comprueba el disco de destino, la salud del volumen y el espacio antes de copiar y la reforcé tras fallos reales de disco.
- [windows-status](https://alesop95.github.io/projects/es/personal/windows-status/) (06/2026 - en curso): Escribí el sistema que lleva un Windows 11 recién instalado a un estado aligerado y documentado: un único menú guía la imagen inicial, el perfil, la verificación de las herramientas y un debloat en dos fases, con scripts genéricos versionados y los datos de cada máquina fuera del repositorio.

### Experiencia anterior

*De documentos de trabajo anteriores a los repositorios de los proyectos; no hay una página pública que enlazar.*

- (2025-2026) Escribí y apliqué procedimientos para reinstalar portátiles con Windows 11 o con una sesión live de Ubuntu, clonar discos y quitar el software del fabricante, con comprobaciones en PowerShell antes y después.
- (2024-2026) Atendí el soporte de primer nivel al equipo: iconos dañados en la barra, vistas previas de archivos perdidas, acceso a escritorio remoto, buzones bloqueados, con un breve procedimiento escrito por cada caso resuelto.
- (2024-2026) Administré el servidor compartido de memorias de traducción que usan los lingüistas: permisos sobre memorias y terminología, procedimientos de exportación, creación de proyectos e integración con el almacenamiento de archivos en la nube.
