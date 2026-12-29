# Desarrollo full-stack

Construyo aplicaciones web de principio a fin: modelo de datos, backend, interfaz, autenticación y despliegue. Mi stack principal es TypeScript con Next.js y React, Prisma sobre PostgreSQL, Node.js con Fastify y Python con FastAPI; para los productos personales pequeños uso también Firebase y sitios estáticos.

En la empresa diseño y escribo herramientas full-stack: un portal de gestión de activos de TI y conformidad ISO/IEC 27001, un verificador de calidad de traducciones y un asistente interno de inteligencia artificial generativa. En Scenia, el portal de clientes de la empresa, la estructura de la aplicación es obra del equipo; mi parte es la seguridad, el middleware del backend en Python, el despliegue y las decisiones de dominio sobre la integración con el ERP.

Fuera del trabajo mantengo varios productos personales, desde una aplicación web para una boda hasta una plataforma de participación cívica. Algunos están parados o aún no están en producción, y cada página lo indica.

## Herramientas y tecnologías

TypeScript, Next.js, React, Node.js, Prisma, PostgreSQL, Python, FastAPI, Fastify, Firebase, Tailwind CSS, Zod, Auth.js, Keycloak, Vite, Playwright, Vitest, MariaDB.

## Dónde se ve

### En la empresa

*Los proyectos de empresa se describen sin los nombres de la empresa, sus clientes ni sus proveedores.*

- [Portal de gestión de activos de TI y cumplimiento ISO/IEC 27001](https://alesop95.github.io/projects/es/company/it-asset-management-portal/) (06/2026 - en curso): Lo diseñé y desarrollé como product owner y único desarrollador full-stack: backend Fastify con validación en tiempo de ejecución, frontend React, esquema PostgreSQL tipado, acceso con Keycloak y registro de auditoría de solo añadir. Es un piloto interno, no expuesto al exterior.
- [Scenia®: portal SaaS multilingüe para un servicio de traducción](https://alesop95.github.io/projects/es/company/translation-service-portal/) (10/2024 - en curso): Scenia es un producto de equipo y la estructura de la aplicación es del equipo. Mi trabajo full-stack es el middleware global de acceso en el backend Python, con tokens separados para llamadas, callbacks y progreso, el trabajo de seguridad en producción y las decisiones de dominio de la integración con el ERP, hoy suspendida.
- [Plataforma interna de inteligencia artificial generativa](https://alesop95.github.io/projects/es/company/internal-generative-ai-platform/) (03/2025 - en curso): En 2026 reescribí el asistente interno con backend Node.js, frontend React y Qdrant, en contenedores detrás de un proxy inverso y con acceso mediante la identidad corporativa. Es un chat RAG sobre documentos internos, en producción.

### Proyectos personales

- [blog](https://alesop95.github.io/projects/es/personal/blog/) (05/2026 - en curso): Mi blog bilingüe en Next.js 16 y MDX, exportado como sitio estático con búsqueda e imágenes sociales generadas en la compilación, publicado en GitHub Pages. Soy su único autor y desarrollador.
- [civitanext](https://alesop95.github.io/projects/es/personal/civitanext/) (07/2026 - en curso): Una plataforma de participación cívica que construí en solitario sobre Next.js 16, Prisma y Auth.js, con roles, moderación y eliminación de cuenta. Las funciones están implementadas y probadas; aún no está en producción porque el primer despliegue, en la plataforma elegida (Cloudflare Workers con Neon), aún no se ha hecho.
- [crosswords](https://alesop95.github.io/projects/es/personal/crosswords/) (07/2026, finalizado): Un constructor de crucigramas que funciona por completo en el navegador, en TypeScript y Vite, con un solucionador de restricciones en un Web Worker y un diccionario italiano de unas 350.000 entradas. Escrito en solitario, versión 1 publicada y cerrada.
- [frontend-evolution-drum-machine](https://alesop95.github.io/projects/es/personal/frontend-evolution-drum-machine/) (12/2026, finalizado): Un curso que construí en torno a una caja de ritmos escrita dieciséis veces, del script simple a React 19 con TypeScript, una API en Node.js y SQLite, pasando por jQuery, Backbone, Redux, Next.js y Svelte 5. La primera nace de un curso del Politecnico di Milano de 2018/19, antes de los asistentes de IA para programar. Se ejecuta en local y no está en línea.
- [holiday-template](https://alesop95.github.io/projects/es/personal/holiday-template/) (06/2026 - en curso): Una plantilla para planificar viajes: una shell estática en módulos ES, un archivo de configuración por viaje, un backend Firebase compartido con sincronización en tiempo real y cuatro servicios FastAPI locales. Escrito en solitario; los servicios aún no están publicados.
- [my-wedding-day](https://alesop95.github.io/projects/es/personal/my-wedding-day/) (04/2026 - en curso): Una aplicación de una sola página en React y TypeScript sobre backend Firebase, escrita en solitario: acceso por rol con Cloud Functions, reglas de seguridad de Firestore, panel de administración y vistas dedicadas al personal. Sirve a una boda real y sigue en curso.
- [pok--competitive-teambuilder](https://alesop95.github.io/projects/es/personal/pok-competitive-teambuilder/) (06/2026, en pausa): Un generador de equipos en TypeScript con servidor Fastify, línea de comandos y una versión estática en Vite que funciona en el navegador. Escrito en solitario; parado, con el cálculo de daño refinado y el modo manual aún por hacer.

### Experiencia anterior

*De documentos de trabajo anteriores a los repositorios de los proyectos; no hay una página pública que enlazar.*

- (2025-2026) Analicé y documenté la arquitectura de una plataforma web: por qué adoptar Next.js con renderizado en servidor frente a un backend separado, modelado de entidades con Prisma, patrón repositorio y autenticación en el servidor.
