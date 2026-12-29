# Amazon S3 Glacier Deep Archive

> Ancla mental: el archivo más barato, recuperable en horas

![Mapa mental de Amazon S3 Glacier Deep Archive](../mapas/amazon-s3-glacier-deep-archive.png)

[Abrir el mapa interactivo (HTML)](../mapas/amazon-s3-glacier-deep-archive.html){ .md-button }

## Propiedades

### Clase de archivo

- La opción de almacenamiento más barata de AWS
- Durabilidad del 99,999999999 % en 3 o más zonas
- Disponibilidad del 99,99 % tras restaurar el objeto
- Recargo por cada GB de datos recuperados

### Restauración

- Es archivo: no hay acceso en tiempo real
- RestoreObject crea una copia temporal para leer
- Standard: dentro de 12 horas; Bulk: dentro de 48

### Límites

- Duración mínima de almacenamiento: 180 días
- Añade 40 KB de metadatos facturados por objeto
- Sin tier expedited: solo Standard y Bulk

### Uso recomendado

- Para cumplir normas que exigen conservar datos años
- Pensada para retener datos de 7 a 10 años o más
- Alternativa gestionada a las cintas magnéticas

## Ventajas

### Ahorro

- Almacena a largo plazo al coste más bajo del cloud
- La recuperación Bulk cuesta una fracción de la Standard

### Cumplimiento

- Ideal para conservación digital con retención multi-anual
- Sirve también para backup y recuperación ante desastres

### Operación

- Se gestiona con las API y funciones de S3
- Carga directa con PUT y migración por S3 Lifecycle
- También se restaura con S3 Batch Operations

### Resiliencia

- Misma durabilidad y resiliencia que S3 Standard
- Resistente a la pérdida física de una zona de disponibilidad

## Desventajas

### Restricciones

- Borrar antes de 180 días cobra el tiempo que falta
- El prorrateo castiga si rotas datos con frecuencia
- Con miles de objetos pequeños, los 40 KB encarecen

### Acceso

- Leer un objeto exige esperar de 12 a 48 horas
- La copia restaurada se paga a tarifa de S3 Standard

### Alcance

- Inútil si la aplicación necesita lecturas frecuentes
- La copia temporal expira y hay que restaurar de nuevo

## Fuentes

Amazon S3 User Guide (Understanding S3 Glacier storage classes y Understanding and managing Amazon S3 storage classes), Amazon S3 storage classes y Amazon S3 Pricing (consultadas el 28-dic-2026).
