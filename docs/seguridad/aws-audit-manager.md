# AWS Audit Manager

> Ancla mental: la evidencia de auditoría se recoge y unifica sola

![Mapa mental de AWS Audit Manager](../mapas/aws-audit-manager.png)

[Abrir el mapa interactivo (HTML)](../mapas/aws-audit-manager.html){ .md-button }

## Propiedades

### Frameworks

- Estándar: predefinidos para normas como PCI DSS o HIPAA
- Personalizados: defines tus propios controles y grupos
- Hasta 100 frameworks personalizados por cuenta

### Controles

- Cada control define qué evidencia debe reunir
- Automáticos recogen evidencia sin intervención
- Manuales: subes archivos o respuestas de texto

### Evidencia

- Automática: checks, actividad y snapshots de recursos
- CloudTrail: actividad del usuario de forma continua
- Config: snapshots de API diaria, semanal o mensual

### Flujo

- La recogida de evidencia dura mientras esté activa
- Los informes enlazan a carpetas de evidencia

## Ventajas

### Automatización

- Sin trabajo manual: la evidencia llega sola
- Unifica la evidencia para varios marcos a la vez
- AWS actualiza las fuentes de datos de los common controls

### Coste

- Free tier: 35.000 evaluaciones de recurso al mes
- Cada evaluación de recurso cuesta $1,25 por mil

### Auditoría

- El auditor recibe evidencia ya convertida y ordenada
- Prepara la defensa ante normativas como SOC 2

## Desventajas

### Disponibilidad

- Cerrado a clientes nuevos desde el 30-abr-2026
- Solo cuentas existentes pueden seguir usándolo

### Límites

- Máximo 100 evaluaciones activas por cuenta
- Máximo 500 controles personalizados por cuenta
- Cada archivo manual no puede superar 100 MB

### Coste

- Cada recurso evaluado se paga: crece con el volumen
- Activar Config o Security Hub suma su propio coste

### Naturaleza

- Recopila evidencia; no certifica la conformidad
- Es regional: no reúne evidencia de varias regiones

## Fuentes

AWS Audit Manager User Guide (conceptos, frecuencia de recolección de evidencia, cuotas y cambio de disponibilidad) y página de precios de AWS Audit Manager (consultadas el 28-dic-2026).
