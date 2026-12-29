# Amazon S3 Intelligent-Tiering

> Ancla mental: S3 que rebaja solo el precio, nunca el acceso

![Mapa mental de Amazon S3 Intelligent-Tiering](../mapas/amazon-s3-intelligent-tiering.png)

[Abrir el mapa interactivo (HTML)](../mapas/amazon-s3-intelligent-tiering.html){ .md-button }

## Propiedades

### Niveles automáticos

- Frequent Access: nivel inicial al cargar el objeto
- A los 30 días sin acceso, baja a Infrequent Access
- A los 90 días, baja a Archive Instant Access

### Niveles opcionales

- Archive Access: tras 90 días; recupera en 3 a 5 horas
- Deep Archive Access: tras 180 días; recupera en 12 horas
- Ambos requieren RestoreObject antes de leer

### Límites

- Sin duración mínima ni coste de transición entre niveles
- Objetos menores de 128 KB no se vigilan ni se mueven
- Los menores de 128 KB pagan siempre tarifa Frequent

### Fiabilidad

- Durabilidad del 99,999999999 % (once nueves)
- Disponibilidad diseñada del 99,9 % con SLA del 99 %

### Costes

- Cada objeto paga un cargo mensual de vigilancia
- Cero cargo de recuperación en ningún nivel

## Ventajas

### Ahorro

- El nivel Infrequent ahorra hasta un 40 % de storage
- El nivel Archive Instant ahorra hasta un 68 %
- Deep Archive ahorra hasta un 95 % en datos fríos

### Sin fricción

- El ahorro se aplica objeto a objeto sin tocar nada
- Si el objeto vuelve a leerse, sube solo a Frequent
- No exige crear reglas de S3 Lifecycle

### Flexibilidad

- Puede ser la clase por defecto del bucket
- Compatible con replicación, cifrado y Object Lock

### Cero riesgo

- No hay que adivinar el patrón de acceso
- Ahorro automático aunque el acceso cambie cada mes

## Desventajas

### Costes fijos

- El cargo de vigilancia se paga aunque el dato no se mueva
- Miles de objetos vigilados suman en la factura

### Límites

- Con objetos pequeños no hay ahorro de tiering
- Si se activan A o DA, el acceso pasa a ser asíncrono

### Expectativas

- Con patrón fijo, una clase fija puede ser más barata
- Si se lee a diario, pagas tarifa Frequent más vigilancia

## Fuentes

Amazon S3 User Guide (Managing storage costs with Amazon S3 Intelligent-Tiering y How S3 Intelligent-Tiering works), Amazon S3 storage classes y Amazon S3 Pricing (consultadas el 28-dic-2026).
