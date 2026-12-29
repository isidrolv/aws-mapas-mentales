# AWS Device Farm

> Ancla mental: una granja de móviles reales lista para tus pruebas

![Mapa mental de AWS Device Farm](../mapas/aws-device-farm.png)

[Abrir el mapa interactivo (HTML)](../mapas/aws-device-farm.html){ .md-button }

## Propiedades

### Qué es

- Prueba apps en móviles y tablets reales
- Android, iOS y apps web en navegadores
- Servicio activo: novedades aún en 2026

### Dispositivos

- Más de 2.500 dispositivos en el catálogo
- Emuladores Android y simuladores iOS
- Laboratorio privado de uso exclusivo

### Acceso remoto

- Maneja el móvil en vivo desde el navegador
- Endpoint Appium gestionado para tus tests
- El móvil remoto aparece como local en adb

### Pruebas automáticas

- Tests en paralelo en muchos dispositivos
- Hosts gestionados: sin infraestructura propia
- Conexión segura a tu VPC privada

### Informes

- Videos, logs y capturas de cada ejecución
- Datos de rendimiento y problemas agrupados
- Simula ubicación, idioma y red del cliente

## Ventajas

### Realismo

- Hardware real: CPU, memoria y firmware
- Más fiel que emuladores y simuladores
- Móviles como los de tus clientes

### Productividad

- Sin comprar ni mantener un laboratorio
- Reproduce bugs en un modelo concreto
- Suite de tests integrada, sin scripting

### Integración

- Plugins para Android Studio y Jenkins
- Frameworks open source: Appium, Calabash y Espresso
- API para lanzar tests desde tu pipeline

## Desventajas

### Límites

- Solo disponible en us-west-2 (Oregón)
- Sesión remota con tope de 150 minutos
- Pagas por minutos de uso de dispositivo

### Alcance

- El catálogo depende de la flota disponible
- Direct Device Access retirado desde 2019

### Entornos de test

- Hosts antiguos quedan sin soporte con el tiempo
- Cada SO de móvil exige un host concreto

## Fuentes

AWS Device Farm Developer Guide (What is AWS Device Farm?, remote access, automated testing, límites e historial del documento), página de producto AWS Device Farm y avisos AWS What's New (nov-2025 y nov-2026) (consultadas el 29-dic-2026).
