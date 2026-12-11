# Documentación técnica y arquitectura del conocimiento

Considero la documentación parte del sistema que describe. En la empresa mantengo la documentación de la red como un repositorio versionado con fichas estructuradas, una cronología de intervenciones y una topología en JSON de la que se genera el mapa de red, contrastada con instantáneas de la infraestructura real. En un equipo de producto introduje además registros de decisiones, fichas técnicas ligadas al código y una memoria de proyecto versionada, que el equipo adoptó.

En proyectos personales aplico el mismo método: registros de decisiones, diarios operativos paso a paso, registros de fuentes que dicen qué se leyó y qué solo se catalogó, y una plantilla reutilizable que mantiene recuperable el estado de un proyecto entre sesiones. También escribo textos técnicos largos en LaTeX, como un tratado matemático y la cadena de herramientas de un libro. Gran parte de esta escritura se hace con asistentes de IA, con control mío sobre commits y decisiones. No trabajo como redactor técnico profesional.

## Herramientas y tecnologías

Markdown, LaTeX (LuaLaTeX, memoir, biblatex), MkDocs, Git, Architecture Decision Records, Mermaid, SVG, JSON, Python, PowerShell, LilyPond, TinyTeX, Obsidian, Claude Code.

## Dónde se ve

### En la empresa

*Los proyectos de empresa se describen sin los nombres de la empresa, sus clientes ni sus proveedores.*

- [Cumplimentación asistida de cuestionarios de seguridad y privacidad y base documental de la empresa](https://alesop95.github.io/projects/es/company/security-questionnaire-compiler/) (08/2026 - en curso): Una parte del proyecto convierte los contenidos de la empresa en documentos con imagen corporativa: de Markdown a HTML, Word y PDF con un sistema de diseño, con cada afirmación trazable hasta su fuente. Reglas y controles de documentación en cada cierre. Único desarrollador.
- [Scenia®: portal SaaS multilingüe para un servicio de traducción](https://alesop95.github.io/projects/es/company/translation-service-portal/) (10/2024 - en curso): En un equipo de producto cuyo código es en gran parte de un compañero, introduje el sistema de documentación con registros de decisiones, fichas técnicas y memoria versionada, luego adoptado por el equipo, y una ficha de obligaciones normativas externas. Producto en producción.
- [Diseño y documentación de la red corporativa](https://alesop95.github.io/projects/es/company/network-infrastructure-documentation/) (10/2024 - en curso; repositorio de documentación desde 06/2026): Un repositorio de documentación con capas narrativa y técnica, una cronología de intervenciones y un mapa de red generado desde una fuente de verdad en JSON, más scripts que comparan la topología con instantáneas. Soy el responsable técnico; asistentes de IA ayudan a redactarlo.

### Proyectos personales

- [harmony-book](https://alesop95.github.io/projects/es/personal/harmony-book/) (06/2026 - en curso): Una cadena de publicación para un libro de armonía: LuaLaTeX con memoir, ejemplos musicales en LilyPond, bibliografía con biblatex, un entorno TeX reproducible y herramientas de Python para la teoría utilizada. El manuscrito queda fuera de git. Autor único.
- [template-claude-developing](https://alesop95.github.io/projects/es/personal/template-claude-developing/) (06/2026 - en curso): Un sistema portátil de memoria de proyecto, fichas técnicas ancladas a commits y registros de decisiones, con una skill que actualiza las fichas que se desvían del código. Usado en unos treinta de mis repositorios. Único mantenedor, construido con Claude Code y Codex.
- [diy-2way-monitors-home](https://alesop95.github.io/projects/es/personal/diy-2way-monitors-home/) (06/2026 - en curso): El entorno está documentado paso a paso en un diario operativo con el resultado de cada intervención, más un registro de decisiones y una tesis de 18 páginas con citas resueltas. La documentación va muy por delante del trabajo físico, que no ha empezado.
- [e-scooter-diagnosys](https://alesop95.github.io/projects/es/personal/e-scooter-diagnosys/) (07/2025 - en curso): Un método y un conjunto de datos documentados para que gráficos, tablas y documentos del caso de garantía se regeneren desde los datos con un comando y controles de coherencia. El repositorio publica método y código; fotos y datos personales quedan fuera. Caso abierto.
- [retrogame-mod-pok-dev](https://alesop95.github.io/projects/es/personal/retrogame-mod-pok-dev/) (08/2026 - en curso): Una referencia técnica byte a byte de los formatos de guardado, un registro de decisiones y un registro de fuentes que indica qué documenta cada fuente y con qué fiabilidad, distinguiendo las fuentes leídas de las solo catalogadas. Autor único.
- [lettore-doc](https://alesop95.github.io/projects/es/personal/lettore-doc/) (05/2026 - en curso): Una pipeline que convierte documentos técnicos locales en una bóveda de conocimiento privada y en bloques de evidencia anonimizados para las páginas públicas de competencias, sin publicar los documentos. La salida pasa por una puerta de saneamiento y una revisión humana. Único desarrollador.
- [my-wedding-day](https://alesop95.github.io/projects/es/personal/my-wedding-day/) (04/2026 - en curso): Una aplicación web con un registro de decisiones de diseño y documentación técnica, y un repositorio público solo de documentación previsto una vez retirados los datos personales. Aquí la documentación acompaña a un proyecto de software; no es su objetivo. Autor único.

### Experiencia anterior

*De documentos de trabajo anteriores a los repositorios de los proyectos; no hay una página pública que enlazar.*

- (2022-2026) Mantuve una colección de procedimientos operativos escritos para el servicio de TI: reinstalación de equipos, restauración de copias, exportación de memorias de traducción, cambio de año del ERP y problemas recurrentes de los usuarios, cada uno paso a paso.
