# Network Load Balancer

> Ancla mental: capa 4, flujos a escala de millones

![Mapa mental de Network Load Balancer](../mapas/network-load-balancer.png)

[Abrir el mapa interactivo (HTML)](../mapas/network-load-balancer.html){ .md-button }

## Propiedades

### Capa 4

- Funciona en la capa 4 del modelo OSI
- Millones de peticiones por segundo
- Reparto por hash de flujo, no por contenido

### Protocolos

- Listeners TCP, TLS, UDP, QUIC y combinados
- Soporta mTLS: verifica certificados del cliente
- Preserva la IP del cliente por defecto

### Destinos

- Tipos de destino: instancia, IP o ALB
- Sin funciones Lambda como destino
- Sesiones pegajosas solo por IP de origen

### Red

- IP estática por subred; EIP opcional
- Dual-stack: clientes IPv4 e IPv6
- Cada zona crea un nodo con su propia ENI

### Tiempos

- Idle TCP: 350 s por defecto (60 a 6000 s)
- Idle TLS fijo en 350 s; keepalive cada 20 s

## Ventajas

### Rendimiento

- Latencia mínima: no interpreta la capa 7
- Apta para cargas volátiles y pico
- Conexiones TCP de larga duración

### Escala

- Cada NLCU cubre 100.000 conexiones TCP activas
- Cada zona con su propio nodo e IP

### Redundancia

- DNS zonal: la zona cae, se saca del DNS
- Zonal shift: retira una zona del servicio
- Destinos IP fuera de tu VPC: on-prem por DX/VPN

## Desventajas

### Alcance

- No inspecciona HTTP: sin reglas por ruta ni host
- Sin integración con AWS WAF
- Sin autenticación por usuario (OIDC/Cognito)

### Tiempos

- Flujo UDP inactivo 120 s: vuelve a otro destino
- Conexión TCP tras el idle: RST al cliente
- EC2 debe responder en 30 s o no hay retorno

### Red

- Cross-zone off por defecto: cada zona, sus targets
- 55.000 conex/min por IP y destino sin preserve
- Quitar y añadir subred cambia su IP sin EIP

### Costes

- UDP y TLS consumen NLCU distinto a TCP
- EIPs fijos: se cobran si van asociados

## Fuentes

Network Load Balancers User Guide (qué es, load balancers, target groups) y página oficial de precios de Elastic Load Balancing (consultadas el 28-dic-2026).
