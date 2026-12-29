# AWS Control Tower

> Ancla mental: landing zone gobernada en menos de una hora

![Mapa mental de AWS Control Tower](../mapas/aws-control-tower.png)

[Abrir el mapa interactivo (HTML)](../mapas/aws-control-tower.html){ .md-button }

## Propiedades

### Landing zone

- Multi-cuenta con buenas prácticas
- Orquesta Organizations, Service Catalog e Identity Center
- Lista en menos de una hora

### Controles

- Preventivos, detectivos y proactivos
- Obligatorios, recomendados y electivos
- Evita el drift de las mejores prácticas

### Account Factory

- Cuentas nuevas con plantillas aprobadas
- Aprovisionamiento y enrolamiento automático
- Basada en productos de Service Catalog

### Supervisión

- Dashboard de cuentas y controles
- Recursos no conformes por cuenta y OU
- Preventivos como SCP y detectivos como Config

## Ventajas

### Rapidez gobernada

- Cuentas nuevas en minutos, conformes
- Estándares corporativos desde el inicio

### Gobierno continuo

- SCPs y Config ya configurados
- Alerta de desviaciones y no conformidad

### Precio

- Control Tower no cuesta extra
- Organizations e Identity Center gratis

## Desventajas

### Costes indirectos

- Pagas Config, CloudTrail, S3 y SNS
- Config: $0,003 por configuration item
- CloudTrail: $2 por 100.000 eventos

### Cargas efímeras

- Spot y Auto Scaling inflan Config
- Cada creación y borrado graba un CI

### Alcance

- Más útil con varias cuentas
- Detective controls en regiones soportadas
- NAT Gateway se factura si lo activas

## Fuentes

AWS Control Tower User Guide (qué es, características) y página oficial de precios de AWS Control Tower, consultados el 28-dic-2026.
