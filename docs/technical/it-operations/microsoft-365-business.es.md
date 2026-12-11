# Administración de Microsoft 365

Administro Microsoft 365 para una empresa de servicios lingüísticos como IT Manager, sobre todo con scripts y menos desde el portal de administración. Uso PowerShell con Exchange Online y la API Microsoft Graph, con aplicaciones registradas que tienen solo permisos de lectura concedidos por el administrador, y autenticación por certificado cuando una tarea debe ejecutarse sin supervisión.

El trabajo que puedo mostrar abarca tres áreas: la monitorización de ocupación y cuotas de los buzones con avisos programados, la exportación de buzones completos a un archivo estático verificado, y la extracción de conversaciones de chat con cadena de custodia documentada. En cada caso compruebo la integridad contando elementos frente al servidor y dejo el borrado como fase separada y manual.

También anoto los límites que encontré, como un requisito de licencia que me llevó a exportar desde un cliente de escritorio en lugar de la herramienta del lado del servidor.

## Herramientas y tecnologías

Microsoft 365, Exchange Online, Microsoft Graph, PowerShell, Outlook COM automation, PST files, SQLite, Python, openpyxl, Windows Task Scheduler, SHA-256.

## Dónde se ve

### En la empresa

*Los proyectos de empresa se describen sin los nombres de la empresa, sus clientes ni sus proveedores.*

- [Toolkit de exportación y archivado de buzones de correo](https://alesop95.github.io/projects/es/company/mailbox-export-archiving-toolkit/) (06/2026, concluido): Exporté dos buzones compartidos completos con su archivo desde Outlook clásico, porque la herramienta del lado del servidor exigía una licencia adicional. Probé la integridad con recuentos por carpeta, archivé con SHA-256 y escribí un script Graph para los chats.
- [Toolkit de monitorización de buzones de correo corporativos](https://alesop95.github.io/projects/es/company/mailbox-monitoring-toolkit/) (05/2026 - en curso): Escribí y ejecuto cada día un script que lee todos los buzones con Graph y Exchange Online con autenticación por certificado, guarda 22 métricas por buzón en SQLite y envía avisos al 80% y al 95% de ocupación. Funciona a diario desde mayo de 2026.
- [Adquisición documentada de conversaciones con cadena de custodia](https://alesop95.github.io/projects/es/company/conversation-evidence-acquisition/) (11/2026 - en curso): Construí herramientas PowerShell y Python que adquieren una conversación directa con Microsoft Graph solo tras un encargo firmado, y producen vistas legibles, archivo técnico, acta en PDF y manifiesto SHA-256, cotejando cada mensaje entre las copias.

### Experiencia anterior

*De documentos de trabajo anteriores a los repositorios de los proyectos; no hay una página pública que enlazar.*

- (2024-2026) Administré el tenant de Microsoft 365: creación de cuentas para los nuevos compañeros y de sus carpetas en la nube, archivos de los buzones y un plan de acción para la autenticación multifactor.
