# Amazon API Gateway

> Ancla mental: la puerta única por la que tu API entra y sale

![Mapa mental de Amazon API Gateway](../mapas/amazon-api-gateway.png)

[Abrir el mapa interactivo (HTML)](../mapas/amazon-api-gateway.html){ .md-button }

## Propiedades

### Tipos de API

- HTTP API: proxy ligero a Lambda o HTTP, más rápida
- REST API: gestión completa: planes, claves y SDKs
- WebSocket API: conexiones persistentes en tiempo real

### Tráfico

- Escala a cientos de miles de llamadas concurrentes
- Throttling por método o ruta, con tasa y burst

### Seguridad

- Solo endpoints HTTPS; certificados propios opcionales
- Auth con IAM, Cognito o authorizers Lambda
- Protección automática contra DDoS de capa 3 y 7

### Backends

- Integra con Lambda, Step Functions, HTTP y VPC
- Integraciones privadas vía VPC Links

## Ventajas

### Gestión

- Sin servidores: AWS gestiona toda la capa de API
- Versiones y stages: despliegues sin cortar clientes

### Protección

- Cache por stage para no llamar al backend cada vez
- Throttling protege el backend ante picos de tráfico

### Coste

- Sin tarifa mínima: pagas por millón de llamadas
- WebSocket se factura por mensajes y minutos conectados

### Desarrollo

- SDKs de cliente para Android, iOS, JS, Ruby y Java
- Importa y exporta definiciones OpenAPI y Swagger

## Desventajas

### HTTP vs REST

- HTTP API no soporta planes de uso ni monetización
- HTTP API no genera SDKs de cliente

### Solo REST

- La cache solo existe en APIs REST
- Documentación y Swagger solo en REST API
- Resource policies solo disponibles en REST APIs

### Tráfico

- El throttle devuelve 429 si superas la tasa fijada
- Los mensajes WebSocket no superan 128 KB

## Fuentes

FAQ oficial de Amazon API Gateway (aws.amazon.com/api-gateway/faqs: tipos de API, throttling, caché, seguridad, facturación) y Developer Guide, consultadas el 28-dic-2026.
