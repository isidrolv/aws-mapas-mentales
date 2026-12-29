# AWS Config Rules

> Ancla mental: reglas que vigilan si tus recursos cumplen lo pactado

![Mapa mental de AWS Config Rules](../mapas/aws-config-rules.png)

[Abrir el mapa interactivo (HTML)](../mapas/aws-config-rules.html){ .md-button }

## Propiedades

### Tipos

- Gestionadas: predefinidas por AWS y parametrizables
- Personalizadas: con Lambda en Java o Python, o Guard
- Organizativas: se crean solo por API o CLI, no consola

### Disparadores

- Cambio de configuración: evalúa al modificarse un recurso
- Periódicas: se ejecutan cada intervalo que elijas
- Híbridas: por cambio y también por horario

### Resultados

- Estados: COMPLIANT, NON\_COMPLIANT, ERROR o NOT\_APPLICABLE
- Proactivo: evalúa antes de desplegar, sin bloquear

### Paquetes

- Conformance pack: reglas y remediaciones en un conjunto
- Hasta 130 reglas por conformance pack

### Límites

- Máximo 1.000 reglas por Región y cuenta
- Las reglas de conformance packs cuentan en el límite
- Solo evalúa los tipos de recurso que está grabando

## Ventajas

### Detección temprana

- Detecta recursos fuera de política al cambiar
- Mantiene historial de configuración y cumplimiento

### Automatización

- Envía las evaluaciones a Security Hub CSPM
- Los conformance packs incluyen acciones de remediación

### Escala

- Las reglas organizativas cubren todas las cuentas
- Las cuentas nuevas reciben las reglas al unirse
- Catálogo de reglas gestionadas listo para usar

### Cobertura

- Comprueba requisitos de cuenta completa, no solo recursos
- El modo proactivo valida antes de crear recursos

## Desventajas

### Coste variable

- Cada elemento de configuración grabado se cobra
- Cada evaluación de regla cuesta $0,001 las primeras 100.000
- Borrar reglas genera nuevos elementos y coste

### Dependencias

- Solo evalúa lo que el grabador de configuración captura
- Las reglas no consideran SCPs ni políticas IAM
- Sin grabador, las reglas organizativas reintentan 7 horas

### Cobertura parcial

- El modo proactivo no remedía ni impide el despliegue
- Los buckets de directorio S3 quedan fuera de reglas gestionadas
- Los tipos IAM globales exigen Regiones con soporte previo

## Fuentes

AWS Config Developer Guide (evaluación con reglas, reglas gestionadas y personalizadas, reglas organizativas, conformance packs y límites) y página de precios de AWS Config (consultadas el 28-dic-2026).
