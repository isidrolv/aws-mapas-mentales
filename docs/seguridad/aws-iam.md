# AWS IAM

> Ancla mental: quién puede hacer qué, y con qué credenciales

![Mapa mental de AWS IAM](../mapas/aws-iam.png)

[Abrir el mapa interactivo (HTML)](../mapas/aws-iam.html){ .md-button }

## Propiedades

### Identidades

- Usuario: persona o carga con credenciales propias
- Grupo: conjunto de usuarios; no se puede anidar
- Rol: asumible, sin credenciales de largo plazo

### Políticas

- Documentos JSON con Effect, Action y Resource
- Gestionada: se adjunta a varias identidades
- Inline: vive dentro de una identidad y muere con ella
- Diez tipos: identidad, recurso, límite, SCP y RCP

### Credenciales

- Consola con contraseña; CLI y API con claves de acceso
- Clave de acceso: ID y clave secreta, máximo 2 por usuario
- La clave secreta solo se muestra al crearla
- MFA: hasta 8 dispositivos; mejor passkeys o llaves FIDO

### Root

- Root tiene acceso total y no admite políticas propias
- Solo para tareas que lo exigen, como cerrar la cuenta
- Sus credenciales son el email y la contraseña de la cuenta

## Ventajas

### Mínimo privilegio

- Empiezas con permisos mínimos y amplías lo necesario
- Access Analyzer genera políticas según el uso real
- Datos de último acceso para quitar lo que sobra

### Roles temporales

- Credenciales que caducan: menos riesgo que una clave
- Sirven para acceso entre cuentas y para servicios
- Sesión de rol: de 15 minutos a 12 horas

### Validación y coste

- Access Analyzer valida con más de 100 comprobaciones
- Avisa de recursos compartidos fuera de tu zona de confianza
- IAM, IAM Identity Center y STS no tienen coste
- Un solo endpoint global, sin elegir Región

## Desventajas

### Credenciales largas

- Las claves de acceso no caducan por sí solas
- Un usuario con claves es un riesgo para la cuenta
- AWS recomienda federación en lugar de usuarios IAM

### Límites

- Cambios en IAM tardan en propagarse: consistencia eventual
- 5.000 usuarios por cuenta y 10 grupos por usuario
- 10 políticas gestionadas por usuario y 20 por rol

### Complejidad

- Sin un Allow aplicable, todo acceso se deniega
- Un Deny explícito anula cualquier Allow: fácil bloquearse

### Casos límite

- Si el único admin se quita permisos, hay que usar root
- Un límite de permisos no frena una política de recurso

## Fuentes

IAM User Guide (qué es IAM, usuarios, grupos, roles, políticas, claves de acceso, MFA, usuario root, IAM Access Analyzer, cuotas y buenas prácticas) y AWS General Reference (cuotas de IAM) (consultadas el 29-dic-2026).
