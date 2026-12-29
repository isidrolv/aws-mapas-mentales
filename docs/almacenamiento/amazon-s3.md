# Amazon S3

> Ancla mental: objetos en buckets con once nueves de durabilidad

![Mapa mental de Amazon S3](../mapas/amazon-s3.png)

[Abrir el mapa interactivo (HTML)](../mapas/amazon-s3.html){ .md-button }

## Propiedades

### Estructura

- Bucket: contenedor con nombre único global y región fija
- Objeto: datos y metadatos que se identifican por su clave
- Objeto único de hasta 48,8 TiB; multiparte desde 100 MB

### Clases y ciclo

- S3 Standard es la clase por defecto al subir objetos
- Un bucket puede mezclar clases de almacenamiento distintas
- S3 Lifecycle mueve o expira objetos según reglas

### Versionado

- Desactivado por defecto y se activa a nivel de bucket
- Cada cambio guarda una versión con su ID recuperable
- Borrar sin versiones activas deja un marcador de borrado

### Replicación

- CRR copia entre regiones; SRR copia en la misma región
- La replicación en vivo solo copia objetos nuevos o cambiados
- RTC replica el 99,99 % en 15 minutos con SLA

### Seguridad

- Buckets y objetos son privados por defecto al crearse
- Permisos con IAM, políticas de bucket y puntos de acceso
- Object Lock retiene objetos con modelo WORM inmutable
- SSE-S3 cifra automáticamente las cargas nuevas sin coste

## Ventajas

### Casos de uso

- Sirve para data lakes, backup, archivo y sitios web
- Escala sin aprovisionar servidores ni discos
- Se integra con analítica, IoT y aplicaciones móviles

### Automatización

- Lifecycle mueve datos a clases más frías sin código
- S3 Batch Operations aplica acciones a gran escala

### Resistencia

- Durabilidad diseñada del 99,999999999 % (11 nueves)
- Replica los datos en al menos tres zonas de disponibilidad

## Desventajas

### Costes variables

- Se paga por almacenamiento, peticiones y salida de datos
- Guardar varias versiones multiplica el almacenamiento facturado
- La transferencia entre regiones para CRR añade coste

### Operación

- El versionado activado no vuelve al estado sin versionar
- Servir contenido público exige ajustar Block Public Access

### Límites

- Las políticas de bucket admiten como máximo 20 KB
- Cada parte de una carga multiparte mide al menos 5 MiB

## Fuentes

Amazon S3 User Guide (What is Amazon S3, versioning, replication, storage classes, lifecycle y default encryption), Amazon S3 Pricing y Amazon S3 Storage Classes (consultadas el 28-dic-2026).
