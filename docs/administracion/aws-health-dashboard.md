# AWS Health Dashboard

> Ancla mental: avisos de salud generales y de tu cuenta

![Mapa mental de AWS Health Dashboard](../mapas/aws-health-dashboard.png)

[Abrir el mapa interactivo (HTML)](../mapas/aws-health-dashboard.html){ .md-button }

## Propiedades

### Vista pública

- Muestra eventos públicos de servicios de AWS
- No exige cuenta ni inicio de sesión
- Permite filtrar por servicio y región

### Vista de cuenta

- Al iniciar sesión muestra eventos de tu cuenta
- Incluye cambios abiertos, recientes y programados
- Conserva un registro de eventos de 90 días

### Vista de organización

- Puede mostrar eventos de AWS Organizations
- Reúne sucesos para las cuentas de la organización
- Separa eventos abiertos y cambios programados

### Notificaciones y API

- AWS Health emite eventos a EventBridge
- La API integra eventos con otras herramientas
- El panel está disponible sin coste adicional

## Ventajas

### Prevención operativa

- Avisa de actividades planificadas por AWS
- Ofrece orientación sobre eventos en curso

### Acceso inmediato

- El panel de cuenta no requiere instalación
- La vista pública sirve sin credenciales AWS

### Automatización

- EventBridge recibe eventos de Health sin cargo
- La API permite integrar sistemas de terceros

## Desventajas

### Información pública

- La vista pública no muestra eventos de tu cuenta
- Los detalles personalizados requieren iniciar sesión

### Acceso a la API

- La API requiere un plan de soporte compatible
- El plan depende de la región y de la cuenta

### Alcance del panel

- Muestra eventos de AWS, no toda tu aplicación
- La vista de cuenta tiene historial limitado a 90 días

## Fuentes

Fuente: AWS Health User Guide, https://docs.aws.amazon.com/health/latest/ug/what-is-aws-health.html (29-dic-2026).
