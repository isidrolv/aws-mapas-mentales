# AWS License Manager

> Ancla mental: controla el uso de licencias en varias cuentas

![Mapa mental de AWS License Manager](../mapas/aws-license-manager.png)

[Abrir el mapa interactivo (HTML)](../mapas/aws-license-manager.html){ .md-button }

## Propiedades

### Inventario de licencias

- Centraliza el seguimiento de licencias de software
- Muestra uso entre cuentas y regiones
- Admite licencias propias mediante BYOL

### Reglas de consumo

- Permite definir límites estrictos o flexibles
- Puede medir vCPU, núcleos, sockets o equipos
- El panel ayuda a preparar auditorías

### Licencias distribuidas

- Los fabricantes pueden distribuir derechos de uso
- Los derechos pueden compartirse con cuentas
- Registra el uso y la hora de cada préstamo

### Servicios integrados

- Se integra con EC2 y AWS Organizations
- Systems Manager amplía el inventario a servidores locales
- Marketplace puede crear licencias de vendedores

## Ventajas

### Control centralizado

- Facilita revisar el uso en varias cuentas
- Las reglas ayudan a evitar exceso de consumo

### Uso de licencias

- BYOL permite reutilizar licencias existentes
- Compara el uso con los derechos distribuidos

### Datos para auditoría

- El panel mantiene visible el consumo
- Los eventos y métricas facilitan el seguimiento

## Desventajas

### Condiciones legales

- Debes conocer los términos de cada fabricante
- El inventario no reemplaza una revisión legal

### Configuración previa

- Las reglas y límites deben definirse correctamente
- El inventario local requiere integración adecuada

### Dependencias de uso

- La visibilidad depende de recursos compatibles
- Cada cuenta consumidora necesita permisos

## Fuentes

Fuente: AWS License Manager User Guide, https://docs.aws.amazon.com/license-manager/latest/userguide/license-manager.html (29-dic-2026).
