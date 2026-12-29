# AWS Billing Conductor

> Ancla mental: factura a medida sin tocar la real

![Mapa mental de AWS Billing Conductor](../mapas/aws-billing-conductor.png)

[Abrir el mapa interactivo (HTML)](../mapas/aws-billing-conductor.html){ .md-button }

## Propiedades

### Qué es

- Facturación personalizada (pro forma)
- Para partners y chargeback interno
- Crea una segunda versión de tus costes

### Piezas

- Grupos de facturación de cuentas
- Planes y reglas de precios
- Líneas propias: cargos y abonos
- Marcados y descuentos globales o concretos

### Costes pro forma

- No cambia la factura real de AWS
- Se consultan con billing views
- Viven aparte del coste facturable
- Cuadran al emitirse la factura final

### Estado 2026

- Servicio activo, sin aviso de cierre
- Nuevas funciones lanzadas en 2026
- Origen para billing views personalizadas

## Ventajas

### Chargeback

- Reparte costes por equipo, filial o cliente
- Muestra a cada cliente su tarifa acordada
- Presupuestos sobre coste pro forma

### Análisis

- Margen: tarifa aplicada contra real
- Se analiza en Cost Explorer y el CUR
- Informes de cobertura de RI y SP

### Operación

- Grupos automáticos para cuentas indirectas
- Avisos por email si cambia la configuración
- Notificaciones con EventBridge

## Desventajas

### Dos realidades

- El pro forma difiere de la factura real
- Las cuentas del grupo solo ven pro forma

### Complejidad

- Planes, reglas y líneas que configurar
- Hay que vigilar altas y bajas de cuentas
- Tiene cuotas y restricciones propias

### Coste extra

- Los grupos estándar se cobran por cuenta
- Plan propio de transfer: 50 USD/organización
- La prueba gratis acabó el 31-may-2026

## Fuentes

AWS Billing Conductor User Guide (What is AWS Billing Conductor; Document history), AWS Billing Conductor API Reference, página AWS Billing Conductor Pricing y avisos What's new de AWS (consultadas el 28-dic-2026).
