# Cloud Platforms & Services

My cloud work is on personal projects, at small scale and mostly on free tiers. I built two web applications on Firebase, with Firestore, Authentication, Cloud Functions and Hosting; for one of them I describe the Google services of development and production as Terraform code, with a plan read before every apply.

I run a self-hosted password manager on an Oracle Cloud Always Free VM, with automatic TLS, dynamic DNS and encrypted backups on object storage, authenticated by the instance itself. I prepared an application for Cloudflare Workers and another web app on the same platform, but neither is online yet.

At work I use cloud services as administrator (mail, telephony, a cloud-managed network console) and a cloud server for the company website, which is not published yet. I hold no cloud certifications.

## Tools and technologies

Firebase (Firestore, Authentication, Cloud Functions, Hosting), Terraform, Google Cloud (Secret Manager, Cloud Scheduler), Oracle Cloud Always Free, Oracle Object Storage, Cloudflare Workers, Render, GitHub Actions, rclone, Caddy, Docker Compose, deSEC.

## Where it shows

### Personal projects

- [pw-manager](https://alesop95.github.io/projects/en/personal/pw-manager/) (06/2026, paused): A self-hosted Vaultwarden on an Oracle Cloud Always Free VM: automatic TLS with Caddy, dynamic DNS and encrypted backups on object storage via rclone, authenticated by the instance. I sized it after falling back from ARM to x86 for lack of capacity. In service since June 2026.
- [civitanext](https://alesop95.github.io/projects/en/personal/civitanext/) (07/2026 - ongoing): A Next.js application prepared for Cloudflare Workers, with the CI also starting it on that runtime. It is not in production: the platform is chosen (Cloudflare Workers with Neon) but the first deployment has not been done and secrets and external service accounts remain. It shows preparation, not operation.
- [holiday-template](https://alesop95.github.io/projects/en/personal/holiday-template/) (06/2026 - ongoing): One shared Firebase project with Firestore and Hosting for several trips, separated by identifier, with a dedicated Hosting site per trip. The Python services are published on Render, on the free plan, since July 2026.
- [real-estate](https://alesop95.github.io/projects/en/personal/real-estate/) (08/2026 - ongoing): A web application for Cloudflare, with a Worker, a D1 database, three roles and a React interface: the six planned areas are written and tried locally, but it is not online yet. A minor proof: the project is mainly a local calculation engine.
- [my-wedding-day](https://alesop95.github.io/projects/en/personal/my-wedding-day/) (04/2026 - ongoing): A wedding web app with a Firebase-only backend (Firestore, Authentication, Cloud Functions, Hosting) and no server of my own. The Google services of the two environments are Terraform code, with a plan read before each apply. Built by me with a coding agent.
