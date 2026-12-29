# Amazon Timestream

> Ancla mental: series de tiempo con retención de 200 años

![Mapa mental de Amazon Timestream](../mapas/amazon-timestream.png)

[Abrir el mapa interactivo (HTML)](../mapas/amazon-timestream.html){ .md-button }

## Propiedades

### Almacenes

- Memory store: datos recientes, en memoria
- Magnetic store: historia, en almacenamiento barato
- El pase entre almacenes lo decide la política

### Retención

- Memoria: de 1 hora a 8.766 h; defecto 6 h
- Magnetic: de 1 día a 73.000 días
- El defecto del magnetic store: 200 años

### Datos

- Cada registro: timestamp, dimensiones y medida
- 500 bases y 50.000 tablas por cuenta
- Timestamps con precisión de nanosegundo
- Tipos: bigint, double, string, boolean, MULTI

### Consultas

- SQL con funciones de suavizado e interpolación
- Une recientes e históricos sin decir su sitio
- Cada consulta dura como máximo 1 hora

### Plataforma

- Serverless: escala sola, sin servidores
- Replica en al menos 3 AZs; SLA del 99,99 %
- Cifrado siempre, en reposo y en tránsito

## Ventajas

### Coste

- Recientes en RAM, historia barata en S3
- Serverless: capacidad automática en TCUs

### Escala

- Trillones de puntos de datos por día
- Acepta datos hasta 15 min adelantados

### Análisis

- Motor pensado para series, no SQL genérico
- Scheduled queries para agregaciones programadas

### Integración

- IoT Core, Kinesis, MSK y Telegraf como fuentes
- Visualiza con QuickSight, Grafana o JDBC

## Desventajas

### Cerrado a nuevos

- LiveAnalytics: sin nuevos clientes desde 20-jun-2025
- Queda en modo mantenimiento para existentes
- Alternativa recomendada: Timestream for InfluxDB

### Migrar a InfluxDB

- El dialecto SQL no es 1:1: testear cada query
- Un clúster InfluxDB 3 no supera 1M de registros/s
- Hay que mapear esquema y tipos de datos

### Límites

- WriteRecords: máx. 100 registros por petición
- Registros de solo 2 KB; 256 medidas por multi

## Fuentes

Amazon Timestream Developer Guide (LiveAnalytics: introducción, conceptos, cuotas), aviso oficial de cierre a nuevos clientes (20-jun-2025), Amazon Timestream SLA y FAQs de Amazon Timestream (consultadas el 28-dic-2026).
