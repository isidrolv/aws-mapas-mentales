# Amazon Kinesis Data Streams

> Ancla mental: un canal que ingiere una vez y lo reparte a muchos

![Mapa mental de Amazon Kinesis Data Streams](../mapas/amazon-kinesis-data-streams.png)

[Abrir el mapa interactivo (HTML)](../mapas/amazon-kinesis-data-streams.html){ .md-button }

## Propiedades

### Shards

- Shard: 1 MB/s de escritura y 2 MB/s de lectura
- 1.000 registros por segundo de escritura por shard
- La clave de partición enruta el registro a un shard

### Registros

- Registro: secuencia, clave de partición y blob de datos
- El blob de datos mide hasta 10 MiB por registro
- Los registros quedan disponibles en menos de 1 s

### Consumidores

- Stream consumer: lee shards en orden, ideal con estado
- Queue consumer: procesa cada registro de forma independiente
- Enhanced fan-out: 2 MB/s dedicados por shard y consumidor

### Retención y entrega

- Retención por defecto de 24 h, extendible a 365 días
- Entrega gestionada a S3 o tablas Iceberg sin consumidor
- Replicación síncrona entre 3 AZ de la misma región

## Ventajas

### Serverless

- Sin clúster ni brokers que aprovisionar ni mantener
- Escala solo: hasta el doble del pico de 30 días

### Multi-consumo

- Varios consumidores leen los mismos registros a la vez
- Un registro sirve a analítica, cola y lago de datos

### Latencia

- Latencia típica inferior al segundo, en milisegundos
- SubscribeToShard empuja por HTTP/2 en unos 70 ms

### Fiabilidad

- SLA de 99,9 % de disponibilidad mensual
- KCL reparte shards entre instancias con tolerancia a fallos

## Desventajas

### Throughput

- Provisioned: la capacidad está fija hasta que reshardes
- Superar el 2x del pico en 15 min devuelve errores de throttle

### Registros

- Registros de más de 10 MiB no entran en el stream
- Un shard lo procesa una sola instancia de consumo a la vez

### Coste

- Sin free tier: se paga desde el primer uso
- On-demand cobra por GB ingerido y por hora de stream
- La retención extendida y el fan-out son de pago extra

### Semántica

- Queue consumer: entrega at-least-once, exige idempotencia
- El orden solo se garantiza dentro del mismo shard

## Fuentes

Amazon Kinesis Data Streams Developer Guide (conceptos, consumidores, cuotas) y FAQ de Kinesis Data Streams, consultadas el 28-dic-2026.
