# AWS Compute Optimizer

> Ancla mental: recomienda el tamaño adecuado según el uso

![Mapa mental de AWS Compute Optimizer](../mapas/aws-compute-optimizer.png)

[Abrir el mapa interactivo (HTML)](../mapas/aws-compute-optimizer.html){ .md-button }

## Propiedades

### Análisis de recursos

- Analiza configuración y métricas de utilización
- Sugiere tamaños o cambios de recursos
- También identifica recursos inactivos

### Recursos compatibles

- Evalúa instancias EC2 y volúmenes EBS
- También admite Lambda y ECS en Fargate
- Incluye otros recursos compatibles como RDS

### Datos y métricas

- Usa métricas de CloudWatch para su análisis
- El periodo predeterminado es de 14 días
- Las métricas mejoradas amplían el periodo a 93 días

### Presentación de hallazgos

- Muestra gráficos de uso reciente y estimado
- Permite comparar varias recomendaciones
- Los resultados se pueden exportar

## Ventajas

### Optimización de coste

- Ayuda a detectar capacidad sobredimensionada
- Puede señalar recursos que ya no se usan

### Análisis centralizado

- Puede reunir hallazgos de varias regiones
- Admite visibilidad entre cuentas de una organización

### Coste predeterminado

- El análisis de métricas por defecto no añade coste
- No requiere programar para usar la consola

## Desventajas

### Activación previa

- No analiza recursos hasta que lo actives
- Necesita suficientes métricas para recomendar

### Funciones de pago

- El historial ampliado de métricas tiene coste
- Las métricas externas requieren configuración

### Decisión final

- Una recomendación debe revisarse antes de aplicarla
- Solo analiza los tipos de recurso compatibles

## Fuentes

Fuente: AWS Compute Optimizer User Guide, https://docs.aws.amazon.com/compute-optimizer/latest/ug/what-is-compute-optimizer.html (29-dic-2026).
