# AWS Backup

> Ancla mental: una sola política de copias para todos tus servicios

![Mapa mental de AWS Backup](../mapas/aws-backup.png)

[Abrir el mapa interactivo (HTML)](../mapas/aws-backup.html){ .md-button }

## Propiedades

### Qué centraliza

- Copias de EC2, EBS, RDS, EFS, S3, DynamoDB y FSx
- También VMware, NAS, SQL Server y Oracle locales
- No gobierna las copias que hagas fuera del servicio

### Planes y reglas

- Un plan define frecuencia, ventana y retención
- Retención de snapshots: de 1 día a 100 años
- Copias continuas con PITR: retención de 1 a 35 días

### Bóvedas

- Contenedor con clave KMS y política de acceso
- El contenido de cada copia es inmutable
- Vault Lock en modo gobernanza o cumplimiento

### Copias y ciclo

- Copia entre regiones y entre cuentas de la organización
- Pasa de almacenamiento caliente a frío según tu regla
- En frío, la retención mínima es de 90 días

## Ventajas

### Un solo sitio

- Consola, API y CLI para todos los servicios
- Panel con el estado de copias y restauraciones

### Cumplimiento

- Audit Manager con controles e informes diarios
- Vault Lock impide borrar copias, incluso a root

### Escala

- Aplica planes por etiqueta a grupos de recursos
- Políticas entre cuentas con AWS Organizations

## Desventajas

### Coste

- Pagas almacenamiento, restauración y transferencia
- Probar una restauración se cobra por punto de recuperación

### Copias completas

- No todos los recursos admiten copias incrementales
- En esos casos cada copia es completa y encarece

### Solapamientos

- Algunos servicios ya tienen su propio backup nativo
- Puedes acabar pagando dos veces por lo mismo
- Ya en frío, no puedes cambiar la regla de transición

## Fuentes

AWS Backup Developer Guide (qué es, opciones de planes, bóvedas, Vault Lock y recursos admitidos) y AWS Backup pricing (consultadas el 29-dic-2026).
