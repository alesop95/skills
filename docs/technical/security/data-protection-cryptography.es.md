# Protección de datos, pruebas digitales y criptografía

Me ocupo de la protección de datos, las pruebas digitales y la criptografía de forma práctica: mantener los datos donde deben estar y hacer verificables las copias. En la empresa eso significa una pipeline que responde a los cuestionarios de seguridad de los clientes sin que contenido de los clientes entre en el repositorio, el archivado de buzones y chats verificado con SHA-256 y recuento de elementos, una herramienta que adquiere una conversación por encargo firmado y produce un paquete verificable, y un prototipo que ancla las huellas de los documentos a un sello de tiempo externo.

En proyectos personales aplico los mismos hábitos: filtros de anonimización antes de publicar, catálogos de pruebas con hash y reglas del lado servidor en una aplicación con datos reales de invitados. Uso las primitivas criptográficas (hashes, sellos de tiempo, firmas, copias de seguridad con clave pública) como usuario e integrador; he diseñado, pero aún no implementado, un módulo de cifrado del lado cliente.

## Herramientas y tecnologías

SHA-256, RFC 3161, PowerShell, Python, Microsoft Graph, Exchange Online PowerShell, Authenticode, X.509, C#, DuckDB, Parquet, GPG, age, Firebase Authentication, Firestore, scrypt, Microsoft Entra ID, pytest.

## Dónde se ve

### En la empresa

*Los proyectos de empresa se describen sin los nombres de la empresa, sus clientes ni sus proveedores.*

- [Adquisición documentada de conversaciones con cadena de custodia](https://alesop95.github.io/projects/es/company/conversation-evidence-acquisition/) (11/2026 - en curso): Escribí la herramienta que adquiere una conversación en cinco archivos, con acta en PDF y manifiesto SHA-256 cuya huella se conserva aparte. Se detiene antes de leer las credenciales hasta que el encargo está firmado, y el acta declara sus límites.
- [Atestación criptográfica de integridad de los documentos recibidos y de las traducciones](https://alesop95.github.io/projects/es/company/document-integrity-attestation/) (10/2026 - en curso): Elegí y prototipé un registro de hashes encadenados anclado a un sello de tiempo RFC 3161 externo, en lugar de una clave custodiada internamente, y firmé el programa con Authenticode. Sigue siendo una propuesta, no adoptada.
- [Colector central de los accesos de los administradores de sistemas](https://alesop95.github.io/projects/es/company/admin-access-log-collector/) (09/2026 - en curso): Diseñé la cadena de integridad: lotes de registros vinculados a sellos de tiempo RFC 3161, verificados, sellados y copiados a un depósito separado que se vuelve a leer. Las pruebas incluyen mutaciones introducidas a propósito para comprobar que los controles las detectan.
- [Toolkit de exportación y archivado de buzones de correo](https://alesop95.github.io/projects/es/company/mailbox-export-archiving-toolkit/) (06/2026, concluido): Archivé dos buzones compartidos, demostrando la integridad con el recuento de elementos carpeta por carpeta y copiando con verificación SHA-256. También escribí un script de solo permisos de lectura para extraer chats. El vaciado de los buzones es una fase aparte, aún no realizada.
- [Análisis de datos comerciales de dos sistemas de gestión y del correo, con leads para el CRM](https://alesop95.github.io/projects/es/company/commercial-data-analysis-leads/) (11/2026 - en curso): Fijé las reglas sobre los datos de esta pipeline, construida con un compañero: servidor dedicado del que los datos no salen, extractores de solo lectura únicamente en los buzones autorizados, correo en disco cifrado, acceso con claves SSH personales.
- [Cumplimentación asistida de cuestionarios de seguridad y privacidad y base documental de la empresa](https://alesop95.github.io/projects/es/company/security-questionnaire-compiler/) (08/2026 - en curso): Escribí yo solo esta pipeline que rellena los cuestionarios de seguridad de los clientes a partir de respuestas anteriores. Código y datos están separados, y un control automático impide que contenido de los clientes entre en los archivos versionados.
- [Verificación de calidad de traducciones con LLM locales y vía API](https://alesop95.github.io/projects/es/company/translation-qa-verifier/) (10/2026 - en curso): Me encargué de la protección de datos de esta aplicación, cuyo código original es de otro autor: los proyectos reservados nunca van al modelo por API, el acceso usa la cuenta de la empresa y los trabajos solo los ve quien los lanza.

### Proyectos personales

- [telegram-drive-secure](https://alesop95.github.io/projects/es/personal/telegram-drive-secure/) (07/2026, en pausa): Diseñé el módulo de cifrado de extremo a extremo del lado cliente (derivación de clave con Argon2id, AEAD por bloques) pero no escribí código: el proyecto está parado por falta de la cadena de herramientas Rust. Esta página demuestra solo diseño.
- [e-scooter-diagnosys](https://alesop95.github.io/projects/es/personal/e-scooter-diagnosys/) (07/2025 - en curso): Traté trece meses de observaciones como material de prueba: fotos y vídeos catalogados con hash e instante de captura, integridad comprobada por hash en cada traslado, y datos personales fuera de un repositorio público gracias a un control que bloquea los commits.
- [lettore-doc](https://alesop95.github.io/projects/es/personal/lettore-doc/) (05/2026 - en curso): Construí la compuerta de saneamiento que elimina los restos de datos sensibles antes de que algo llegue al sitio público, con el mapa de anonimización aplicado antes del único punto de escritura y revisión humana del diff. Los documentos de origen permanecen en la máquina.
- [template-claude-developing](https://alesop95.github.io/projects/es/personal/template-claude-developing/) (06/2026 - en curso): La plantilla que mantengo incluye una regla y una herramienta de control para la anonimización de los archivos publicables, y una regla que impide leer documentos personales sin petición expresa. La uso en unos treinta repositorios personales.
- [my-wedding-day](https://alesop95.github.io/projects/es/personal/my-wedding-day/) (04/2026 - en curso): En esta aplicación, con datos reales de invitados, escribí las reglas de seguridad de Firestore con pruebas en el emulador, el inicio de sesión del lado servidor con tokens de rol, limitación de frecuencia y App Check, y cerré los hallazgos de una auditoría.

### Experiencia anterior

*De documentos de trabajo anteriores a los repositorios de los proyectos; no hay una página pública que enlazar.*

- (2026) Estudié la directiva NIS2 y asigné sus dominios a los controles de ISO/IEC 27001: gobierno, gestión de activos, controles técnicos y seguridad de proveedores. Es un trabajo de lectura, no una auditoría.
- (2025-2026) Trabajé en el procedimiento para las violaciones de datos personales (registro, notificación a la autoridad en 72 horas) y en una evaluación de impacto sobre la protección de datos basada en la plantilla del EDPB para una plataforma de IA.
