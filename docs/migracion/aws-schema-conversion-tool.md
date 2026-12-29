# AWS Schema Conversion Tool (SCT)

> Ancla mental: traduce tu esquema a otro motor antes de mover los datos

![Mapa mental de AWS Schema Conversion Tool (SCT)](../mapas/aws-schema-conversion-tool.png)

[Abrir el mapa interactivo (HTML)](../mapas/aws-schema-conversion-tool.html){ .md-button }

## Propiedades

### Qué convierte

- Esquemas de un motor de base de datos a otro
- OLTP, data warehouse, NoSQL y procesos ETL
- También convierte el SQL incrustado en tu código

### Orígenes y destinos

- Oracle, SQL Server, Db2, MySQL, PostgreSQL y SAP ASE
- Destino: RDS, Aurora, Redshift, EC2 o S3
- Cassandra a DynamoDB; Hive y Oozie a EMR y Step Functions

### Homogéneo y heterogéneo

- Homogénea: copia el esquema del mismo motor
- Heterogénea: lo convierte a otro motor

### Informe de evaluación

- Resume la complejidad y el esfuerzo de la conversión
- Puedes exportarlo a CSV o a PDF

### Extensión

- Extension pack: Lambda y Python para lo no convertible
- Reglas de migración: tipos, esquemas y nombres

## Ventajas

### Gratis

- No tiene coste: se ofrece como parte de AWS DMS
- Solo pagas los recursos que crees en AWS

### Menos trabajo manual

- Automatiza la mayor parte de la conversión
- El informe marca lo que exige intervención manual

### Todo en una herramienta

- Crea y supervisa tareas de AWS DMS desde SCT
- Recomienda claves de orden y distribución en Redshift

## Desventajas

### No migra datos

- Convierte el esquema; los datos van con DMS
- No hace replicación continua del origen

### Conversión incompleta

- Algunas funciones no tienen equivalente en el destino
- Lo no convertible queda como acción manual

### Entorno

- Aplicación de escritorio, solo en 64 bits
- Windows, Fedora Linux y Ubuntu Linux
- Hay que instalar drivers JDBC y agentes aparte

## Fuentes

AWS Schema Conversion Tool User Guide (bienvenida, conversión, informe de evaluación, instalación y extension packs), AWS DMS FAQs y Database Migration Guide (consultadas el 29-dic-2026).
