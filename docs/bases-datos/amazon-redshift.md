# Amazon Redshift

> Ancla mental: MPP con cómputo y almacenamiento por separado

![Mapa mental de Amazon Redshift](../mapas/amazon-redshift.png)

[Abrir el mapa interactivo (HTML)](../mapas/amazon-redshift.html){ .md-button }

## Propiedades

### Arquitectura

- El líder planifica y los nodos ejecutan en paralelo
- Multi-nodo: cada nodo espeja sus datos en otro
- Single-nodo: un solo nodo asume líder y cómputo

### Nodos RA3

- ra3.large: 2 vCPU y 16 GiB RAM por nodo
- ra3.16xlarge: 48 vCPU, 384 GiB RAM y 128 TB
- Multi-nodo: de 2 a 128 nodos según el tamaño

### Managed Storage

- SSD local para datos calientes y S3 para el resto
- El offload a S3 ocurre sin intervención manual
- Pagas el almacenamiento usado, sin provisionar

### Serverless

- 1 RPU equivale a 16 GB de memoria
- Base ajustable de 4 a 512 RPUs; defecto 128
- Facturación por segundo con mínimo de 60 s
- Escala solo y se detiene al no haber consultas

### Data Sharing

- Comparte datos entre clusters sin moverlos
- Consistente a transacción, entre cuentas y regiones
- Se consulta con queries de base de datos cruzada

## Ventajas

### Escala

- Cómputo y almacenamiento crecen sin pagarse de más
- RG: hasta 2,4x más rápido que RA3 con 30 % menos por vCPU

### Operación

- Gestionado: sin aprovisionar, parchear ni vigilar discos
- Multi-AZ con RPO = 0 y RTO menor a 60 segundos
- Backups automáticos con 24 h de retención por defecto

### Integración

- Zero-ETL desde Aurora, RDS MySQL y DynamoDB
- Spectrum consulta S3 sin cargar los datos
- Data API: SQL para Lambda y apps sin drivers

### Coste

- Hasta 5x mejor precio-rendimiento que otros DWH
- Reservas serverless: 24 % (1 año) o 45 % (3 años)

## Desventajas

### Coste

- Spectrum cobra el escaneo en S3 (~$5 por TB)
- Reservas provisioned: solo valen para el nodo exacto

### Límites

- Single-nodo sin réplica: no apto para producción
- RG solo en regiones que lo soportan

### Cambios

- Elastic resize: 10-15 minutos de parada
- RG comparte cómputo entre warehouse y data lake
- Restaurar un backup crea un clúster nuevo

## Fuentes

Amazon Redshift Management Guide (clústeres, nodos RA3/RG, managed storage), Compute capacity for Amazon Redshift Serverless y Amazon Redshift FAQs (data sharing, zero-ETL, Multi-AZ, reservas) (consultadas el 28-dic-2026).
