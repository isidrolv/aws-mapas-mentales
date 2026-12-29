# Amazon GuardDuty

> Ancla mental: el vigilante que detecta amenazas en tus logs

![Mapa mental de Amazon GuardDuty](../mapas/amazon-guardduty.png)

[Abrir el mapa interactivo (HTML)](../mapas/amazon-guardduty.html){ .md-button }

## Propiedades

### Detección continua

- Vigila CloudTrail, VPC Flow Logs y DNS
- Threat intelligence y modelos de ML
- La fuente base se activa sola al habilitarlo

### Planes de protección

- S3, EKS, RDS, Lambda y runtime
- Malware en EBS, S3 y backups
- AI Protection para Bedrock y SageMaker

### Hallazgos

- Genera findings con el recurso afectado
- Extended Threat Detection: ataques multietapa
- Avisos casi en tiempo real con EventBridge

### Organización

- Multicuenta con AWS Organizations
- Integración con Security Hub y Detective
- Findings de muestra para practicar

## Ventajas

### Sin fricción

- Detección base sin agentes
- Prueba gratis de 30 días por cuenta y región

### Cobertura amplia

- Credenciales, criptominería y exfiltración
- De red a SO, contenedores e IA

### Coste controlado

- Pago por volumen analizado, con tramos
- Con agente runtime, VPC Flow Logs gratis
- Consola muestra el gasto estimado

## Desventajas

### Costes variables

- CloudTrail: $4 por millón de eventos
- Flow Logs y DNS: $1 por GB inicial
- Cada plan suma su propio cargo

### Alcance

- Genera hallazgos; no los remedia por ti
- Volúmenes EBS de más de 2 TB no se escanean
- Algunas funciones varían por región

### Operación

- Runtime Monitoring requiere agente
- El escaneo on-demand no tiene prueba gratis
- Snapshots EBS se facturan aparte

## Fuentes

Amazon GuardDuty User Guide (qué es, fuentes de datos, planes de protección) y página oficial de precios de GuardDuty, consultados el 28-dic-2026.
