# AWS IAM Identity Center

> Ancla mental: un solo inicio de sesión para tus cuentas y apps de trabajo

![Mapa mental de AWS IAM Identity Center](../mapas/aws-iam-identity-center.png)

[Abrir el mapa interactivo (HTML)](../mapas/aws-iam-identity-center.html){ .md-button }

## Propiedades

### Qué hace

- SSO para usuarios de trabajo en cuentas y apps
- Antes se llamaba AWS Single Sign-On
- Portal de acceso para elegir cuentas y roles

### Instancias

- Instancia de organización: en la cuenta de administración
- Instancia de cuenta: solo para apps en una cuenta
- Solo la de organización da acceso multicuenta

### Orígenes

- El directorio propio es el origen por defecto
- IdP externo como Okta o Entra ID usa SAML y SCIM
- Admite hasta 3 IdP externos por instancia

### Cuotas

- Hasta 1.000.000 de usuarios y 100.000 grupos
- Hasta 7.000 cuentas y 7.000 aplicaciones
- Hasta 6 Regiones por instancia replicada
- Una instancia de Identity Center por cuenta

## Ventajas

### Una federación

- Configuras la federación una vez para toda la organización
- Un único certificado SAML que mantener

### Acceso central

- Asignas permisos por grupo a muchas cuentas
- El usuario elige el rol menos privilegiado en el portal
- Acceso a cuentas por consola, CLI o portal web

### Coste

- IAM Identity Center no tiene coste adicional
- El portal muestra solo cuentas y apps asignadas

## Desventajas

### Alcance

- No es un directorio para consumidores de tus apps
- Las instancias de cuenta no dan acceso multicuenta
- No reemplaza a IAM: los permisos siguen en IAM

### Orígenes

- Solo un origen de identidad por organización
- Cambiar de origen tiene consideraciones y pasos
- Simple AD (SAMBA4) no vale como origen de identidad
- IdP externo: máximo 1 en Región opt-in replicada

### Operación

- Los permisos se entregan como roles IAM por cuenta
- Las APIs tienen límites de 20 TPS por instancia
- Solo 15 asignaciones asíncronas pendientes a la vez

### Dependencias

- Conectar AD on-premises exige AD Connector o Managed AD
- La clave KMS propia solo vale en instancia de organización

## Fuentes

AWS IAM Identity Center User Guide (qué es, instancias, orígenes de identidad, sesiones y cuotas) y AWS IAM Identity Center FAQs (consultadas el 28-dic-2026).
