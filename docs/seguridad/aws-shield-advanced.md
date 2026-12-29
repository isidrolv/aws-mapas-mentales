# AWS Shield Advanced

> Ancla mental: DDoS capas 3-7 con el equipo SRT de AWS

![Mapa mental de AWS Shield Advanced](../mapas/aws-shield-advanced.png)

[Abrir el mapa interactivo (HTML)](../mapas/aws-shield-advanced.html){ .md-button }

## Propiedades

### Protección ampliada

- DDoS en capas 3, 4 y 7
- Protege EC2, ELB, CloudFront y Route 53
- También Global Accelerator estándar

### Mitigación automática

- Reglas WAF automáticas ante ataques L7
- Su grupo de reglas usa 150 WCU
- Puedes contar o bloquear solicitudes

### Detección y visibilidad

- Health checks de Route 53 orientan la detección
- Métricas e informes de ataques en tiempo real
- Grupos de protección por aplicación

### Suscripción

- $3.000/mes con compromiso de un año
- Renovación anual automática
- Exige soporte Business o Enterprise

## Ventajas

### Equipo experto

- SRT disponible 24/7 durante ataques
- Mitigaciones personalizadas con el SRT
- Aviso proactivo si falla tu health check

### Ahorro asociado

- WAF estándar incluido en lo protegido
- Créditos por picos de coste DDoS
- Firewall Manager sin cargo adicional

### Organización

- Una suscripción por familia de cuentas
- Para apps críticas o muy visibles
- Costes predecibles incluso bajo ataque

## Desventajas

### Coste

- Cuota mensual alta: $3.000
- Más cargos por data transfer out
- Bot/Fraud Control y WCU extra se pagan

### Compromiso

- Un año obligatorio; renovación anual
- Beneficios sujetos al año de compromiso

### Alcance

- Solo recursos elegibles de AWS
- Standard ya cubre capas 3 y 4 gratis
- WAF incluido: 1.500 WCU y 50.000M solicitudes/mes

## Fuentes

AWS WAF and Shield Developer Guide (capacidades de Shield Advanced y cuándo suscribirse) y página oficial de precios de AWS Shield, consultados el 28-dic-2026.
