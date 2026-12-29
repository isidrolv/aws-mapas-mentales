# Amazon MSK

> Ancla mental: Kafka gestionado donde tú eliges brokers y zonas

![Mapa mental de Amazon MSK](../mapas/amazon-msk.png)

[Abrir el mapa interactivo (HTML)](../mapas/amazon-msk.html){ .md-button }

## Propiedades

### Clúster

- Mínimo 1 broker por zona de disponibilidad
- Hasta 30 brokers por clúster (60 en modo KRaft)
- Cada AZ usa su propia subred VPC del clúster

### Brokers

- Dos tipos: brokers Standard y brokers Express
- Storage de 1 GiB a 16.384 GiB por broker Standard
- MSK Serverless: AWS gestiona los brokers por ti

### Gestión

- AWS detecta fallos y sustituye brokers automáticamente
- Reutiliza el storage del broker caído al recuperarse
- Puedes sumar o quitar brokers, siempre múltiplo de AZ

### Metadatos

- KRaft: controladores incluidos sin coste extra
- ZooKeeper: el modo clásico para coordinar metadatos

## Ventajas

### Gestión

- Sin operar Kafka: AWS gestiona control y recuperación
- Compatible con el ecosistema Apache Kafka sin cambios

### Resiliencia

- Recuperación automática con mínima interrupción
- Tras la recuperación, los brokers conservan su IP

### Flexibilidad

- Escala el clúster sumando brokers sin migrar
- Upgrade in situ de Standard a Express brokers

### Ecosistema

- MSK Connect para conectar fuentes y destinos
- MSK Replicator duplica datos entre clústeres y regiones

## Desventajas

### Coste

- Standard: pagas hora de instancia y GB-mes de storage
- Serverless: cobra por clúster, por partición y por GB
- Cross-region: Replicator suma la transferencia de datos

### Límites

- 90 brokers por cuenta y región por defecto
- Aumentar cuotas de brokers se pide en Service Quotas

### Operación

- Tú creas los topics y gestionas productores y consumidores
- Solo versiones de Apache Kafka soportadas por MSK

### Zonas

- Los brokers viven en tu VPC: hay que planear subredes
- Express brokers requieren 3 zonas de disponibilidad

## Fuentes

Amazon MSK Developer Guide (qué es, clústeres, brokers, cuotas) y página de precios de Amazon MSK, consultadas el 28-dic-2026.
