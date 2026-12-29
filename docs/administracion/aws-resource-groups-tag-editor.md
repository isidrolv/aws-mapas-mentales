# AWS Resource Groups y Tag Editor

> Ancla mental: organiza recursos y edita etiquetas en conjunto

![Mapa mental de AWS Resource Groups y Tag Editor](../mapas/aws-resource-groups-tag-editor.png)

[Abrir el mapa interactivo (HTML)](../mapas/aws-resource-groups-tag-editor.html){ .md-button }

## Propiedades

### Grupos de recursos

- Un grupo reúne recursos de una misma región
- La pertenencia se define mediante una consulta
- Permite gestionar recursos relacionados juntos

### Criterios de agrupación

- Una consulta puede usar etiquetas y tipos
- Otra puede usar recursos de un stack CloudFormation
- Los grupos de una región pueden anidarse

### Etiquetas de recursos

- Las etiquetas usan pares de clave y valor
- Sirven para identificar y clasificar recursos
- Varias etiquetas se combinan con la condición AND

### Editor de etiquetas

- Tag Editor busca en una o varias regiones
- Añade, modifica o quita etiquetas en lote
- Puede buscar recursos sin etiquetas

## Ventajas

### Vista organizada

- Reúne recursos de una aplicación en una página
- Distingue entornos de desarrollo y producción

### Operación conjunta

- Agrupa recursos para aplicar tareas comunes
- Evita revisar cada servicio por separado

### Gestión de etiquetas

- Permite editar varios recursos seleccionados
- Una búsqueda puede filtrar por claves y valores

## Desventajas

### Datos sensibles

- AWS recomienda no guardar datos privados en etiquetas
- Las etiquetas son visibles para fines administrativos

### Cobertura de tipos

- No todos los recursos admiten Tag Editor
- La disponibilidad puede variar según la región

### Grupos dinámicos

- Un grupo puede incorporar tipos nuevos con el tiempo
- Una acción masiva podría afectar recursos inesperados

## Fuentes

Fuente: AWS Resource Groups User Guide, https://docs.aws.amazon.com/ARG/latest/userguide/resource-groups.html (29-dic-2026).
