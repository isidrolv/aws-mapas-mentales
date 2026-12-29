# Amazon Route 53

> Ancla mental: DNS con políticas de enrutado y health checks

![Mapa mental de Amazon Route 53](../mapas/amazon-route-53.png)

[Abrir el mapa interactivo (HTML)](../mapas/amazon-route-53.html){ .md-button }

## Propiedades

### Tres funciones

- Registro de dominios, DNS y health checks
- Zonas públicas (internet) y privadas (VPC)
- Alias a recursos AWS sin coste de consulta

### Políticas de enrutado

- Simple, ponderada y por latencia
- Failover activo-pasivo y geolocalización
- Multivalor: hasta 8 registros sanos al azar

### Health checks

- Comprueban disponibilidad y notifican
- Desvían tráfico de recursos no sanos
- Hasta 50 de endpoints AWS gratis

### Extras de DNS

- DNSSEC sin cargo; la clave KMS se paga
- Resolver híbrido con endpoints inbound/outbound
- DNS Firewall filtra consultas salientes

## Ventajas

### Disponibilidad

- DNS escalable y de alta disponibilidad
- Failover automático si un recurso falla

### Flexibilidad

- Ponderadas para blue/green y pruebas
- Latencia y geo para despliegues multirregión
- Zonas privadas para nombres internos

### Coste predecible

- Pago por uso, sin cuotas iniciales
- Zona estándar: $0,50 al mes
- Consultas en zonas privadas gratis

## Desventajas

### Costes variables

- Consultas estándar: $0,40 por millón
- Latencia $0,60 y geo $0,70 por millón
- Traffic Flow: $50/mes por policy record

### Extras de pago

- Zona avanzada suma $5/mes por zona
- Logs de consultas pagan CloudWatch
- Dominios: precio anual según TLD

### Límites

- 10.000 registros incluidos por zona
- 20 dominios por cuenta por defecto
- Más de 200 health checks: contactar con AWS

## Fuentes

Amazon Route 53 Developer Guide (qué es Route 53, políticas de enrutado) y página oficial de precios de Route 53, consultados el 28-dic-2026.
