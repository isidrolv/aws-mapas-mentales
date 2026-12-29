# AWS DataSync

> Ancla mental: mover datos de local a AWS sin fricción

![Mapa mental de AWS DataSync](../mapas/aws-datasync.png)

[Abrir el mapa interactivo (HTML)](../mapas/aws-datasync.html){ .md-button }

## Propiedades

### Qué hace

- Transfiere archivos y objetos por la red
- Hacia AWS, de AWS y entre nubes ajenas

### Orígenes locales

- NFS, SMB, HDFS y almacenamiento de objetos
- El agente corre en tus máquinas locales

### Destinos AWS

- S3, EFS y FSx para archivos
- FSx Windows, Lustre, OpenZFS y ONTAP

### Otras nubes

- Google Cloud Storage y Azure Blob
- Wasabi, R2, B2, OCI y más proveedores

### Modos y límites

- Basic: 50 M de objetos por tarea local-AWS
- Enhanced: prácticamente ilimitados
- Hasta 10 Gbps por tarea con agente
- Soporta copias incrementales con cambios

## Ventajas

### Velocidad

- Protocolo propio y arquitectura multi-hilo
- Acelera migraciones y réplicas recurrentes

### Seguridad

- Cifrado y validación de integridad incluidos
- Puntos de acceso VPC para evitar internet
- Acceso a AWS con roles IAM

### Automatización

- Tareas programadas para réplica continua
- Automatiza infraestructura y proceso de copia

### Casos

- Archivar datos fríos en S3 Glacier
- Alimentar data lakes y análisis en la nube
- Sincronizar sistemas de ficheros de standby

## Desventajas

### Límites

- Basic: 25 M de objetos por tarea entre AWS
- Máximo 50 ejecuciones en cola por tarea
- Sin agente, el máximo es 5 Gbps

### Costes

- Cobra $0.015/GB y $0.55 por ejecución Enhanced
- Suma cargos de S3, EFS y transferencia
- Usar PrivateLink con tu agente añade cargos

### Restricciones

- Ruta de fichero de hasta 4.096 bytes
- Componente de ruta de hasta 255 bytes
- Cupo por defecto: 100 tareas por cuenta y región

## Fuentes

AWS DataSync User Guide (qué es y quotas) y AWS DataSync pricing (consultadas el 28-dic-2026).
