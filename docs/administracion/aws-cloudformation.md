# AWS CloudFormation

> Ancla mental: tu infraestructura descrita como un plan versionable

![Mapa mental de AWS CloudFormation](../mapas/aws-cloudformation.png)

[Abrir el mapa interactivo (HTML)](../mapas/aws-cloudformation.html){ .md-button }

## Propiedades

### Plantillas

- JSON o YAML que describe todos los recursos
- Máximo 500 recursos por plantilla
- La plantilla de más de 50 KiB va en un bucket S3

### Stacks

- Un stack es un grupo de recursos gestionados a la vez
- Al fallar, el stack se revierte por rollback
- Los StackSets replican el stack entre cuentas y regiones

### Change sets

- Previsualiza cambios y borrados antes de aplicarlos
- Solo se aplican cuando tú decides ejecutarlo

### Drift

- Detecta desviaciones entre el estado real y la plantilla
- Los estados posibles: IN\_SYNC, DRIFTED o NOT\_CHECKED

### Coste

- El servicio es gratis; pagas los recursos que crea
- Recursos de terceros: $0,0009 por operación handler

## Ventajas

### Seguridad

- Cambia tu infraestructura sin tocarla a mano
- El change set muestra el impacto antes de tocar nada

### Consistencia

- Entornos idénticos: desarrollo, staging y producción
- La plantilla es el único registro de la infraestructura

### Recuperación

- Los rollback triggers vigilan alarmas durante el cambio
- Puedes reanudar un rollback a medias sin perder cambios

### Gobernanza

- La infraestructura queda versionada y auditable
- Los hooks validan y transforman recursos al deployar

## Desventajas

### Límites

- 500 recursos por plantilla: exige plantillas anidadas
- Los templates grandes requieren S3 como repositorio

### Complejidad

- Aprender la sintaxis y los recursos lleva tiempo
- Cada tipo de recurso tiene reglas propias de update

### Riesgos

- Un borrado de stack elimina sus recursos de verdad
- Sin protección, un borrado accidental no tiene vuelta

### Drift

- El drift se revierte al desplegar: puede borrar hotfixes
- No soporta drift en recursos que no lo implementen

## Fuentes

AWS CloudFormation User Guide (cuotas del servicio, change sets, detección de drift y rollback triggers) y página de precios de AWS CloudFormation (consultadas el 28-dic-2026).
