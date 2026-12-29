# Amazon EventBridge

> Ancla mental: el conmutador de eventos que conecta AWS sin cables

![Mapa mental de Amazon EventBridge](../mapas/amazon-eventbridge.png)

[Abrir el mapa interactivo (HTML)](../mapas/amazon-eventbridge.html){ .md-button }

## Propiedades

### Buses

- Cada cuenta tiene un bus por defecto con eventos de AWS
- Bus clásico: el dueño del bus escribe reglas y objetivos
- Custom Event Bus: replay, orden y payloads no JSON

### Reglas

- Cada regla: un patrón de evento y hasta 5 objetivos
- 300 reglas por bus por defecto, ampliables por cuota
- Un evento puede coincidir con varias reglas a la vez

### Eventos

- Evento: source, detail-type y detail en JSON
- Hasta 1 MB de payload por evento (antes 256 KB)
- PutEvents admite 10 eventos por llamada en lote

### Pipes y Scheduler

- Pipes: una fuente a un objetivo, punto a punto
- Scheduler: tareas cron, rate o de una sola vez

## Ventajas

### Desacople

- Los servicios emiten sin conocer a sus consumidores
- Un evento puede ir a Lambda, SQS, SNS y Step Functions

### Elasticidad

- Serverless: sin infraestructura que dimensionar
- Hasta 10.000 eventos por segundo en regiones grandes

### Recuperación

- Reintenta la entrega hasta 24 h por defecto
- Replay de eventos archivados para reproducir el pasado

### Orquestación

- Scheduler lanza tareas con cron, rate o una sola vez
- Pipes enriquecen y transforman eventos punto a punto

## Desventajas

### Límites

- Máximo 5 objetivos por regla; no se puede aumentar
- Solo 30 reglas con comodines por bus

### Payload

- Eventos de más de 1 MB: guárdalos en S3 y referencia
- El replay solo existe si creaste un archivo del bus

### Complejidad

- Cada objetivo necesita permiso explícito de EventBridge
- Hay dos tipos de bus y pipes: hay que elegir modelo

### Semántica

- Si no coincide ninguna regla, el evento no se entrega
- At-least-once: el mismo evento puede llegar dos veces

## Fuentes

Amazon EventBridge User Guide (qué es, event buses, reglas, límites y cuotas, pipes, scheduler), consultadas el 28-dic-2026.
