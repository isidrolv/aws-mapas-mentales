# Amazon QuickSight

> Ancla mental: BI de AWS con dashboards y SPICE

![Mapa mental de Amazon QuickSight](../mapas/amazon-quicksight.png)

[Abrir el mapa interactivo (HTML)](../mapas/amazon-quicksight.html){ .md-button }

## Propiedades

### Servicio

- Servicio de BI: visualización y análisis de datos
- Crea dashboards, análisis y conjuntos de datos
- Se incrusta en aplicaciones propias

### SPICE

- SPICE: motor de cálculo en memoria
- Cada dataset usa SPICE o consulta directa
- Capacidad SPICE por cuenta y por región
- En Enterprise, SPICE cifra los datos en reposo

### Estado del servicio

- Evolucionó a AWS Quick (anuncio de oct-2025)
- QuickSight sigue como Quick Sight, una función
- APIs y SDKs existentes siguen funcionando igual

### Precio

- Suscripción mensual por usuario
- Reader 3 USD, Reader Pro 20, Author Pro 40
- El precio de Author Pro bajó de 50 a 40 USD

## Ventajas

### Velocidad

- SPICE acelera consultas y cálculos complejos
- Datos en SPICE se reutilizan sin coste extra

### Continuidad

- Dashboards, datasets y permisos sin cambios
- Sin migración de datos para adoptar Quick
- Certificaciones SOC, ISO, GDPR y FedRAMP vigentes

### Adopción

- Preguntas en lenguaje natural sobre tus datos
- BI al alcance de toda la organización
- Consola web sin infraestructura que mantener

## Desventajas

### Marca en transición

- El nombre cambió: hoy es AWS Quick, no QuickSight
- La guía CLF-C02 actual lista Amazon Quick
- Novedades de Quick solo en algunas regiones al inicio

### Coste

- Se paga por usuario, no por uso de cómputo
- Capacidad SPICE extra se compra aparte

### Datos

- SPICE no es en vivo: hay que refrescarlo
- Fuera de tu región no hay SPICE asignado

## Fuentes

documentación de AWS Quick/QuickSight (What is AWS Quick; SPICE) y anuncio oficial del blog de BI de AWS: AWS Quick Sight evolves to AWS Quick, 9-oct-2025 (consultadas el 28-dic-2026).
