# AWS Security Hub

> Ancla mental: un solo panel para tu postura de seguridad

![Mapa mental de AWS Security Hub](../mapas/aws-security-hub.png)

[Abrir el mapa interactivo (HTML)](../mapas/aws-security-hub.html){ .md-button }

## Propiedades

### Postura y cumplimiento

- Comprueba controles de seguridad automáticamente
- Estándares FSBP, CIS, PCI DSS y NIST
- Puntuación y recursos que requieren atención

### Agregación

- Hallazgos de GuardDuty, Inspector y Macie
- También de productos de terceros
- Formato estándar ASFF

### Automatización

- Reglas para actualizar o suprimir hallazgos
- Respuestas automáticas con EventBridge
- Acciones personalizadas de remediación

### Organización

- Vista consolidada multicuenta
- Agregación entre regiones
- Consola unificada e integraciones sin coste

## Ventajas

### Un solo cristal

- Prioriza lo importante entre fuentes
- Menos esfuerzo de recolección

### Cumplimiento continuo

- Chequeos automáticos y puntuación
- 30 días de prueba gratis

### Precio simple

- Consola y agregación sin coste
- Essentials: precio por recurso monitorizado
- Sin compromisos iniciales

## Desventajas

### Costes

- Essentials: $3,75 por unidad de recurso/mes
- Lambda 1/12, ECR 1/18 e IAM 1/125 de unidad
- Threat analytics y Extended se cobran aparte

### Requisitos

- La mayoría de controles exigen AWS Config
- CIS completo requiere todas las regiones
- Solo hallazgos posteriores a activarlo

### Alcance

- Extended requiere el plan Essentials
- Add-ons fuera de la prueba Essentials
- Hallazgos solo de tu región de activación

## Fuentes

AWS Security Hub CSPM User Guide (introducción, beneficios, AWS Config) y página oficial de precios de AWS Security Hub, consultados el 28-dic-2026.
