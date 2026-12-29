# AWS Step Functions

> Ancla mental: flujos visuales con máquinas de estados, sin pegar código

![Mapa mental de AWS Step Functions](../mapas/aws-step-functions.png)

[Abrir el mapa interactivo (HTML)](../mapas/aws-step-functions.html){ .md-button }

## Propiedades

### Núcleo

- Workflows: máquinas de estados paso a paso
- Cada estado es una tarea de un servicio AWS
- Las ejecuciones son instancias del flujo

### Dos tipos

- Standard: hasta 1 año, auditable, exactly-once
- Express: hasta 5 min, at-least-once
- Express: 100.000 ejecuciones por segundo
- Standard: se paga por transición de estado

### Integraciones

- SDK: llama a más de 400 servicios AWS
- Optimizadas: Lambda, Glue, Batch, ECS...
- Patrones: respuesta, job (.sync) y callback

### Consola

- Visualiza, edita y depura el flujo
- Historial de ejecución paso a paso (Standard)

## Ventajas

### Menos código

- Orquesta sin escribir lógica de pegamento
- Retry y Catch: errores gestionados en el flujo

### Patrones

- Choice: decide según los datos de entrada
- Human-in-the-loop con task token (callback)
- Parallel: procesa a la vez por ramas
- Map: itera un dataset en paralelo

### Casos

- Pipelines de ETL con Glue y de ML
- Procesos largos con aprobaciones humanas

## Desventajas

### Coste

- Standard cobra por transición de estado
- Express cobra por número y duración

### Límites

- Express: solo patrón Request Response
- Express: historial a CloudWatch, no en consola

### Diseño

- Flujos complejos: la definición crece mucho
- Debug fino exige leer la definición JSON

## Fuentes

AWS Step Functions Developer Guide (qué es, tipos de flujo e integraciones), consultada el 29-dic-2026.
