# AWS IoT Greengrass

> Ancla mental: procesa datos cerca del dispositivo, en el borde

![Mapa mental de AWS IoT Greengrass](../mapas/aws-iot-greengrass.png)

[Abrir el mapa interactivo (HTML)](../mapas/aws-iot-greengrass.html){ .md-button }

## Propiedades

### Aplicaciones edge

- Runtime abierto para aplicaciones de IoT en el borde
- Ejecuta componentes en dispositivos locales
- Puede comunicarse con AWS IoT Core

### Procesamiento local

- Filtra y agrega datos cerca de su origen
- Ejecuta predicciones con modelos de aprendizaje
- Reacciona a eventos de la red local

### Componentes software

- Admite componentes preconstruidos y propios
- Puede ejecutar Lambda, contenedores y procesos
- Gestiona el despliegue de aplicaciones edge

### Estado de versiones

- La documentación actual corresponde a V2
- AWS terminó el soporte de V1 el 7-oct-2026
- Las API y recursos de V1 dejaron de estar disponibles

## Ventajas

### Trabajo sin conexión

- Los componentes pueden actuar localmente
- Los mensajes MQTT pueden guardarse para reintento

### Menos tráfico

- Filtra datos antes de enviarlos a la nube
- Agrega información generada por dispositivos

### Flexibilidad local

- El software se empaqueta como componentes
- Puede interactuar con dispositivos de la red local

## Desventajas

### Migración de versión

- Las soluciones V1 deben migrarse a V2
- V1 ya no recibe soporte de AWS

### Operación local

- Hay que instalar el runtime en el dispositivo
- Los componentes necesitan configuración y permisos

### Sincronización

- Los shadows locales requieren el componente adecuado
- La sincronización con la nube debe configurarse

## Fuentes

Fuente: AWS IoT Greengrass V2 Developer Guide, https://docs.aws.amazon.com/greengrass/v2/developerguide/what-is-iot-greengrass.html (29-dic-2026).
