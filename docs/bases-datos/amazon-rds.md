# Amazon RDS

> Ancla mental: la BD relacional donde AWS hace la faena

![Mapa mental de Amazon RDS](../mapas/amazon-rds.png)

[Abrir el mapa interactivo (HTML)](../mapas/amazon-rds.html){ .md-button }

## Propiedades

### Motores

- MySQL, PostgreSQL, MariaDB, Oracle, SQL Server y Db2
- Cada motor con sus versiones soportadas
- Clases db.m\*, db.c\*, db.r\*, db.t\*, db.z\*, db.x\*

### Multi-AZ

- Standby síncrono en otra AZ, a cargo de AWS
- Failover automático al detectar fallos
- DB cluster: 2 lectores en 3.ª AZ que sirven lecturas

### Réplicas

- Réplicas de solo lectura, asíncronas
- Hasta 15 por instancia primaria por defecto
- También entre regiones, con canal seguro

### Copias automáticas

- Retención de 0 a 35 días
- Restaura a cualquier punto del periodo
- La primera es completa, las demás incrementales
- Hasta 100 snapshots manuales por región

### Almacenamiento

- SSD general o Provisioned IOPS, por GB
- PiOPS: 1.000 a 256.000 IOPS, 100 GiB a 64 TiB
- Storage magnético en desuso desde 2026

## Ventajas

### Gestión

- AWS gestiona parches, backups y recuperación
- Sin tocar el hardware ni el sistema

### Escala

- Añade réplicas para escalar las lecturas
- Cambia la clase de instancia sin reinstalar

### Coste

- On-Demand por hora, sin compromiso
- RIs de RDS: hasta 69 % menos en carga estable

### Extras

- Sin coste por replicar Multi-AZ entre AZ
- Free tier: 750 h/mes de t3.micro, 12 meses

## Desventajas

### Gestión

- Afinar las consultas sigue siendo tuyo
- El acceso al SO exige la opción RDS Custom

### Coste

- Pagas el storage provisionado, no el usado
- Instancia parada: sigue costando su storage

### Copias

- En Multi-AZ cluster, la retención mínima es 1 día
- Cambiar retencia a 0 causa una interrupción

## Fuentes

Amazon RDS User Guide (resumen, réplicas, copias automáticas, cuotas) y página de precios de Amazon RDS (consultadas el 28-dic-2026).
