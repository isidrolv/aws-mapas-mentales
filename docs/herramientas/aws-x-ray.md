# AWS X-Ray

> Ancla mental: radiografía de cada petición para ver dónde falla

![Mapa mental de AWS X-Ray](../mapas/aws-x-ray.png)

[Abrir el mapa interactivo (HTML)](../mapas/aws-x-ray.html){ .md-button }

## Propiedades

### Núcleo

- Recoge datos de las peticiones que sirves
- Traza peticiones, respuestas y llamadas externas
- Ve llamadas a servicios AWS, BDs y APIs web

### Segmentos

- Cada traza se compone de segmentos JSON
- Metadata sobre cada petición registrada

### Instrumentación

- SDKs, agentes y daemon para instrumentar
- Muchos casos se resuelven con configuración
- El daemon (UDP) sube segmentos por lotes

### Integración

- Lambda envía trazas y corre el daemon por ti
- Incluido en Beanstalk y Lambda

### Mapa

- Trace map: cliente, front y backend
- Detecta cuellos de botella y picos de latencia

## Ventajas

### Diagnóstico

- Ve errores y rendimiento en detalle
- Filtra y analiza sin logs manuales

### Servicios integrados

- Servicios AWS ya integrados con X-Ray
- Cabeceras de tracing entran solas

### Visibilidad

- Sigue la petición entre microservicios
- Detalle de downstream: BDs y APIs
- Sin depender solo de métricas de host

## Desventajas

### Instrumentación

- Hay que instrumentar tu aplicación
- Apps sin instrumentar no aparecen

### Operación

- El daemon es una pieza más que operar
- Tráfico UDP en tu red: planifícalo

### Aprendizaje

- Conceptos de traza y segmento al principio
- Hay que leer bien el mapa de servicio

## Fuentes

AWS X-Ray Developer Guide (qué es, instrumentación y mapa de trazas), consultada el 29-dic-2026.
