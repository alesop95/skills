# Plataformas y servicios en la nube

Mi trabajo en la nube está en proyectos personales, a pequeña escala y sobre todo con planes gratuitos. Construí dos aplicaciones web sobre Firebase, con Firestore, Authentication, Cloud Functions y Hosting; en una de ellas describo los servicios de Google de desarrollo y producción como código Terraform, con un plan leído antes de cada aplicación.

Mantengo un gestor de contraseñas autoalojado en una VM Oracle Cloud Always Free, con TLS automático, DNS dinámico y copias cifradas en almacenamiento de objetos, autenticadas por la propia instancia. Preparé una aplicación para Cloudflare Workers y otra aplicación web en la misma plataforma, pero ninguna está aún en línea.

En el trabajo uso servicios en la nube como administrador (correo, telefonía, una consola de red gestionada desde la nube) y un servidor en la nube para el sitio web de la empresa, aún no publicado. No tengo certificaciones en la nube.

## Herramientas y tecnologías

Firebase (Firestore, Authentication, Cloud Functions, Hosting), Terraform, Google Cloud (Secret Manager, Cloud Scheduler), Oracle Cloud Always Free, Oracle Object Storage, Cloudflare Workers, Render, GitHub Actions, rclone, Caddy, Docker Compose, deSEC.

## Dónde se ve

### Proyectos personales

- [pw-manager](https://alesop95.github.io/projects/es/personal/pw-manager/) (06/2026, en pausa): Un Vaultwarden autoalojado en una VM Oracle Cloud Always Free: TLS automático con Caddy, DNS dinámico y copias cifradas en almacenamiento de objetos con rclone, autenticado por la instancia. La dimensioné tras pasar de ARM a x86 por falta de capacidad. En servicio desde junio de 2026.
- [civitanext](https://alesop95.github.io/projects/es/personal/civitanext/) (07/2026 - en curso): Una aplicación Next.js preparada para Cloudflare Workers, con la CI que también la arranca en ese entorno. No está en producción: la plataforma está elegida (Cloudflare Workers con Neon) pero el primer despliegue no se ha hecho y quedan secretos y cuentas de servicios externos. Muestra preparación, no operación.
- [holiday-template](https://alesop95.github.io/projects/es/personal/holiday-template/) (06/2026 - en curso): Un solo proyecto Firebase compartido, con Firestore y Hosting, para varios viajes separados por un identificador y un sitio de Hosting propio por viaje. Los servicios Python están publicados en Render, en el plan gratuito, desde julio de 2026.
- [real-estate](https://alesop95.github.io/projects/es/personal/real-estate/) (08/2026 - en curso): Una aplicación web para Cloudflare, con un Worker, una base de datos D1, tres roles y una interfaz React: las seis áreas previstas están escritas y probadas en local, pero aún no está en línea. Prueba menor: el proyecto es sobre todo un motor de cálculo local.
- [my-wedding-day](https://alesop95.github.io/projects/es/personal/my-wedding-day/) (04/2026 - en curso): Una aplicación web para una boda con backend solo Firebase (Firestore, Authentication, Cloud Functions, Hosting) y sin servidor propio. Los servicios de Google de los dos entornos son código Terraform, con plan leído antes de aplicar. La construí con un agente de código.
