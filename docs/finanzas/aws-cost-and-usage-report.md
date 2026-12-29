# AWS Cost and Usage Report

> Ancla mental: el libro mayor de tu factura, línea a línea

![Mapa mental de AWS Cost and Usage Report](../mapas/aws-cost-and-usage-report.png)

[Abrir el mapa interactivo (HTML)](../mapas/aws-cost-and-usage-report.html){ .md-button }

## Propiedades

### Formato

- El set de datos de coste más completo
- CSV o Parquet en tu propio bucket de S3
- Incluye un archivo de manifiesto
- Líneas por producto, uso y operación

### Detalle

- Desglose por hora, día o mes
- Hasta nivel de recurso individual
- Desglose por etiquetas que tú defines
- Reparte coste de ECS, EKS, S3 y NAT

### Entrega

- Primera entrega en hasta 24 horas
- Actualización diaria; hasta 3 al día
- Cada versión acumula el mes en curso
- Se finaliza tras la factura de cierre

## Ventajas

### Análisis

- Consúltalo con SQL usando Athena
- Cárgalo en Redshift o Quick (QuickSight)
- Ábrelo también en hojas de cálculo

### Asignación de costes

- Repasa el gasto por equipo o proyecto
- Investiga picos con detalle horario
- Base para cuadros de mando de FinOps

### Adecuación

- El bucket y los datos siguen siendo tuyos
- Versiona o sobrescribe, tú eliges
- Crea informes también por API

## Desventajas

### Volumen

- Un informe puede pasar de 1 millón de filas
- Puede pesar más de un gigabyte
- Si es enorme, se parte en varios archivos

### Cadencia

- Son estimaciones hasta el fin de mes
- Tras finalizar admite créditos y abonos
- Cada servicio reporta a horas distintas

### Requisitos

- Necesitas un bucket S3 propio
- Athena requiere configurar la tabla

## Fuentes

AWS Cost and Usage Reports User Guide (What are AWS Cost and Usage Reports), páginas AWS Cost and Usage Reports Features y FAQs, y Well-Architected Cost Optimization Pillar de AWS (consultadas el 28-dic-2026).
