# Amazon DynamoDB

> Ancla mental: NoSQL serverless que responde en un dígito de ms

![Mapa mental de Amazon DynamoDB](../mapas/amazon-dynamodb.png)

[Abrir el mapa interactivo (HTML)](../mapas/amazon-dynamodb.html){ .md-button }

## Propiedades

### Datos

- Tablas, elementos y atributos sin esquema fijo
- Clave simple o compuesta (hash y sort)
- Atributos anidados hasta 32 niveles

### Índices

- Hasta 20 GSI y 5 LSI por tabla
- GSI: otra clave; LSI: misma partición
- Se actualizan solos con cada escritura

### Capacidad

- On-demand: escala solo, sin provisionar
- Provisioned: RCU y WCU que eliges por segundo
- RCU: 4 KB por unidad; WCU: 1 KB por unidad

### Streams y TTL

- Streams guarda cambios durante 24 horas
- TTL borra lo caducado en pocos días
- Ese borrado no consume capacidad de escritura

### Límites

- 40.000 RCU y 40.000 WCU por tabla por defecto
- 2.500 tablas por cuenta y región
- Sin límite práctico de tamaño de tabla

## Ventajas

### Rendimiento

- Milisegundos con un solo dígito, a toda escala
- Sin arranques en frío: recursos al instante

### Gestión

- Sin nodos, parches ni ventanas de mantenimiento
- Abarca picos de tráfico sin preparativos

### Coste

- Pagas por petición; cero sin actividad
- Reserved: hasta 77 % menos a 3 años
- Free tier: 25 RCU/WCU y 25 GB al mes

### Integración

- Streams activa Lambda con cada cambio
- Global tables: multi-región activo-activo

## Desventajas

### Modelo

- Proyectas máximo 100 atributos en índices
- Cada patrón de consulta pide su índice

### Capacidad

- Provisioned: pagas lo reservado aunque no lo uses
- Reducir provisionado: 27 veces por día

### Coste

- Cada lectura de Streams se factura aparte
- Standard-IA abarata GB, pero encarece peticiones

### Escala

- La consistencia fuerte duplica el coste de lectura
- Global tables: cada escritura replicada se paga

## Fuentes

DynamoDB Developer Guide (componentes, cuotas, TTL) y páginas de producto y precios de Amazon DynamoDB (consultadas el 28-dic-2026).
