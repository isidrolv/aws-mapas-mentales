# Amazon Aurora

> Ancla mental: disco y procesador por separado

![Mapa mental de Amazon Aurora](../mapas/amazon-aurora.png)

[Abrir el mapa interactivo (HTML)](../mapas/amazon-aurora.html){ .md-button }

## Propiedades

### Arquitectura

- Computo y almacenamiento separados por diseño
- Volumen de cluster con copia en cada AZ
- 6 copias de los datos en 3 AZ, síncronas

### Instancias

- 1 escribidor y hasta 15 lectores por cluster
- Los lectores comparten el storage del escribidor
- El endpoint de cluster apunta siempre al primario

### Failover

- Automático, restaurado en menos de 60 s
- Prioridad de promoción de 0 a 15
- Sin lectores, el primario se repara en &lt;10 min

### Serverless v2

- 1 ACU equivale a 2 GiB de memoria más CPU
- Rango de 0 a 384 ACU en pasos de 0,5
- Escala sin cortar conexiones; a 0 en reposo

### Variantes

- Compatibles con MySQL y PostgreSQL
- El storage crece solo, sin reprovisionar

## Ventajas

### Lecturas

- Hasta 15 réplicas con retardo de milisegundos
- El endpoint de lectores reparte las consultas

### Fiabilidad

- Tolera perder una AZ sin perder datos
- Los datos aguantan aunque fallen las instancias

### Coste

- Pagas una sola copia del almacenamiento
- Serverless: solo por ACU-hora en uso activo

### Rendimiento

- Sin I/O freezes ni picos en los backups
- Escalas el compute en minutos, sin reinstalar

## Desventajas

### Versiones

- Serverless al tope exige versiones recientes
- La plataforma limita el rango de escala

### Operación

- El failover corta lecturas y escrituras
- Sin lectores no hay failover, solo reparación

### Límites

- Multi-región: hay que montar Global Database
- El volumen de cluster no pasa de 256 TiB

## Fuentes

Amazon Aurora User Guide (clusters, alta disponibilidad, Serverless v2, escalabilidad) y página de precios de Amazon RDS (consultadas el 28-dic-2026).
