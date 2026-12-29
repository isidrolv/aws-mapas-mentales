# Amazon MemoryDB

> Ancla mental: base de datos primaria, entera en RAM y durable

![Mapa mental de Amazon MemoryDB](../mapas/amazon-memorydb-for-redis.png)

[Abrir el mapa interactivo (HTML)](../mapas/amazon-memorydb-for-redis.html){ .md-button }

## Propiedades

### Núcleo

- Todos los datos viven en memoria
- Compatible con Valkey y Redis OSS
- Mismas estructuras de datos y comandos

### Rendimiento

- Lecturas en microsegundos
- Escrituras de un dígito en milisegundos
- Hasta 160 millones de TPS por clúster

### Durabilidad

- Log transaccional Multi-AZ en disco
- Failover automático y recuperación rápidas
- Vale como base de datos primaria

### Escala

- Escribe más añadiendo shards
- Lee más añadiendo réplicas
- Hasta 500 nodos y 100+ TB por clúster

### Seguridad

- TLS en tránsito y KMS en reposo
- Usuarios y permisos con ACLs
- Snapshots en S3 con 35 días de retención

## Ventajas

### Simplicidad

- Migra apps Redis casi sin cambios
- Sustituye el par caché + base de datos

### Consistencia

- Read-after-write en el nodo primario
- Réplicas con consistencia eventual

### Gestión

- Parcheo y upgrades gestionados por AWS
- Integra CloudWatch, VPC, CloudTrail y SNS
- Nodos Graviton2 disponibles

## Desventajas

### Elegir bien

- No es un caché: para eso está ElastiCache
- ElastiCache basta si aceleras otra BD
- Brilla como BD primaria de baja latencia

### Límites

- 100+ TB por clúster exigen réplica por shard
- 500 nodos como máximo por clúster

### Operación

- Dimensionar shards y réplicas es cosa tuya
- Integra CloudWatch para vigilar latencias

## Fuentes

Amazon MemoryDB Developer Guide (qué es, características y servicios relacionados), consultada el 28-dic-2026. En la guía del examen CLF-C02 aparece como Amazon MemoryDB for Redis.
