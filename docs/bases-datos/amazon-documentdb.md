# Amazon DocumentDB (with MongoDB compatibility)

> Ancla mental: drivers de MongoDB, infraestructura de AWS

![Mapa mental de Amazon DocumentDB (with MongoDB compatibility)](../mapas/amazon-documentdb.png)

[Abrir el mapa interactivo (HTML)](../mapas/amazon-documentdb.html){ .md-button }

## Propiedades

### Compatibilidad

- APIs de MongoDB 3.6, 4.0, 5.0, 6.0, 7.0 y 8.0
- Drivers y herramientas de MongoDB casi intactos
- Usa las APIs Apache 2.0, no código SSPL
- Transacciones ACID desde la versión 4.0

### Multi-AZ

- El almacenamiento vive en 3 AZs
- Aguanta la pérdida de 2 copias sin cortar writes
- Failover por CNAME a la réplica sana
- El failover suele cerrar en ~30 segundos

### Réplicas

- Hasta 15 réplicas de lectura sobre el mismo storage
- Retraso típico: decenas de milisegundos
- Global Clusters: hasta 5 regiones

### Almacenamiento

- Crece solo de 10 GiB a 128 TiB sin parar
- Elastic Clusters: hasta 4 PiB con sharding hash
- Punto en el tiempo: hasta 35 días

### Modelos

- Provisioned, Serverless (DCUs) o I/O-Optimized
- Serverless escala por segundo dentro de un rango

## Ventajas

### Migración

- Apps de MongoDB: poco o nada de reescritura
- DMS migra de MongoDB propio con paradas mínimas
- También mongodump/mongoexport y CDC por oplog

### Rendimiento

- SLA del 99,99 % de disponibilidad
- Réplicas sin sobrecarga de escritura al primario
- Reinicio tras un crash en menos de 60 s

### Elasticidad

- Serverless: hasta 90 % de ahorro frente al pico
- Elastic Clusters: escalar out casi sin downtime
- El storage crece sin tocar el rendimiento

### Ecosistema

- Vector search nativo en versiones 5.0 y 8.0
- Zero-ETL hacia OpenSearch Service sin pipelines

## Desventajas

### Compatibilidad

- No soporta todas las APIs de MongoDB
- No sigue el calendario de soporte de MongoDB

### Límites

- Restaurar un snapshot crea un clúster nuevo
- No se puede cifrar un clúster ya existente

### Restricciones

- Serverless no disponible en la versión 8.0
- El IO de replicación Global también se cobra
- Los snapshots solo valen dentro del servicio

## Fuentes

FAQs de Amazon DocumentDB (compatibilidad MongoDB, réplicas, resiliencia, Multi-AZ, Serverless, Elastic Clusters, backup) y Amazon DocumentDB Developer Guide (consultadas el 28-dic-2026).
