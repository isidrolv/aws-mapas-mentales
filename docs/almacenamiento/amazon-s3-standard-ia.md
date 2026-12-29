# Amazon S3 Standard-IA

> Ancla mental: acceso en milisegundos a datos que rara vez se tocan

![Mapa mental de Amazon S3 Standard-IA](../mapas/amazon-s3-standard-ia.png)

[Abrir el mapa interactivo (HTML)](../mapas/amazon-s3-standard-ia.html){ .md-button }

## Propiedades

### Acceso y rendimiento

- Mismo acceso en milisegundos que S3 Standard
- Durabilidad del 99,999999999 % (once nueves)
- Disponibilidad diseñada del 99,9 % con SLA del 99 %

### Duración y tamaño

- Mínimo 30 días de almacenamiento por objeto
- Objetos menores de 128 KB se facturan como 128 KB

### Ubicación de datos

- Copias redundantes en 3 o más zonas de disponibilidad
- Resistente a la pérdida física de una zona

### Uso y transiciones

- Ideal para backups y datos de recuperación ante desastres
- S3 Lifecycle lo traspasa sin cambiar la aplicación
- Cada GET o COPY de un objeto suma recargo por GB

## Ventajas

### Coste

- Almacenamiento por GB más barato que S3 Standard
- Ahorra si el dato vive mucho tiempo sin leerse

### Acceso inmediato

- Lee y escribe sin restaurar el objeto antes
- Sirve para datos fríos que a veces hay que consultar

### Confiabilidad

- Apta para la única copia de datos irreproducibles
- Más disponible y resiliente que S3 One Zone-IA

### Integración

- Coexiste con otras clases S3 en el mismo bucket
- Soporta cifrado, replicación, etiquetas y Object Lock

## Desventajas

### Costes ocultos

- El recargo por GB se acumula si se lee con frecuencia
- El prorrateo por 30 días sorprende si borras pronto
- Los objetos pequeños no aprovechan su precio reducido

### Frecuencia de acceso

- Pierde sentido si consultas los datos a diario
- Pensada para un acceso aproximado de una vez al mes

### Comparativa

- No es más rápida que S3 Standard: igual latencia
- Con acceso cambiante conviene Intelligent-Tiering

## Fuentes

Amazon S3 User Guide (Understanding and managing Amazon S3 storage classes), Amazon S3 storage classes y Amazon S3 Pricing (consultadas el 28-dic-2026).
