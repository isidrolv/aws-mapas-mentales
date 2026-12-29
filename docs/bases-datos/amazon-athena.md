# Amazon Athena

> Ancla mental: SQL sobre S3, sin servidores

![Mapa mental de Amazon Athena](../mapas/amazon-athena.png)

[Abrir el mapa interactivo (HTML)](../mapas/amazon-athena.html){ .md-button }

## Propiedades

### Consulta

- Servicio de consultas SQL interactivo y sin servidor
- Analiza datos directamente donde viven en S3
- Schema-on-read: sin carga ni transformación previa

### Motores

- Motor SQL v3 basado en Trino
- La versión 2 usaba Presto
- Notebooks con Apache Spark en Python
- Nuevo motor SQL DuckDB en vista previa

### Precio

- Pagas por TB escaneado: 5 USD por TB
- Mínimo de 10 MB facturados por consulta
- Consultas fallidas gratis; canceladas sí se cobran
- Capacity Reservations: tarifa plana por DPU-hora

### Control y metadatos

- Metadatos en el AWS Glue Data Catalog
- Workgroups separan equipos y ponen límites de gasto
- Formatos: CSV, JSON, ORC, Avro y Parquet

## Ventajas

### Simplicidad

- Nada que instalar: se abre la consola y se consulta
- Resultados en segundos para análisis ad hoc
- Escalado automático, incluso con datos masivos

### Ahorro

- Comprimir, particionar y columnar ahorra 30-90 %
- Solo pagas las consultas que ejecutas
- DDL (CREATE, ALTER, DROP) sin cargo

### Integración

- Conectores a 30+ fuentes, incluso otros clouds
- Alimenta dashboards de QuickSight vía JDBC/ODBC
- Catálogo compartido con Glue, EMR y Redshift

## Desventajas

### Coste por escaneo

- Consultas sin optimizar escanean mucho y cuestan
- Cancelar una consulta no evita el cargo por lo leído
- Un CSV sin particionar se escanea entero

### Dependencia del formato

- El rendimiento depende de cómo prepares los datos
- Particionar y convertir formatos es tarea tuya

### Límites del motor

- DuckDB en preview: aún sin vistas ni consultas federadas
- Cada motor tiene su dialecto SQL: hay que revisar
- Metadatos con coste aparte del Data Catalog de Glue

## Fuentes

guía de usuario de Amazon Athena (What is Amazon Athena), página de precios de Amazon Athena y preguntas frecuentes de Amazon Athena (consultadas el 28-dic-2026).
