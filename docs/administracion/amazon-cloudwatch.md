# Amazon CloudWatch

> Ancla mental: el pulso completo de tus métricas, logs y alarmas

![Mapa mental de Amazon CloudWatch](../mapas/amazon-cloudwatch.png)

[Abrir el mapa interactivo (HTML)](../mapas/amazon-cloudwatch.html){ .md-button }

## Propiedades

### Métricas

- Definidas por espacio de nombres y dimensiones
- Hasta 30 dimensiones por métrica
- Cada combinación de dimensiones es una métrica
- Resolución estándar de 1 minuto; alta de 1 segundo

### Retención

- 1 minuto: 15 días; 5 minutos: 63 días
- 1 hora: conservado 455 días (15 meses)
- Datos subminuto: solo 3 horas

### Alarmas

- Por umbral, anomalías o expresiones de métricas
- Compuestas: combinan varias alarmas en una
- Acciones: SNS, Lambda y Auto Scaling

### Logs

- Log groups por aplicación, servicio o recurso
- Retención por defecto: los logs no expiran
- Consultas ad hoc en tiempo real con Insights

### Dashboards

- Globales: no pertenecen a una región concreta
- Hasta 500 widgets por dashboard

## Ventajas

### Integración

- Los servicios AWS envían sus métricas sin coste
- Métricas, logs y alarmas en un solo servicio
- Dashboards automáticos gratis por recurso

### Detección

- Alerta rápida ante desviaciones o anomalías
- Histórico de 15 meses para analizar tendencias

### Respuesta

- Notifica por email, SMS, HTTP y lanza Lambda
- Cierra el bucle: de la alerta a la acción

## Desventajas

### Coste

- Métrica custom: $0,30 al mes en el primer tramo
- Logs: $0,50 por GB ingerido en clase estándar
- Alarma estándar: $0,10 por métrica alarma al mes

### Cardinalidad

- Más dimensiones, más métricas: se paga cada una
- GetMetricData se cobra siempre, sin free tier

### Retención

- Los datos viejos solo se leen a mayor resolución
- Si no pones retención, el almacenamiento crece sin límite

### Dashboards

- Desde el cuarto dashboard se paga $3 al mes
- Cada llamada a GetMetricWidgetImage tiene coste

## Fuentes

Amazon CloudWatch User Guide (conceptos de métricas, retención de datos, límites de alarmas, dashboards y CloudWatch Logs) y página de precios de Amazon CloudWatch (consultadas el 28-dic-2026).
