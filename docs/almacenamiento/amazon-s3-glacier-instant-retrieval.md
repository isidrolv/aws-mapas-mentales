# Amazon S3 Glacier Instant Retrieval

> Ancla mental: archivo barato que se lee en milisegundos

![Mapa mental de Amazon S3 Glacier Instant Retrieval](../mapas/amazon-s3-glacier-instant-retrieval.png)

[Abrir el mapa interactivo (HTML)](../mapas/amazon-s3-glacier-instant-retrieval.html){ .md-button }

## Propiedades

### Clase de archivo

- Clase de almacenamiento S3 para datos de archivo
- Durabilidad del 99,999999999 % en 3 o más zonas
- Disponibilidad diseñada del 99,9 % con SLA del 99 %

### Retrieval

- Recuperación en milisegundos sin restaurar antes
- Misma latencia y throughput que S3 Standard

### Límites

- Duración mínima de almacenamiento: 90 días
- Tamaño mínimo facturable: 128 KB por objeto

### Uso recomendado

- Para datos duraderos leídos unas pocas veces al año
- Imágenes médicas, medios de news y archivos de UGC

### Comparativa

- A diferencia de Flexible Retrieval, no exige restaurar
- Es la clase de archivo más rápida de las tres de S3

## Ventajas

### Ahorro

- Hasta un 68 % más barato que S3 Standard-IA
- Muy bajo coste de almacenamiento por GB

### Acceso

- No interrumpe apps que leen el archivo a demanda
- Carga directa con la API PUT de S3

### Gestión

- S3 Lifecycle traslada objetos a esta clase sin código
- Soporta cifrado, etiquetas y todas las funciones de S3

### Resiliencia

- Misma durabilidad y resiliencia que S3 Standard
- Resistente a la pérdida física de una zona de disponibilidad

### Caso de uso

- Conserva años de datos que se consultan de vez en cuando
- Apta para genómica y otros datos de larga vida

## Desventajas

### Restricciones

- Borrar antes de los 90 días cobra el tiempo que falta
- Los objetos de menos de 128 KB no ahorran nada

### Costes de acceso

- Cada lectura del objeto suma un cargo por GB recuperado
- El acceso es más caro que en S3 Standard-IA

### Alternativas

- Sin sentido si el dato se consulta varias veces al mes
- Flexible Retrieval almacena un 10 % más barato

## Fuentes

Amazon S3 User Guide (Understanding S3 Glacier storage classes y Understanding and managing Amazon S3 storage classes), Amazon S3 storage classes y Amazon S3 Pricing (consultadas el 28-dic-2026).
