# AWS Config

> Ancla mental: una radiografía continua de cómo están tus recursos

![Mapa mental de AWS Config](../mapas/aws-config.png)

[Abrir el mapa interactivo (HTML)](../mapas/aws-config.html){ .md-button }

## Propiedades

### Grabación

- Por defecto graba todos los tipos de recurso soportados
- Puedes incluir o excluir tipos de recurso
- Un grabador por cuenta y por región

### Cobertura

- Cubre más de 350 tipos de recursos AWS
- Detecta cambios hechos fuera de las API
- Registra relaciones entre recursos

### Historial

- Envía ficheros de historial a S3 cada 6 horas
- Snapshots de cuenta completa bajo demanda
- Ficheros en JSON; admite cifrado KMS

### Organización

- Agregadores: hasta 10.000 cuentas por agregador
- Solo un canal de entrega por cuenta y región
- Avisa de cambios de configuración y de conformidad

## Ventajas

### Control de cambios

- Pista qué cambió, cuándo y el estado previo
- Correlaciona cambios con eventos de la cuenta
- Simplifica la depuración de incidentes

### Historial

- Reconstruye el estado de un recurso en cualquier fecha
- Audita la configuración antes de un incidente

### Organización

- Vista única de configuración entre cuentas
- Alerta ante cambios de seguridad no autorizados
- Sirve de base para auditorías y conformance

## Desventajas

### Latencia

- La grabación es mejor esfuerzo, no en tiempo real
- Los avisos de cambio llegan minutos después
- Eliminar ciertos recursos tarda hasta 360 h en registrarse

### Coste

- Cada elemento de configuración continuo cuesta $0,003
- El elemento de grabación diaria cuesta $0,012

### Limitaciones

- Solo detecta cambios: no puede impedirlos
- No soporta buckets S3 con Object Lock para entrega
- Los tipos sin tag no conservan datos de etiquetas

### Cobertura

- La cobertura de tipos varía según la región
- Las consultas avanzadas soportan solo un subconjunto

## Fuentes

AWS Config Developer Guide (cómo funciona AWS Config, tipos de recurso soportados, límites del servicio y canal de entrega) y página de precios de AWS Config (consultadas el 28-dic-2026).
