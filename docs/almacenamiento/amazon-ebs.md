# Amazon EBS

> Ancla mental: discos duraderos que sobreviven a la instancia

![Mapa mental de Amazon EBS](../mapas/amazon-ebs.png)

[Abrir el mapa interactivo (HTML)](../mapas/amazon-ebs.html){ .md-button }

## Propiedades

### Naturaleza

- Almacenamiento de bloques duradero para EC2
- Por defecto, cada volumen vive en una sola zona

### Tipos de volumen

- gp3: SSD general, de 1 GiB a 64 TiB
- io2: SSD de IOPS provisionados, hasta 256.000 IOPS
- st1: HDD de alto throughput para escaneos grandes
- sc1: HDD frío para datos accedidos de vez en cuando

### Rendimiento

- gp3: 3.000 IOPS y 125 MiB/s de base incluidos
- gp3: hasta 80.000 IOPS y 2.000 MiB/s provisionables
- io2: bajo 500 microsegundos con instancias Nitro

### Snapshots

- Copia incremental de punto en tiempo en S3
- Se replica entre todas las zonas de la región
- Recupera un volumen nuevo exacto en cualquier zona

### Ciclo de vida

- Multi-Attach: un volumen en varias instancias a la vez
- Los volúmenes se pueden borrar para dejar de pagar

## Ventajas

### Persistencia

- La terminación de la instancia no borra sus datos
- El sistema queda como estaba al volver a arrancar

### Flexibilidad

- Elastic Volumes ajusta el volumen en caliente
- Migra de gp2 a gp3 sin interrumpir la instancia

### Copias

- Snapshot para backup y clonado de volúmenes
- Restaura el disco tras un fallo o un borrado

### Rendimiento

- gp3 mantiene de forma indefinida el IOPS provisionado
- io2 entrega rendimiento submilisegundo estable

### Uso

- Sirve como disco de arranque y para bases de datos
- También para apps con escaneos continuos de disco

## Desventajas

### Zona única

- Solo se puede montar en instancias de la misma zona
- Si falla la zona de disponibilidad, el volumen se pierde

### Backup

- AWS no crea snapshots automáticos por ti
- Borrar un snapshot no siempre baja la factura

### Detach

- Desmontar en caliente exige desmontar antes
- El disco raíz no se puede desmontar sin detener la instancia
- Un Force Detach puede dañar el sistema de archivos

### Coste

- El volumen desmontado sigue en la factura
- st1 y sc1 rinden mal con I/O aleatorio pequeño

## Fuentes

Amazon EC2 User Guide (Amazon EBS volumes, Amazon EBS volume types, gp3, io2, st1 y sc1, Amazon EBS snapshots y Detach an Amazon EBS volume) (consultadas el 28-dic-2026).
