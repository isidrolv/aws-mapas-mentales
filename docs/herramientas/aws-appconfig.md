# AWS AppConfig

> Ancla mental: cambia el comportamiento sin redesplegar código

![Mapa mental de AWS AppConfig](../mapas/aws-appconfig.png)

[Abrir el mapa interactivo (HTML)](../mapas/aws-appconfig.html){ .md-button }

## Propiedades

### Qué es

- Cambia el comportamiento de apps sin redeploy
- Funcionalidad de AWS Systems Manager
- Bandera de función, config libre y ajustes de IA

### Perfiles

- Banderas para lanzar funciones a ciertos usuarios
- Config libre: cualquier formato que elijas
- Config para modelos y prompts de IA

### Fuentes

- Config en Parameter Store, Secrets o S3
- Almacén propio de AppConfig disponible

### Despliegue

- Estrategias de despliegue gradual en el tiempo
- Validadores de sintaxis y semántica opcionales
- Validación fallida: despliegue se revierte

### Recuperación

- Agente local expone un endpoint con caché
- Sin agente: llama a la API de AppConfigData
- Cada recuperación de config es un evento medido

## Ventajas

### Seguridad

- Rollback automático si salta una alarma
- Monitorea con CloudWatch, Datadog o New Relic
- Auditable con CloudTrail y cifrado con KMS
- Control de acceso fino con políticas IAM

### Velocidad

- Activa o apaga funciones sin tocar código
- Sin rollbacks de despliegue para revertir
- Menos ramas largas: desarrollo trunk-based

### Experimentación

- Pruebas A/B con tráfico de producción
- Expón la función poco a poco y mide el impacto
- Funciona en EC2, Lambda, ECS y EKS

## Desventajas

### Coste

- Pagas por cada recuperación de configuración
- Usa el agente para no pagar de más en retrieval

### Modelo

- Apps, entornos, perfiles y despliegues que aprender
- Los validadores son opcionales: configúralos
- El agente es otro componente que mantener

### Riesgo

- Sin alarmas configuradas no hay rollback auto
- El despliegue gradual toma tiempo en completarse

## Fuentes

AWS AppConfig User Guide (What is AWS AppConfig?, funcionamiento, beneficios, experimentación y precios) y AWS General Reference (AppConfig, endpoints y cuotas) (consultadas el 29-dic-2026).
