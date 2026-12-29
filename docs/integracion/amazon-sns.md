# Amazon SNS (Simple Notification Service)

> Ancla mental: un altavoz que empuja notificaciones a muchos

![Mapa mental de Amazon SNS (Simple Notification Service)](../mapas/amazon-sns.png)

[Abrir el mapa interactivo (HTML)](../mapas/amazon-sns.html){ .md-button }

## Propiedades

### Modelo

- Pub-sub con entrega push: sin polling
- Publicas a un topic y SNS lo reparte a los suscriptores
- El mensaje viaja en JSON con firma verificable

### Protocolos

- HTTP/HTTPS, email, email-JSON, SMS y SQS
- Lambda como suscriptor: una publicación la invoca
- Mobile push: APNS, FCM, ADM, WNS, MPNS y Baidu
- Misma publicación entregada a todos los protocolos

### Tamaños

- Mensajes de 256 KiB por defecto, hasta 1 MiB
- SMS: 140 bytes por parte, hasta 1.600 por publicación
- TTL configurable en push móvil (defecto 4 semanas)

### Suscripciones

- 10 millones de suscripciones por topic por defecto
- El suscriptor confirma la suscripción con un token
- Filtros de mensaje: 200 políticas por cuenta y región

## Ventajas

### Alcance

- Un solo publish notifica a muchos destinos a la vez
- SMS a más de 200 países con cuotas de gasto

### Inmediatez

- La entrega es inmediata al publicar
- Sin servidores: AWS gestiona el servicio completo

### Robustez

- Guarda copias del mensaje en varias AZ antes de confirmar
- Reintenta la entrega en 4 fases; DLQ opcional

### Coste

- 0,50 USD por millón de peticiones; free tier mensual
- Sin tarifa mínima: pagas por petición y por entrega

## Desventajas

### Orden y copias

- No garantiza el orden exacto de publicación
- El endpoint puede recibir el mensaje dos veces

### Entrega

- Endpoint inaccesible: tras agotar reintentos, se descarta
- Email y SMS sin TTL: caducidad solo en push móvil

### Límites

- No puedes suscribir funciones de otra cuenta a tus topics
- MMS no está soportado; solo SMS de texto

### SMS

- SMS: coste por mensaje y por país de destino
- Cuota de gasto por defecto: 1 USD al mes en SMS
- Para SMS, hay que reservar un identificador de origen

## Fuentes

Amazon SNS Developer Guide (protocolos, límites, entrega) y FAQ de Amazon SNS, consultadas el 28-dic-2026.
