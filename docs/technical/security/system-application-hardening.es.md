# Bastionado de sistemas y aplicaciones

Hago bastionado de sistemas y aplicaciones sobre todo como la persona que lleva un servicio a producción y lo mantiene. En la empresa eso significa segmentación de la red y una campaña de bastionado del perímetro de seguridad, intervenciones numeradas de refuerzo en las máquinas virtuales que gestiono, control de acceso y autenticación de las peticiones en un portal de clientes y en su backend Python, y límites de frecuencia en el servidor web.

En mis proyectos personales escribo yo las reglas de seguridad: reglas de Firestore probadas en emulador, limitación de frecuencia, validación de subidas sobre los bytes reales, infraestructura descrita como código y un gestor de contraseñas autoalojado con copias cifradas y recuperación comprobada. Gran parte del código de aplicación en la empresa es del equipo; lo mío es revisión, control de acceso y el lado de producción. El diseño de la red doméstica sigue sobre el papel.

## Herramientas y tecnologías

Nginx, Proxmox VE, Ubuntu, SSH, Next.js, FastAPI, Firestore, App Check, Terraform, Caddy, Vaultwarden, Docker Compose, age, VLAN 802.1Q, OPNsense, Auth.js, Zod.

## Dónde se ve

### En la empresa

*Los proyectos de empresa se describen sin los nombres de la empresa, sus clientes ni sus proveedores.*

- [Backend de integración para un servicio de traducción](https://alesop95.github.io/projects/es/company/translation-integration-backend/) (11/2025 - en curso): Creé el repositorio, hice su revisión de seguridad y limpieza, y después añadí la autenticación de los endpoints y la verificación de la firma de los webhooks. La mayor parte del código de aplicación es del equipo.
- [Scenia®: portal SaaS multilingüe para un servicio de traducción](https://alesop95.github.io/projects/es/company/translation-service-portal/) (10/2024 - en curso): En el portal de clientes, en gran parte obra del equipo, me ocupo de la seguridad en producción: controles de acceso, límites de frecuencia, actualización de dependencias. En el backend Python elegí un middleware global de acceso con tokens separados.
- [Aplicación de integración con el ERP y parsing de datos de facturación](https://alesop95.github.io/projects/es/company/invoicing-data-integration-app/) (11/2024 - en curso): Asumí una aplicación que ya existía y la llevé a una máquina virtual interna, que reforcé con intervenciones documentadas y reversibles.
- [Análisis de datos comerciales de dos sistemas de gestión y del correo, con leads para el CRM](https://alesop95.github.io/projects/es/company/commercial-data-analysis-leads/) (11/2026 - en curso): Reforcé la máquina virtual Ubuntu en la que corre la pipeline: acceso con clave SSH personal, despliegues desde la rama principal que llevan las huellas de los archivos y el commit. Trabajo en ella con el equipo.
- [Diseño y documentación de la red corporativa](https://alesop95.github.io/projects/es/company/network-infrastructure-documentation/) (10/2024 - en curso; repositorio de documentación desde 06/2026): Dirigí una campaña de bastionado del perímetro de seguridad y la segmentación en VLAN por clase de dispositivo, aplicando yo los cambios de configuración en los equipos con una confirmación antes de cada guardado.

### Proyectos personales

- [my-wedding-day](https://alesop95.github.io/projects/es/personal/my-wedding-day/) (04/2026 - en curso): Aseguré esta aplicación serverless tras una auditoría hecha en julio: cerré un relé de correo abierto, añadí limitación de frecuencia en el inicio de sesión y App Check, guardé las contraseñas del personal con scrypt y describí ambos entornos como código Terraform.
- [pw-manager](https://alesop95.github.io/projects/es/personal/pw-manager/) (06/2026 - en curso): Gestiono un Vaultwarden autoalojado detrás de Caddy con TLS automático, copias de la base de datos cifradas con age, secretos repartidos entre tres custodios y una recuperación desde el paquete cifrado que probé tras un reinicio.
- [windows-status](https://alesop95.github.io/projects/es/personal/windows-status/) (06/2026 - en curso): Una línea base de 15 controles de seguridad en Windows (RDP, SMB, registro de PowerShell, LSA, ASR, Secure Boot, BitLocker y otros) con informe de solo lectura, aplicación de una categoría cada vez y vuelta atrás; las herramientas de terceros están fijadas a un commit y verificadas con SHA-256 antes de ejecutarlas.
- [civitanext](https://alesop95.github.io/projects/es/personal/civitanext/) (07/2026 - en curso): Como único desarrollador añadí limitación de frecuencia por IP, validación de las subidas sobre sus bytes reales, guardas de autorización, moderación y borrado de cuenta según el RGPD. La plataforma aún no está en producción.
- [home-lab-cybersec-networking](https://alesop95.github.io/projects/es/personal/home-lab-cybersec-networking/) (01/2026 - en curso): Diseñé la segmentación y la disposición del cortafuegos de una red doméstica sobre OPNsense. El cortafuegos tiene el sistema operativo instalado pero la red no está configurada: la página demuestra diseño, no bastionado aplicado.
