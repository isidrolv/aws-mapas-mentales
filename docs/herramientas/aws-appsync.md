# AWS AppSync

> Ancla mental: una sola API GraphQL para todos tus datos

![Mapa mental de AWS AppSync](../mapas/aws-appsync.png)

[Abrir el mapa interactivo (HTML)](../mapas/aws-appsync.html){ .md-button }

## Propiedades

### Qué es

- APIs GraphQL y Pub/Sub gestionadas
- Serverless: sin servidores que administrar
- Un endpoint para varias fuentes de datos

### Tiempo real

- Suscripciones en vivo sobre WebSockets
- AppSync Events: canales Pub/Sub nombrados
- Handlers transforman y filtran eventos

### Datos

- Varias APIs se funden en una sola
- Caché en memoria gestionada y de baja latencia
- Resolvers en JavaScript o TypeScript

### Offline

- Versiona tablas DynamoDB con tabla Delta
- Conflictos: Automerge, Optimistic o Lambda
- Sincroniza: descarga total y luego solo cambios

### Seguridad

- API keys, IAM, Cognito, OIDC o Lambda
- APIs privadas que no salen de tu VPC
- Protección contra exploits web con AWS WAF

## Ventajas

### Cliente

- Pide solo los datos que necesita
- Introspección: descubre el esquema por sí mismo

### Coste

- Pagas por peticiones y mensajes entregados
- Las peticiones con fallo de auth no se cobran

### Operación

- Logs y trazas con CloudWatch y X-Ray
- Dominio propio con certificado ACM
- Sin gestionar WebSockets tú mismo

### Apps ricas

- Datos en vivo: chat, marcadores y precios
- Combina con AWS Amplify para apps web y móvil

## Desventajas

### Límites

- La sincronización offline solo con DynamoDB
- La caché del servidor cuesta un extra

### Complejidad

- GraphQL: esquemas y resolvers que aprender
- Cada campo de la API necesita su resolver

### Cliente

- Tu app debe hablar GraphQL, no REST
- Offline exige modelar versiones y Delta

## Fuentes

AWS AppSync Developer Guide (What is AWS AppSync?, versioning, conflict detection and sync) y página de producto AWS AppSync (features) (consultadas el 29-dic-2026).
