# AWS IoT Core

> Ancla mental: conecta dispositivos y servicios mediante mensajes

![Mapa mental de AWS IoT Core](../mapas/aws-iot-core.png)

[Abrir el mapa interactivo (HTML)](../mapas/aws-iot-core.html){ .md-button }

## Propiedades

### Conexión de dispositivos

- Conecta dispositivos entre sí y con servicios AWS
- El broker usa publicación y suscripción MQTT
- HTTPS permite publicar mensajes

### Protocolos compatibles

- Admite MQTT y MQTT sobre WebSockets seguros
- IoT Core for LoRaWAN conecta dispositivos LoRaWAN
- Hay SDK para aplicaciones de dispositivos

### Estado del dispositivo

- Device Shadow guarda el estado en la nube
- Distingue estado deseado y estado reportado
- El estado puede consultarse aunque esté desconectado

### Reglas y acciones

- Las reglas filtran datos de mensajes MQTT
- Pueden guardar información en S3 o DynamoDB
- También pueden invocar funciones Lambda

## Ventajas

### Integración cloud

- Conecta sensores con análisis y almacenamiento
- Las reglas pueden activar una máquina de estados

### Estados persistentes

- Las apps consultan el shadow sin conexión al equipo
- El dispositivo puede actualizarse al reconectar

### Administración

- La consola permite gestionar objetos y políticas
- Las API y SDK permiten automatizar la gestión

## Desventajas

### Acceso y permisos

- Las reglas necesitan permisos para usar otros servicios
- Hay que gestionar certificados y políticas

### Mensajes y estado

- Los mensajes no garantizan orden de llegada
- El shadow requiere coordinación entre apps y equipos

### Costes asociados

- Las acciones generan cargos de servicios usados
- Las cuotas de mensajería deben revisarse

## Fuentes

Fuente: AWS IoT Core Developer Guide, https://docs.aws.amazon.com/iot/latest/developerguide/what-is-aws-iot.html (29-dic-2026).
