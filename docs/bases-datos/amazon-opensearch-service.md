# Amazon OpenSearch Service

> Ancla mental: el antiguo Elasticsearch Service, hoy OpenSearch

![Mapa mental de Amazon OpenSearch Service](../mapas/amazon-opensearch-service.png)

[Abrir el mapa interactivo (HTML)](../mapas/amazon-opensearch-service.html){ .md-button }

## Propiedades

### Dominios

- Un dominio es un clúster con sus propios nodos
- Hasta 1002 nodos de datos por dominio
- Hasta 25 PB de almacenamiento adjunto

### Engines

- OpenSearch en versiones de 1.0 a 3.9
- Y Elasticsearch OSS hasta la versión 7.10
- Nació como Amazon Elasticsearch Service
- Renombrado el 8-sep-2021, con la llegada de 1.0

### Resiliencia

- Multi-AZ en 2 o 3 zonas del mismo Region
- Nodos maestros dedicados para el clúster
- Snapshots automáticos de backup

### Almacenamiento

- Tiers UltraWarm y frío, solo lectura, sobre S3
- Serverless por OCU, sin nodos que gestionar

### Seguridad

- Cifrado en reposo y entre nodos; IAM y VPC
- Seguridad por índice, documento y campo

## Ventajas

### Operación

- Reemplaza solo los nodos que fallan
- Escala el dominio con una llamada a la API
- CloudWatch y CloudTrail integrados

### Coste

- Sin cargo por tráfico entre AZs en Multi-AZ
- No se factura el tráfico tier-frío con S3

### Integración

- Zero-ETL desde DynamoDB, S3 y CloudWatch Logs
- SQL para conectar herramientas de BI
- OpenSearch Dashboards incluido para visualizar

### Carga

- Kinesis, Firehose y S3 para datos en streaming
- Lambda carga desde DynamoDB y S3 al dominio

## Desventajas

### Versiones

- Elasticsearch legacy: parches, sin novedades
- Soporte extendido: hasta duplicar el coste del nodo
- El recargo por soporte extendido se aplica solo

### Upgrade

- El salto a OpenSearch es irreversible
- Mientras dura, sin cambios de configuración

### Facturación

- Pago por hora de cada nodo más su EBS
- Muchas versiones ya no están en soporte estándar

## Fuentes

Amazon OpenSearch Service Developer Guide (qué es, versiones, soporte extendido, precios), anuncio oficial del renombrado desde Amazon Elasticsearch Service (8-sep-2021) (consultadas el 28-dic-2026).
