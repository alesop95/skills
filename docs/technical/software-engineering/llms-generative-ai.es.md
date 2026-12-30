# LLM e inteligencia artificial generativa

Uso los modelos de lenguaje como componentes de software en funcionamiento, en la empresa donde soy Head of IT y en proyectos personales. En la empresa he construido y medido instalaciones locales: un asistente interno que responde sobre la documentación corporativa sin enviarla a servicios externos, un verificador de calidad de traducciones que usa primero un modelo local y deja un modelo por API de reserva, y un benchmark en GPU con whitepaper.

En los proyectos personales uso los modelos con recuperación de documentos (RAG), con servidores de herramientas (MCP) y con pipelines de transcripción local, y desarrollo cada día con Claude Code. El nivel es ingeniería aplicada: diseño la pipeline, los límites de los datos y las mediciones. Parte de este trabajo sigue en prueba o parado, y lo digo en cada página. No entreno modelos.

## Herramientas y tecnologías

Ollama, Anthropic API, Claude Code, Qdrant, bge-m3, n8n, Model Context Protocol (MCP), WhisperX, SQLite FTS5, FastAPI, Python, spaCy, LaTeX, NVIDIA CUDA.

## Dónde se ve

### En la empresa

*Los proyectos de empresa se describen sin los nombres de la empresa, sus clientes ni sus proveedores.*

- [Benchmark de modelos de lenguaje locales en GPU, con whitepaper](https://alesop95.github.io/projects/es/company/local-llm-benchmark/) (10/2026 - en pausa desde principios de noviembre de 2026): Diseñé un benchmark reproducible de modelos abiertos en una GPU de consumo de 16 GB, con pruebas de carga y térmicas y un whitepaper en LaTeX. Cada prueba conserva configuración y huellas de archivos. El proyecto está parado tras esta fase.
- [Cumplimentación asistida de cuestionarios de seguridad y privacidad y base documental de la empresa](https://alesop95.github.io/projects/es/company/security-questionnaire-compiler/) (08/2026 - en curso): Una herramienta que rellena cuestionarios de seguridad de clientes desde una base de respuestas validadas. La correspondencia es determinista y los modelos locales solo sirven a la búsqueda semántica. Los datos de clientes quedan fuera del repositorio. La parte LLM es pequeña.
- [Plataforma interna de inteligencia artificial generativa](https://alesop95.github.io/projects/es/company/internal-generative-ai-platform/) (03/2025 - en curso): Construí un chat RAG sobre documentos de la empresa, con Ollama en una GPU compartida con otros servicios internos y Qdrant, de modo que los documentos no salen de la red interna. Un servidor MCP con herramientas por departamento existe solo en un entorno de prueba, no en producción.
- [Verificación de calidad de traducciones con LLM locales y vía API](https://alesop95.github.io/projects/es/company/translation-qa-verifier/) (10/2026 - en curso): Webapp compartida: los project managers suben una exportación de traducción y reciben un informe Excel con la evaluación de los segmentos por un modelo. El modelo local es el principal; el de API, de reserva, nunca en proyectos confidenciales. Parte del código es de otros.
- [Análisis de datos comerciales de dos sistemas de gestión y del correo, con leads para el CRM](https://alesop95.github.io/projects/es/company/commercial-data-analysis-leads/) (11/2026 - en curso): En una pipeline de datos uso un modelo de lenguaje local para la similitud entre clientes y para los sectores. El modelo es un paso entre muchos pasos ETL deterministas, y los datos no salen de un servidor dedicado. Lo desarrollo con el equipo.

### Proyectos personales

- [legal-consultant](https://alesop95.github.io/projects/es/personal/legal-consultant/) (06/2026 - en curso): Un servidor MCP local que permite a Claude Desktop buscar en el derecho italiano, con búsqueda BM25 en SQLite e instalador de un clic. Lo escribí solo, con Claude Code. La jurisprudencia se estudió pero no se integró, y la herramienta es informativa.
- [local-audio-transcriptor](https://alesop95.github.io/projects/es/personal/local-audio-transcriptor/) (06/2026 - 10/2026, en pausa): Una herramienta sin conexión que convierte audio y vídeo en texto buscable con WhisperX, añade preguntas y respuestas con citas y resúmenes mediante un modelo local en Ollama, y traduce subtítulos sin conexión. La recuperación semántica no está construida. El proyecto está parado.
- [lettore-doc](https://alesop95.github.io/projects/es/personal/lettore-doc/) (05/2026 - en curso): Una pipeline que convierte documentos locales en un grafo de conocimiento privado y evidencias anonimizadas para la taxonomía pública. Los scripts deterministas hacen casi todo; el paso con el modelo es la extracción del grafo con graphify en Claude Code, con revisión humana.
- [template-claude-developing](https://alesop95.github.io/projects/es/personal/template-claude-developing/) (06/2026 - en curso): Uso Claude Code y Codex cada día en unos cuarenta repositorios, míos y de trabajo, y esta plantilla es donde he registrado lo que funciona: presupuestos de instrucciones, enrutamiento de modelos por tarea, modelos locales en máquinas sin GPU. Trata del uso de los modelos, no de su construcción.

### Experiencia anterior

*De documentos de trabajo anteriores a los repositorios de los proyectos; no hay una página pública que enlazar.*

- (2025-2026) Diseñé un benchmark reproducible para un asistente conversacional RAG, con métricas cuantitativas y cualitativas, tres configuraciones de modelo y hardware e inferencia local con Ollama para que los datos se queden en nuestros servidores.
- (2025) Escribí un procedimiento para alojar por cuenta propia modelos de lenguaje de código abierto en hardware nuestro: instalación, modelos cuantizados, soporte de GPU y motivos de privacidad y coste frente a los servicios en la nube de pago por uso.
