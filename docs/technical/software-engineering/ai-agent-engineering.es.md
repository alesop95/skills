# Ingeniería y gobierno de agentes de IA

Diseño el entorno de trabajo de los agentes de programación (Claude Code y Codex): cómo un proyecto guarda su memoria en disco y no en el chat, qué reglas sigue siempre un agente, qué puede y qué no puede hacer, y cómo se comporta el mismo sistema en los dos clientes. Lo hago como autor único, en unos treinta repositorios míos, desde hace más de seis meses.

La prueba principal es mi plantilla de proyecto: memoria versionada, reglas siempre activas con un presupuesto de tamaño medido, skills de sistema, controles mecánicos para las reglas que de otro modo se violarían en silencio, y commits que siguen siendo manuales. También construí un sistema de tutoría sobre subagentes de Claude Code, hoy parado. Es práctica personal, no agentes en producción para clientes.

## Herramientas y tecnologías

Claude Code, Codex, Model Context Protocol (MCP), Python, PowerShell, Markdown, Git, git-filter-repo, SSH, GitHub CLI, Anki.

## Dónde se ve

### Proyectos personales

- [spanish-learning](https://alesop95.github.io/projects/es/personal/spanish-learning/) (07/2026, en pausa): Un sistema de tutoría de español sobre Claude Code con tres subagentes (tutor, recuperador, examinador), comandos slash y una base de conocimiento local. Se impartió una lección; el enlace en vivo con Anki no está activo. El proyecto está parado.
- [template-claude-developing](https://alesop95.github.io/projects/es/personal/template-claude-developing/) (06/2026 - en curso): Un sistema portable escrito en solitario: memoria y decisiones versionadas en el repositorio, reglas siempre activas con presupuesto de tamaño medido, 21 skills, hooks, matriz de paridad entre Claude Code y Codex, commits manuales. Lo usan unos treinta repositorios. 365 commits desde junio de 2026.

### Experiencia anterior

*De documentos de trabajo anteriores a los repositorios de los proyectos; no hay una página pública que enlazar.*

- (2026) Estudié cómo convertir el asistente RAG de la empresa en cliente del Model Context Protocol, comparando modelos locales por la fiabilidad del tool calling. Es un documento de estudio, sin cambios aplicados al sistema.
