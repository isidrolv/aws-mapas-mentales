# Amazon EFS

> Ancla mental: una carpeta NFS en la nube que crece sola

![Mapa mental de Amazon EFS](../mapas/amazon-efs.png)

[Abrir el mapa interactivo (HTML)](../mapas/amazon-efs.html){ .md-button }

## Propiedades

### Qué es

- Sistema de archivos NFS gestionado en la nube
- Protocolo NFSv4.1 o NFSv4.0, sin servidores
- Crece y se encoge solo hasta petabytes

### Montajes

- Varios clientes lo montan a la vez
- Hasta 25.000 conexiones por sistema
- 1 mount target por AZ y 1 VPC por sistema

### Alcance

- Regional: datos redundantes en varias AZ
- One Zone: los datos viven en una sola AZ
- Compatible con EC2, ECS, EKS, Lambda, Fargate

### Clases de datos

- Standard: SSD con latencia submilisegundo
- Infrequent Access: se toca pocas veces al trimestre
- Archive: se toca pocas veces al año

### Access Points

- Fijan usuario POSIX y directorio raíz
- Hasta 10.000 por sistema de archivos

## Ventajas

### Sin gestión

- No se provisiona ni administra capacidad
- Sin mínimos ni cuota de configuración
- El throughput elástico escala con la carga

### Compartición

- Ideal para home dirs, web y contenido
- Consistencia fuerte: lees lo último escrito

### Disponibilidad

- El Regional sobrevive a la caída de una AZ
- Cifrado en tránsito y en reposo

### Coste

- Pagas solo el almacenamiento y el uso real
- Free tier: 5 GB al mes durante 12 meses

## Desventajas

### Red

- Montar desde otra región degrada el rendimiento
- Para máximo throughput, latencia de 1 ms o menos
- Cruzar AZ al montar cuesta 0,01 USD por GB

### Compatibilidad

- No soporta clientes de Windows
- Sin ACL de NFS ni Kerberos

### Límites

- Un archivo no pasa de 47,9 TiB
- One Zone: si cae la AZ, pueden perderse datos
- Solo 1 VPC por sistema; otra cuenta, con ajustes

### Coste

- El throughput elástico factura los GB movidos
- One Zone no tiene free tier

## Fuentes

Amazon EFS User Guide (qué es, cuotas, access points) y página de precios de Amazon EFS (consultadas el 28-dic-2026).
