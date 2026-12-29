# AWS Systems Manager

> Ancla mental: opera tus nodos sin SSH ni bastiones

![Mapa mental de AWS Systems Manager](../mapas/aws-systems-manager.png)

[Abrir el mapa interactivo (HTML)](../mapas/aws-systems-manager.html){ .md-button }

## Propiedades

### Gestión de nodos

- Nodos en AWS, on-prem y multicloud
- Requieren SSM Agent y ser managed nodes
- Vista central por cuenta, región y SO

### Acceso seguro

- Session Manager sin puertos abiertos
- Sin bastiones, SSH ni PowerShell remoto
- Acceso just-in-time bajo petición

### Automatización

- Run Command y Automation runbooks
- Patch Manager para parches a escala
- Diagnóstico de nodos no gestionados

### Herramientas

- Parameter Store guarda configuración
- Inventory, State Manager y Fleet Manager
- OpsCenter para OpsItems e incidencias

## Ventajas

### Seguridad

- Cero puertos de entrada abiertos
- Menos privilegios permanentes (JIT)

### Eficiencia

- Tareas comunes a miles de nodos
- Consola unificada con diagnósticos

### Precio

- Run Command y Session Manager gratis en EC2
- Parameter Store estándar gratis
- Sin mínimos ni compromisos

## Desventajas

### Costes por función

- Automation: $0,002 por paso
- Parámetros avanzados: $0,05/mes cada uno
- OpsCenter: $2,97 por 1.000 OpsItems

### Híbrido y multicloud

- Session Manager: $0,05 por sesión
- Run Command: $0,002 por invocación
- JIT node access: $0,0137 por nodo/hora

### Operación

- Sin SSM Agent no hay gestión
- Pasos executeScript se cobran por segundo
- Incident y Change Manager cerrados a nuevos

## Fuentes

AWS Systems Manager User Guide (qué es, consola unificada, herramientas) y página oficial de precios de Systems Manager, consultados el 28-dic-2026.
