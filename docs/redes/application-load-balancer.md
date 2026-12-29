# Application Load Balancer

> Ancla mental: capa 7, decide por el contenido de la petición

![Mapa mental de Application Load Balancer](../mapas/application-load-balancer.png)

[Abrir el mapa interactivo (HTML)](../mapas/application-load-balancer.html){ .md-button }

## Propiedades

### Capa 7

- Funciona en la capa 7 del modelo OSI
- Reenvía por ruta, host, cabeceras o query
- Soporta HTTP, HTTPS, HTTP/2 y gRPC

### Escuchadores

- Reglas con prioridad, condiciones y acciones
- TLS terminado en el ALB con certificados ACM
- Redirecciones y respuestas HTTP personalizadas

### Destinos

- Tipos de destino: instancia, IP o Lambda
- Un destino puede estar en varios grupos
- Algoritmos: round robin, menos peticiones, aleatorio

### Red

- Mínimo 2 subredes de zonas distintas
- Cada subred pide /27 con 8 IPs libres
- Cross-zone activado por defecto

### Sesión y límites

- Sesiones pegajosas por cookie (LB o app)
- Idle timeout de 60 s por defecto
- Dual-stack: IPv4 e IPv6 para clientes

## Ventajas

### Microservicios

- Una URL para varios servicios y dominios
- Varios servicios en la misma instancia, por puerto
- Health checks por grupo: cada servicio a su medida

### Escala

- Destinos nuevos reciben tráfico al pasar el check
- DNS failover: saca la zona mala de la resolución

### Seguridad

- Integración con AWS WAF en el propio ALB
- Autenticación con Cognito u OIDC integrada
- Security group como firewall de entrada

### Funciones

- Lambda como destino para cargas serverless
- Protección anti-desincronización HTTP (desync)

## Desventajas

### Costes

- 0,0225 $/h en US East 1, más 0,008 $ por LCU
- Lambda como destino consume más LCU por GB
- Cada LCU extra se mide por el mayor de 4 ejes

### Dependencias

- Lambda destino: una función por grupo; sin gRPC ni IPv6
- WAF no funciona en subredes Local Zone
- Outposts: sin WAF, sin stickiness, sin JWT

### Operación

- Sin 8 IPs libres, la escala se queda atascada
- Muchas reglas encarecen el eje de evaluaciones
- Sin IPv6 en la autenticación hacia el IdP

## Fuentes

Application Load Balancers User Guide (qué es, listeners, target groups, load balancers) y página oficial de precios de Elastic Load Balancing (consultadas el 28-dic-2026).
