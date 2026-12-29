# Amazon ElastiCache

> Ancla mental: datos en RAM, latencia de microsegundos

![Mapa mental de Amazon ElastiCache](../mapas/amazon-elasticache.png)

[Abrir el mapa interactivo (HTML)](../mapas/amazon-elasticache.html){ .md-button }

## Propiedades

### Engines

- Valkey, Redis OSS y Memcached con sus APIs nativas
- Valkey cuesta 20 % menos por nodo que Redis OSS
- AWS mantiene el soporte de las versiones Redis OSS

### Deployment

- Serverless o basado en nodos, a elegir al crear
- Serverless: escala sin paradas y Multi-AZ siempre
- Serverless con SLA del 99,99 %

### Réplicas

- Hasta 5 réplicas de lectura por primario
- Réplicas solo en Valkey y Redis OSS
- Las réplicas leen y hacen de standby cálido

### Multi-AZ

- Failover automático: el DNS apunta a la réplica
- El endpoint se conserva, la app no cambia
- El nodo de reemplazo se incorpora en ~6 min

### Persistencia

- Data tiering: RAM + SSD NVMe local en cada nodo
- Backups en S3 con retención de hasta 35 días

## Ventajas

### Rendimiento

- Lecturas en microsegundos, no milisegundos
- Con RDS MySQL: hasta 80x más rápido en lecturas
- Data tiering: hasta 60 % de ahorro con datos fríos

### Escala

- Serverless escala al instante, sin planificar
- Resharding en caliente en Valkey y Redis OSS
- Valkey: hasta 310 TiB en un solo clúster

### Resiliencia

- Global Datastore: hasta 2 regiones secundarias
- Promoción a primario en menos de un minuto
- Durabilidad: log Multi-AZ sin pérdida de datos

### Ecosistema

- Caché de front para RDS, Aurora y DynamoDB
- Migración de Redis propio sin downtime

## Desventajas

### Volatilidad

- Al llenarse la RAM, expulsa claves por política
- Sin el modo durabilidad, puede perderse estado

### Memcached

- Sin Global Datastore, data tiering ni durabilidad
- Su escalado es solo añadir o cambiar nodos

### Facturación

- Nodos: pagas nodo-hora según el tipo elegido
- Métricas detalladas y alarmas se cobran aparte

## Fuentes

FAQs de Amazon ElastiCache (engines, deployment, réplicas, Multi-AZ, Global Datastore, durabilidad, data tiering, backups) y Amazon ElastiCache User Guide (consultadas el 28-dic-2026).
