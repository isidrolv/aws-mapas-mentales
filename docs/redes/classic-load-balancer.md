# Classic Load Balancer

> Ancla mental: el balanceador heredado que conviene migrar

![Mapa mental de Classic Load Balancer](../mapas/classic-load-balancer.png)

[Abrir el mapa interactivo (HTML)](../mapas/classic-load-balancer.html){ .md-button }

## Propiedades

### Doble capa

- Balancea en capa 4 (TCP/SSL) y capa 7 (HTTP/HTTPS)
- Acepta listeners HTTP, HTTPS, TCP y SSL
- Round robin en TCP; least outstanding requests en HTTP

### Instancias

- Reparte el tráfico entre instancias EC2 registradas
- No soporta destinos por IP ni funciones Lambda
- Solo IPv4; no admite direccionamiento dual-stack

### Sesión y TLS

- Termina SSL en el balanceador con tu certificado X.509
- Sesiones pegajosas con cookies generadas por la aplicación
- Añade X-Forwarded-For, Proto y Port en HTTP/HTTPS

### Tiempos y zonas

- Idle timeout de 60 s por defecto (de 1 a 4000 s)
- Cross-zone desactivado por defecto vía API o CLI
- Distribuye por igual entre las zonas habilitadas

## Ventajas

### Simplicidad

- Configuración sencilla para apps en instancias EC2
- La API clásica crea balanceador y listeners de una vez
- Compatible con EC2-Classic y con VPC

### Funciones útiles

- Soporta listeners TCP y SSL para tráfico no HTTP
- Sesiones pegajosas con cookies propias de la app
- Incluye health checks y connection draining

### Migración asistida

- Un asistente crea un ALB o NLB equivalente
- Guías oficiales para migrar sin cortar el servicio
- Utilidades oficiales de copia replican la configuración

## Desventajas

### Generación anterior

- AWS recomienda migrar a un balanceador actual
- No admite enrutamiento por ruta, host ni cabeceras
- No soporta SNI, HTTP/2 ni gRPC

### Destinos limitados

- No registra destinos por IP ni funciones Lambda
- No funciona con contenedores ECS ni con IPv6
- No permite varios puertos de la misma instancia

### Coste de migrar

- El asistente crea otro balanceador, no convierte el actual
- Hay que actualizar IAM, CloudWatch, CLI y CloudFormation
- Redirigir el DNS puede tardar hasta 60 s por TTL

### Operación

- El asistente no migra etiquetas con prefijo aws:
- Al migrar a NLB no registra instancias muy antiguas
- Subidas largas pueden cortarse con el timeout por defecto

## Fuentes

Guía de usuario de Classic Load Balancers (qué es, listeners y timeout de inactividad), guía de usuario de Elastic Load Balancing (migración de Classic Load Balancer y funcionamiento) y páginas oficiales de características y precios de Elastic Load Balancing (consultadas el 28-dic-2026).
