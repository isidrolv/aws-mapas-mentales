# Amazon Cognito

> Ancla mental: identidad de clientes para tus apps, con tokens o credenciales temporales

![Mapa mental de Amazon Cognito](../mapas/amazon-cognito.png)

[Abrir el mapa interactivo (HTML)](../mapas/amazon-cognito.html){ .md-button }

## Propiedades

### Dos componentes

- User pool: directorio y autenticación con tokens OIDC
- Identity pool: canjea tokens por credenciales AWS temporales

### User pools

- Registro e inicio de sesión con JWT y OAuth 2.0
- Federa con Google, Apple, Facebook, SAML y OIDC
- MFA con TOTP o SMS; por correo desde Essentials
- Managed login, grupos y disparadores Lambda

### Planes

- Lite, Essentials (por defecto) y Plus por user pool
- Plus añade protección de amenazas y riesgo adaptativo
- Passkeys y MFA por correo están desde Essentials

### Tokens

- Token de ID y de acceso: de 5 minutos a 1 día
- Token de refresco: de 1 hora a 3.650 días

### Cuotas

- Hasta 1.000.000.000 de usuarios por user pool
- 50 atributos personalizados como máximo por pool
- Hasta 300 proveedores de identidad por user pool

## Ventajas

### Integración

- Entrega JWTs que tu backend o API Gateway validan
- Identity pools dan credenciales STS para S3 o DynamoDB

### Seguridad gestionada

- MFA y políticas de contraseñas sin infraestructura propia
- El plan Plus detecta credenciales filtradas y riesgo
- Managed login listo para usar y personalizable

### Coste inicial

- 10.000 MAU gratis al mes en Lite y Essentials
- Federación SAML u OIDC: 50 MAU gratis al mes
- Los identity pools no cobran por autenticar usuarios
- Sin costes fijos ni compromisos por adelantado

## Desventajas

### Coste por MAU

- Plus cuesta $0,020 por MAU, sin nivel gratuito
- Essentials cuesta $0,015 por MAU sobre el nivel gratis
- La réplica multirregión es un add-on de pago

### Funciones limitadas

- Protección de amenazas y riesgo solo en el plan Plus
- MFA y flujos personalizados no aplican a federados

### Límites

- Solo 50 correos al día con el envío por defecto
- Máximo 5 identidades vinculadas por usuario
- Cada usuario puede estar en 100 grupos como máximo
- Las cuotas de API son por categoría y por Región

### Cambios

- Cambiar de plan puede exigir apagar funciones
- Casi cualquier operación de identidad cuenta como MAU

## Fuentes

Amazon Cognito Developer Guide (qué es, cuotas y planes de características) y página de precios de Amazon Cognito (consultadas el 28-dic-2026).
