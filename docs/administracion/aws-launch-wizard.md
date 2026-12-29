# AWS Launch Wizard

> Ancla mental: despliegue guiado para aplicaciones complejas

![Mapa mental de AWS Launch Wizard](../mapas/aws-launch-wizard.png)

[Abrir el mapa interactivo (HTML)](../mapas/aws-launch-wizard.html){ .md-button }

## Propiedades

### Despliegue guiado

- Guía el dimensionamiento y la configuración
- Aprovisiona recursos AWS para una aplicación
- Parte de requisitos introducidos por el usuario

### Cargas compatibles

- Incluye despliegues de Microsoft SQL Server
- También contempla sistemas SAP basados en HANA
- Tiene una guía para Microsoft Active Directory

### Selección de recursos

- Puede recomendar instancias EC2 y volúmenes EBS
- Tiene en cuenta rendimiento y número de nodos
- Permite revisar las opciones antes de aprobar

### Estimación y plantillas

- Presenta una estimación del coste del despliegue
- Actualiza la estimación al modificar recursos
- Genera plantillas reutilizables de CloudFormation

## Ventajas

### Menos tareas manuales

- Configura los recursos seleccionados por ti
- Evita aprovisionar cada pieza por separado

### Planificación previa

- Muestra el coste estimado antes de desplegar
- Permite ajustar recursos antes de la aprobación

### Coste del asistente

- Launch Wizard no tiene cargo adicional
- Se pagan los recursos AWS que aprovisiona

## Desventajas

### Alcance del servicio

- Se orienta a soluciones compatibles específicas
- Hay que proporcionar requisitos de la carga

### Recursos facturables

- Las instancias y volúmenes desplegados tienen coste
- Una estimación no sustituye la factura real

### Operación posterior

- Los controladores AD autogestionados requieren mantenimiento
- Las plantillas pueden necesitar adaptación posterior

## Fuentes

Fuente: AWS Overview, https://docs.aws.amazon.com/whitepapers/latest/aws-overview/management-governance.html (29-dic-2026).
