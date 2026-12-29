# Amazon Neptune

> Ancla mental: grafo gestionado para datos muy conectados

![Mapa mental de Amazon Neptune](../mapas/amazon-neptune.png)

[Abrir el mapa interactivo (HTML)](../mapas/amazon-neptune.html){ .md-button }

## Propiedades

### Grafo

- Billones de relaciones, consultas en milisegundos
- Modelo propiedad: Gremlin y openCypher
- Modelo RDF: consultas SPARQL

### Cluster

- Un primario escribe; hasta 15 réplicas leen
- El volumen replica los datos entre varias AZs
- Las réplicas pueden estar en AZs distintas

### Almacenamiento

- SSD virtualizada: tolerante a fallos, autocurativa
- Los fallos de disco se reparan sin corte
- Backups continuos a S3 y punto en el tiempo

### Seguridad

- Cifrado en reposo con claves KMS
- Cifrado en tránsito y aislamiento en VPC

## Ventajas

### Modelado

- Lo que en SQL es un enredo, en grafo es un salto
- Reduce la complejidad del código de la app

### Rendimiento

- Consultas de grafo con latencia de milisegundos
- Diseñado para más de 99,99 % de disponibilidad

### Operación

- Sin hardware, parches ni configuración manual
- Tras un crash, se reinicia sin reconstruir caché

### Casos de uso

- Recomendadores, fraude y grafos de conocimiento
- Descubrimiento de fármacos y seguridad de red

## Desventajas

### Modelo fijo

- El modelo (propiedad o RDF) se fija al crear
- Un clúster no combina ambos modelos

### Especialización

- SPARQL y Gremlin hay que aprenderlos de verdad
- Sin experiencia en grafos, el diseño se alarga

### Escritura

- Todas las escrituras pasan por el primario
- Las réplicas solo leen, no escriben
- Hasta 15 réplicas por clúster: más, no se puede

## Fuentes

Amazon Neptune User Guide (What Is Amazon Neptune: introducción, componentes, réplicas, disponibilidad, seguridad) y página de producto Amazon Neptune (consultadas el 28-dic-2026).
