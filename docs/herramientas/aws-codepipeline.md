# AWS CodePipeline

> Ancla mental: la cinta transportadora de tu CI/CD

![Mapa mental de AWS CodePipeline](../mapas/aws-codepipeline.png)

[Abrir el mapa interactivo (HTML)](../mapas/aws-codepipeline.html){ .md-button }

## Propiedades

### Estructura

- Pipeline: el flujo de lanzamiento automatizado
- Stages: bloques como build o deploy
- Acciones en serie o en paralelo por stage

### Acciones

- Tipos: source, build, test, deploy, approval
- Invoke para llamar funciones externas

### Ejecuciones

- Cada ejecución tiene su ID y estados
- Un stage procesa una ejecución a la vez
- Modos: SUPERSEDED, PARALLEL o QUEUED

### Disparadores

- Cambio de código o lanzamiento manual
- Webhooks por tags, ramas o pull requests
- CloudWatch Events con CodeCommit y S3

### Artefactos

- Los artifacts pasan de acción en acción
- Se copian al bucket de artifacts del pipeline

## Ventajas

### Control del flujo

- Desactiva transiciones para frenar etapas
- Conditions y rules como puertas de entrada

### Recuperación

- Reintenta stages fallidos o haz rollback
- La ejecución más nueva sustituye a la vieja

### Variables

- Variables por pipeline o emitidas por acciones
- Sobrescribe variables en cada ejecución

## Desventajas

### Complejidad

- Stage bloqueado mientras ejecuta
- Ejecuciones superseded no se pueden reintentar

### Mantenimiento

- Inactivo 30 días: el polling se desactiva
- Hay que migrar de polling a eventos

### Aprendizaje

- Muchos conceptos: stages, rules, conditions
- Ajustar disparadores de terceros lleva tiempo

## Fuentes

AWS CodePipeline User Guide (conceptos: pipelines, etapas, acciones, ejecuciones y disparadores), consultada el 29-dic-2026.
