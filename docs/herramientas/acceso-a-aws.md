# Acceso a AWS: consola, CLI y SDK

> Ancla mental: ver en consola, repetir con CLI, programar con SDK

![Mapa mental de Acceso a AWS: consola, CLI y SDK](../mapas/acceso-a-aws.png)

[Abrir el mapa interactivo (HTML)](../mapas/acceso-a-aws.html){ .md-button }

## Propiedades

### Consola

- Interfaz web que agrupa más de 200 servicios
- App móvil para revisar recursos sobre la marcha
- Búsqueda unificada de servicios y favoritos

### CLI

- Herramienta unificada de código abierto
- Versión 2: instaladores para Windows, macOS y Linux
- Acceso directo a las API públicas de AWS

### SDKs

- API adaptada a tu lenguaje o plataforma
- Para Java, Python, JavaScript, Go y más
- Pensados para llamar a AWS desde tu app

### CloudShell

- Shell en el navegador, dentro de la consola
- Preautenticada: hereda tus credenciales web
- Bash, PowerShell o Z shell, a elegir

### Credenciales

- Claves de acceso para CLI y SDK: máx. 2 por usuario
- Cada clave trae ID de acceso y clave secreta
- MFA: hasta 8 dispositivos por identidad
- Para root, MFA obligatorio en todas las cuentas

## Ventajas

### Consola

- Visual e intuitiva: ideal para empezar
- Cero instalación: solo un navegador

### CLI y CloudShell

- Automatiza tareas repetidas con scripts
- CloudShell: sin instalar nada y gratis

### SDKs

- Integra cualquier servicio en tu aplicación
- Un mismo estilo para todos los servicios

### Infraestructura como código

- Infra reproducible en varias regiones
- Cambios versionados como el código fuente
- Provisiona todo sin crear recursos a mano

## Desventajas

### Consola

- Manual: lenta para repetir a gran escala
- No deja artefacto reutilizable del cambio

### CLI y SDK

- Exige instalar y configurar credenciales
- Curva de aprendizaje de comandos y APIs
- Las claves de acceso son credenciales de largo plazo

### CloudShell

- Solo disponible en regiones soportadas
- Atado al navegador y a la sesión de consola

### Seguridad

- Nunca uses claves del usuario root
- Guardar claves en texto plano es un riesgo

## Fuentes

AWS Overview (Accessing AWS services), AWS Management Console Getting Started, AWS CLI User Guide, AWS CloudShell User Guide, AWS SDKs and Tools Reference Guide, AWS CloudFormation User Guide, IAM User Guide (claves de acceso y MFA) y blog AWS DevOps (CloudShell) (consultadas el 29-dic-2026).
