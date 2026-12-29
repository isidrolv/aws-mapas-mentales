# AWS WAF vs. AWS Shield

> Ancla mental: WAF filtra solicitudes; Shield protege contra DDoS

![Mapa mental de AWS WAF vs. AWS Shield](../mapas/aws-waf-vs-shield.png)

[Abrir el mapa interactivo (HTML)](../mapas/aws-waf-vs-shield.html){ .md-button }

## Propiedades

### AWS WAF

- Inspecciona solicitudes HTTP y HTTPS
- Bloquea inyección SQL y XSS mediante reglas
- Se asocia a CloudFront, ALB y API Gateway
- Reglas reutilizables en varias aplicaciones

### Shield Standard

- Protege contra DDoS de capas 3 y 4
- Automático y sin coste adicional
- Mitiga SYN floods y reflexión UDP

### Shield Advanced

- Amplía la protección DDoS a capa 7
- Protege EC2, ELB, CloudFront, Route 53 y Global Accelerator
- Mitigación automática de capa 7 con WAF

### Cómo se combinan

- WAF filtra solicitudes; Shield absorbe DDoS
- Advanced incluye WAF estándar en lo protegido
- AWS recomienda usar ambos contra DDoS

## Ventajas

### Reglas flexibles

- Filtra por IP, país, cabeceras y regex
- Reglas gestionadas de AWS y Marketplace
- Reglas por tasa frenan ráfagas por IP

### Respuesta DDoS

- Standard: protección desde el primer día
- Advanced: equipo SRT disponible 24/7
- Advanced: créditos por picos de coste DDoS

### Visibilidad

- WAF: métricas en tiempo real y muestras
- Advanced: métricas e informes de ataques

### Pruebas y bots

- Modo Count prueba reglas sin bloquear
- CAPTCHA y Challenge reducen bots

## Desventajas

### Costes

- WAF: $0,60 por millón de solicitudes
- Advanced: $3.000/mes y compromiso anual
- Bot Control y Fraud Control cuestan aparte
- WAF cambia de tarifas el 1-feb-2027

### Alcance

- Standard no mitiga DDoS de capa 7
- WAF solo inspecciona tráfico HTTP y HTTPS
- Advanced cubre solo recursos elegibles de AWS

### Cuotas de WAF

- Máximo 5.000 WCU por web ACL
- Cuerpo: 8-16 KB por defecto, hasta 64 KB
- Hasta 10 reglas por tasa por web ACL

### Requisitos de Advanced

- Exige soporte Business o Enterprise
- Renovación anual automática

## Fuentes

guía de AWS WAF y AWS Shield (qué es WAF, capítulo Shield, capacidades de Shield Advanced, cuotas de WAF) y precios oficiales de AWS WAF y AWS Shield, consultados el 28-dic-2026.
