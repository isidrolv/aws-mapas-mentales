# Amazon S3 Glacier Flexible Retrieval

> Ancla mental: archivo económico que se restaura en minutos u horas

![Mapa mental de Amazon S3 Glacier Flexible Retrieval](../mapas/amazon-s3-glacier-flexible-retrieval.png)

[Abrir el mapa interactivo (HTML)](../mapas/amazon-s3-glacier-flexible-retrieval.html){ .md-button }

## Propiedades

### Clase de archivo

- La clase S3 usa el identificador GLACIER
- Pensada para datos consultados pocas veces al año
- El objeto permanece dentro de un bucket S3

### Modos de restauración

- Expedited suele tardar de 1 a 5 minutos
- Standard suele tardar de 3 a 5 horas
- Bulk suele tardar de 5 a 12 horas

### Duración y metadatos

- La duración mínima de almacenamiento es de 90 días
- Cada objeto archivado añade 40 KB de metadatos
- De esos metadatos, 8 KB usan tarifa S3 Standard

### Restauración previa

- El objeto archivado no se lee en tiempo real
- Una solicitud de restauración crea una copia temporal
- Bulk no tiene cargo de recuperación

## Ventajas

### Archivo económico

- Se adapta a copias de seguridad de largo plazo
- Ofrece alternativas de recuperación por urgencia

### Resiliencia S3

- Diseñada para 99,999999999 % de durabilidad
- Almacena datos en al menos tres zonas

### Gestión integrada

- Puede gestionarse desde la consola S3
- S3 Lifecycle automatiza transiciones de objetos

## Desventajas

### Espera de acceso

- La restauración debe completarse antes de leer
- Expedited depende de la capacidad disponible

### Facturación adicional

- El borrado antes de 90 días incurre en cargos
- Los metadatos pesan más para objetos pequeños

### Tamaño y transición

- No existe mínimo facturable de objeto para esta clase
- Lifecycle suele excluir objetos menores de 128 KB

## Fuentes

Fuente: Amazon S3 User Guide, https://docs.aws.amazon.com/AmazonS3/latest/userguide/glacier-storage-classes.html (29-dic-2026).
