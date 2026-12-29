# Amazon SQS (Simple Queue Service)

> Ancla mental: cola de mensajes que desacopla y amortigua picos

![Mapa mental de Amazon SQS (Simple Queue Service)](../mapas/amazon-sqs.png)

[Abrir el mapa interactivo (HTML)](../mapas/amazon-sqs.html){ .md-button }

## Propiedades

### Tipos de cola

- Standard: entrega at-least-once y orden aproximado
- FIFO: orden exacto y procesamiento exactamente una vez

### Mensajes

- Hasta 1 MiB de texto por mensaje
- Retención de 1 minuto a 14 días; por defecto 4 días
- Hasta 10 atributos de metadatos por mensaje

### Consumo

- Long polling hasta 20 s: menos receives vacíos
- Timeout de visibilidad oculta el mensaje en curso
- Cola de letras muertas (DLQ) para fallos de consumo
- Retardo de mensajes de hasta 15 minutos por cola

### Precio y cifrado

- Pago por request; 1 millón de peticiones gratis al mes
- Cifrado SSE con claves de KMS, sin coste extra de SQS

## Ventajas

### Escalado

- Procesa miles de millones de mensajes al día
- Absorbe picos de carga sin tocar la infraestructura

### Desacople

- Desacopla productor y consumidor, que no van a la vez
- Ideal para colas de trabajo y jobs en segundo plano

### Gestión

- Sin servidores: AWS gestiona toda la infraestructura
- Se integra con EC2, ECS, Lambda, S3 y DynamoDB

### Coste

- Sin tarifa mínima: pagas solo lo que usas
- Gratis al enviar a EC2 o Lambda de la misma región

## Desventajas

### Orden y copias

- Standard no garantiza el orden de envío
- Standard puede entregar un mismo mensaje dos veces
- En FIFO, el orden exacto es solo dentro del grupo

### Throughput FIFO

- FIFO: 300 TPS por defecto; 3.000 con batch
- Con high throughput: 70.000 msg/s sin batch en grandes regiones
- FIFO no es compatible con el cliente asincrónico buffered

### Modelo de acceso

- No hay push: el consumidor debe hacer polling
- Mensajes de más de 1 MiB: hay que pasarlos por S3

### Alcance

- Cada cola vive en una región; no hay réplica automática
- Timeout de visibilidad mal ajustado repite mensajes

## Fuentes

Amazon SQS Developer Guide (tipos de cola, cuotas de mensajes, high throughput FIFO) y FAQ de Amazon SQS, consultadas el 28-dic-2026.
