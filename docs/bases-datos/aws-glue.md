# AWS Glue

> Ancla mental: ETL sin servidores con catálogo central

![Mapa mental de AWS Glue](../mapas/aws-glue.png)

[Abrir el mapa interactivo (HTML)](../mapas/aws-glue.html){ .md-button }

## Propiedades

### Integración de datos

- Servicio de integración de datos sin servidor
- Descubre, prepara, mueve e integra datos
- Soporta ETL, ELT y datos en streaming
- Conecta con más de 70 fuentes de datos

### Catálogo

- Catálogo de datos central para toda tu cuenta
- Guarda metadatos de bases y tablas
- Primer millón de objetos y accesos gratis

### Crawlers

- Crawlers: infieren esquemas automáticamente
- Actualizan el catálogo al encontrar datos nuevos

### Trabajo

- Jobs sobre un motor Apache Spark sin servidor
- Glue Studio: editor visual de pipelines
- Disparadores por calendario, demanda o evento
- FindMatches: deduplica con ML integrado

## Ventajas

### Menos operación

- Sin clústeres ni capacidad que dimensionar
- Escala según demanda para cualquier volumen
- Alta disponibilidad integrada

### Catálogo compartido

- Un catálogo común para Athena, EMR y Redshift
- Evita metastores de Hive separados por servicio

### Coste

- Pago por uso: DPU-hora facturado por segundo
- Sin coste fijo ni aprovisionamiento previo
- Schema Registry sin coste adicional

### Perfiles de usuario

- Interfaz visual para quien no programa
- Notebooks y sesiones interactivas para expertos
- Detección de datos sensibles en el pipeline

## Desventajas

### Glue for Ray

- Glue for Ray cerrado a nuevos clientes desde 30-abr-2026
- No recibirá funciones nuevas, solo parches
- AWS recomienda migrar Ray a Amazon EKS

### Facturación

- Un job mal dimensionado consume DPU de más
- Mínimo de un minuto por job en versiones 2.0+
- El Data Catalog y los crawlers se facturan aparte

### Complejidad

- Depende de Spark: hay que conocer su modelo
- Depurar jobs distribuidos cuesta más que en local

## Fuentes

guía para desarrolladores de AWS Glue (What is AWS Glue; AWS Glue for Ray end of support) y página de precios de AWS Glue (consultadas el 28-dic-2026).
