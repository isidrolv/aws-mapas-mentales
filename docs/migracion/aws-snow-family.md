# AWS Snow Family

> Ancla mental: petabytes en un dispositivo físico, sin depender de la red

![Mapa mental de AWS Snow Family](../mapas/aws-snow-family.png)

[Abrir el mapa interactivo (HTML)](../mapas/aws-snow-family.html){ .md-button }

## Propiedades

### Qué es

- Dispositivos físicos para mover datos sin red
- También ejecutan cómputo de AWS en el borde
- Son de AWS: se alquilan por trabajo, no se compran

### Dispositivos vigentes

- Snowball Edge Storage Optimized: 210 TB útiles
- Snowball Edge Compute Optimized: 28 TB NVMe
- Ambos con 104 vCPU y 416 GB de memoria

### Trabajo y envío

- Pides el dispositivo con un bucket S3 de destino
- Se desbloquea con AWS OpsHub y se conecta a tu LAN
- Al volver, AWS mueve los datos a S3 y los verifica

### Cifrado y seguridad

- Tu clave KMS cifra el código de desbloqueo del trabajo
- Datos en reposo con SSE y en tránsito con SSL
- TPM, 256 bits y borrado según guías NIST al devolverlo

## Ventajas

### Sin red

- Mueve petabytes cuando el ancho de banda no alcanza
- Procesa datos en sitio sin conexión a internet

### Rendimiento

- Hasta 1,5 GB/s de transferencia en Storage Optimized
- Un puerto de hasta 100 Gbit para cargar datos

### Cadena de custodia

- Chasis reforzado con sellos y detección de manipulación
- Etiquetas NFC para verificar que el dispositivo es legítimo

## Desventajas

### Fin del servicio

- Cerrado a clientes nuevos desde el 7-nov-2025
- Soporte en regiones comerciales hasta el 31-dic-2026
- GovCloud y ADC con trabajos activos no se ven afectados

### Dispositivos retirados

- Snowcone: soporte terminado el 12-nov-2025
- Snowmobile: soporte terminado el 14-mar-2024
- Snowblade: soporte terminado el 12-nov-2024

### Operación

- Solo un puerto de red utilizable a la vez
- Los cables y ópticas los pones tú
- Alternativas: DataSync, Data Transfer Terminal u Outposts

## Fuentes

AWS Snowball Edge Developer Guide (dispositivos, protección de datos y cambio de disponibilidad), página de producto AWS Snowball, blog AWS Snow device updates y lista Services in Full Shutdown (consultadas el 29-dic-2026).
