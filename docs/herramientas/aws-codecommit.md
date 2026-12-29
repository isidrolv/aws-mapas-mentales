# AWS CodeCommit

> Ancla mental: repos Git privados y gestionados por AWS

![Mapa mental de AWS CodeCommit](../mapas/aws-codecommit.png)

[Abrir el mapa interactivo (HTML)](../mapas/aws-codecommit.html){ .md-button }

## Propiedades

### Núcleo

- Control de versiones que aloja repos Git privados
- Sin gestionar tu propio servidor de Git
- Funciona con Git, la CLI de AWS y consola

### Contenido

- Guarda código, documentos y binarios
- Sin límite de tamaño de repo o tipo de fichero
- Cifrado en reposo y en tránsito

### Colaboración

- Pull requests con revisión y comentarios
- Notificaciones automáticas por correo

### Integración

- Integrado con IAM y otros servicios AWS
- Migra desde cualquier repo Git-based

### Estado del servicio

- Cerrado a nuevos clientes el 25-jul-2024
- Reabierto a nuevos clientes el 25-nov-2025
- Disponible en 29 regiones

## Ventajas

### Gestión

- Alta disponibilidad y durabilidad sin hardware
- Nada que instalar, configurar ni actualizar

### Escala

- Repos con muchos ficheros o ramas, sin problema
- Escala con tus proyectos de versionado

### Coste

- Free tier indefinido: no caduca al año
- Cerca de tus recursos de producción en AWS

## Desventajas

### Archivos y datos

- Ficheros grandes que cambian mucho: mejor S3
- Como base de datos: mejor DynamoDB

### Auditoría y copias

- Trazas de auditoría: mejor CloudTrail o S3
- Copias de seguridad: Git no fue diseñado para eso

### Histórico

- Un cierre de 16 meses a nuevos clientes
- El aviso de 2024 hablaba de 'sin nuevas funciones'

## Fuentes

AWS CodeCommit User Guide (qué es y casos de uso), historial de documentación y blog oficial de AWS sobre su disponibilidad a nuevos clientes, consultadas el 29-dic-2026.
