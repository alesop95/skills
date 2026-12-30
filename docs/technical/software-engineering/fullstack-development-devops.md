# Full-Stack Development

I build web applications end to end: data model, backend, interface, authentication and deployment. My main stack is TypeScript with Next.js and React, Prisma on PostgreSQL, Node.js with Fastify, and Python with FastAPI; for small personal products I also use Firebase and static sites.

At work I design and write full-stack tools for the company: an IT asset and ISO/IEC 27001 compliance portal, a translation quality checker and an internal generative AI assistant. On Scenia, the company's customer portal, the application structure is the team's work; my part is security, the Python backend middleware, release and domain decisions on the ERP integration.

Outside work I maintain several personal products, from a wedding web app to a civic participation platform. Some are stopped or not yet in production, and I say so in each page.

## Tools and technologies

TypeScript, Next.js, React, Node.js, Prisma, PostgreSQL, Python, FastAPI, Fastify, Firebase, Tailwind CSS, Zod, Auth.js, Keycloak, Vite, Playwright, Vitest, MariaDB.

## Where it shows

### At work

*Company projects are described without names of the company, its customers or suppliers.*

- [IT asset management portal and ISO/IEC 27001 compliance](https://alesop95.github.io/projects/en/company/it-asset-management-portal/) (06/2026 - ongoing): I designed and built it as product owner and full-stack developer: Fastify backend with runtime validation, React frontend, typed PostgreSQL schema, Keycloak sign-in and an append-only audit log. It is an internal pilot, not exposed outside.
- [Scenia®: multilingual SaaS portal for a translation service](https://alesop95.github.io/projects/en/company/translation-service-portal/) (10/2024 - ongoing): Scenia is a team product and the application framework is the team's. My full-stack work is the global access middleware on the Python backend, with separate tokens for calls, callbacks and progress, the security work in production and the domain decisions of the ERP integration, now suspended.
- [Internal generative artificial intelligence platform](https://alesop95.github.io/projects/en/company/internal-generative-ai-platform/) (03/2025 - ongoing): Rewrote the internal assistant in 2026 with a Node.js backend, a React frontend and Qdrant, in containers behind a reverse proxy, with sign-in through the company identity. It is a RAG chat over internal documents, in production.

### Personal projects

- [blog](https://alesop95.github.io/projects/en/personal/blog/) (05/2026 - ongoing): My bilingual blog on Next.js 16 and MDX, exported as a static site with build-time search and social images, and published on GitHub Pages. I am the only author and developer.
- [civitanext](https://alesop95.github.io/projects/en/personal/civitanext/) (07/2026 - ongoing): A civic participation platform I built alone on Next.js 16, Prisma and Auth.js, with roles, moderation and account deletion. The features are implemented and tested; it is not in production yet because the first deployment, on the chosen platform (Cloudflare Workers with Neon), has not been done yet.
- [crosswords](https://alesop95.github.io/projects/en/personal/crosswords/) (07/2026, completed): A crossword builder that runs entirely in the browser, in TypeScript and Vite, with a constraint solver in a Web Worker and a 350,000-entry Italian dictionary. Written alone, version 1 published and closed.
- [frontend-evolution-drum-machine](https://alesop95.github.io/projects/en/personal/frontend-evolution-drum-machine/) (12/2026, completed): A course I built around one drum machine written sixteen times, from a plain script to React 19 with TypeScript, a Node.js API and SQLite, through jQuery, Backbone, Redux, Next.js and Svelte 5. The first one comes from a 2018/19 course at Politecnico di Milano, before AI coding assistants. It runs locally and is not online.
- [holiday-template](https://alesop95.github.io/projects/en/personal/holiday-template/) (06/2026 - ongoing): A trip-planning template: one static shell in ES modules, one config file per trip, shared Firebase backend with real-time sync, plus four local FastAPI services. Sole author; the services have been on Render since July 2026.
- [my-wedding-day](https://alesop95.github.io/projects/en/personal/my-wedding-day/) (04/2026 - ongoing): A React and TypeScript single-page app on a Firebase backend, written alone: role-based login through Cloud Functions, Firestore security rules, admin panel and dedicated views for staff. It supports a real wedding and is still in progress.
- [pok--competitive-teambuilder](https://alesop95.github.io/projects/en/personal/pok-competitive-teambuilder/) (06/2026, paused): A TypeScript team generator with a Fastify server, a command line and a static Vite version that runs in the browser. Written alone; stopped, with the refined damage scoring and the manual mode still to do.

### Earlier work

*From work documents that predate the project repositories; no public page to link.*

- (2025-2026) I analysed and documented the architecture of a web platform: why to adopt Next.js with server-side rendering over a separate backend, entity modelling with Prisma, a repository pattern, and server-side authentication.
