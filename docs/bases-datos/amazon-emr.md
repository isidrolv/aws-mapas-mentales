# Amazon EMR

> Ancla mental: Hadoop y Spark gestionados por AWS

![Mapa mental de Amazon EMR](../mapas/amazon-emr.png)

[Abrir el mapa interactivo (HTML)](../mapas/amazon-emr.html){ .md-button }

## Propiedades

### Plataforma

- Plataforma gestionada de clústeres big data
- Antes llamado Amazon Elastic MapReduce
- Clúster = conjunto de instancias Amazon EC2

### Frameworks

- Ejecuta Apache Hadoop y Apache Spark
- También Hive, Trino, Flink y HBase
- Runtimes optimizados por AWS, más rápidos

### Nodos y datos

- Nodos primario, core y task con roles distintos
- HDFS local para datos temporales del clúster
- EMRFS usa Amazon S3 como capa de datos

### Despliegues

- Tres modos: clústeres EC2, Serverless y EKS
- EC2: control total del clúster y largo plazo
- Serverless: sin gestionar clústeres ni escala
- EKS: comparte clúster con otras apps Kubernetes

### Trabajo

- Steps: pasos ordenados que procesan los datos
- Bootstrap actions instalan software propio
- Clúster efímero o de larga duración

## Ventajas

### Ahorro

- Más barato que montar Hadoop on-premises
- Spot Instances: hasta la décima parte del precio
- Mezcla On-Demand y Spot en el mismo clúster

### Elasticidad

- Redimensiona el clúster según la carga
- Escala cómputo y almacenamiento por separado
- La misma app corre en EC2, EKS o Serverless

### Gestión

- AWS aprovisiona, configura y parchea el clúster
- Sustituye nodos con fallo automáticamente
- Integra VPC, IAM, CloudWatch y CloudTrail

## Desventajas

### Operación

- En EC2 tú eliges instancias y dimensionas
- Un clúster encendido cuesta aunque no procese
- Grupo vs flota de instancias: decisión permanente

### Complejidad

- Requiere saber de big data, no solo SQL
- Comparado con Athena, exige gestionar clústeres

### Depuración

- Depurar un paso fallido puede ser laborioso
- Por defecto, un paso fallido cancela los demás

## Fuentes

guía de administración de Amazon EMR (What is Amazon EMR, beneficios y clústeres), guía de usuario de Amazon EMR Serverless, guía de Amazon EMR on EKS y preguntas frecuentes de Amazon EMR (consultadas el 28-dic-2026).
