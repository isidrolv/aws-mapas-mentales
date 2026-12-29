# AWS Database Migration Service (DMS)

> Ancla mental: mover bases de datos con poca parada

![Mapa mental de AWS Database Migration Service (DMS)](../mapas/aws-database-migration-service.png)

[Abrir el mapa interactivo (HTML)](../mapas/aws-database-migration-service.html){ .md-button }

## Propiedades

### Motores

- Migra bases relacionales, almacenes, NoSQL y otros
- Un extremo debe estar en AWS; no hace on-prem a on-prem
- Soporta migraciones homogéneas y heterogéneas

### Componentes

- Instancia de réplica gestionada donde corren las tareas
- Endpoints de origen y destino con credenciales y SSL
- DMS Serverless aprovisiona capacidad automáticamente

### Tipos de tarea

- Full load: copia los datos existentes una sola vez
- Full load + CDC: copia y replica cambios en curso
- CDC only: solo aplica cambios sobre una copia previa

### Conversión de esquema

- DMS Schema Conversion convierte esquemas y código
- Convierte tablas, vistas, procedimientos, funciones y tipos
- DMS SC es gratis; solo pagas el almacenamiento en S3

### Seguridad y alcance

- Cifra en reposo con KMS y en tránsito con SSL
- Homogéneas: mismas bases, sin instancia de réplica
- DMS Fleet Advisor inventaría servidores y esquemas

## Ventajas

### Poca parada

- Full load + CDC reduce la ventana de corte al mínimo
- Replica cambios continuos mientras la app sigue activa
- Automatiza la conversión de la mayor parte del esquema

### Ahorro de esfuerzo

- Gestiona servidores, parches y monitoreo por ti
- Escala la instancia o usa Serverless según la carga
- Valida los datos comparando origen y destino

### Coste y alcance

- Sin costes iniciales: pagas por uso por hora
- La transferencia entrante a DMS no se cobra
- Conecta orígenes on-premise con destinos gestionados

## Desventajas

### CDC no es tiempo real

- AWS no ofrece SLA de latencia para CDC
- La latencia puede subir a minutos en picos de carga
- Evítalo si exiges latencia subsegundo garantizada

### Límites de esquema

- No crea índices secundarios, claves foráneas ni usuarios
- Solo replica una parte limitada de sentencias DDL
- DMS Schema Conversion no migra los datos

### LOB y rendimiento

- Limited LOB trunca valores mayores de 32 KB por defecto
- Full LOB mode funciona, pero lastra el rendimiento

### Disponibilidad

- Multi-AZ añade sobrecarga y puede frenar la réplica
- Un failover durante full load hace fallar la tarea
- El almacenamiento extra de logs se factura aparte

## Fuentes

Guía de usuario de AWS DMS (qué es, componentes, prácticas recomendadas, migraciones homogéneas y DMS Schema Conversion) y página oficial de precios de AWS DMS (consultadas el 28-dic-2026).
