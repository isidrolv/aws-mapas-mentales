# Service Quotas

> Ancla mental: consulta y solicita aumentos de límites de AWS

![Mapa mental de Service Quotas](../mapas/aws-service-quotas.png)

[Abrir el mapa interactivo (HTML)](../mapas/aws-service-quotas.html){ .md-button }

## Propiedades

### Cuotas de servicio

- Una cuota limita recursos u operaciones de AWS
- Cada servicio establece valores predeterminados
- Las cuotas pueden ser globales o regionales

### Consola central

- Permite consultar cuotas de varios servicios
- Muestra si una cuota se puede aumentar
- Distingue entre valor predeterminado y aplicado

### Solicitud de aumento

- Permite pedir aumentos de cuotas ajustables
- El alcance puede ser de cuenta o recurso
- AWS revisa las solicitudes de aumento

### Seguimiento de uso

- Puede mostrar gráficos de utilización
- La gestión automática avisa antes de agotar cuotas
- La consola, CLI y API permiten consultar cuotas

## Ventajas

### Visión central

- Consulta límites sin visitar cada servicio
- Facilita planificar capacidad entre regiones

### Aumento anticipado

- Permite solicitar más capacidad antes de necesitarla
- Muestra el valor aplicado tras un aumento

### Avisos de uso

- La gestión automática puede notificar utilización
- Los gráficos ayudan a detectar límites próximos

## Desventajas

### Aprobación no garantizada

- Una solicitud puede aprobarse parcialmente
- AWS también puede rechazar el aumento solicitado

### Cuotas no ajustables

- No todas las cuotas permiten solicitar aumento
- El alcance de una cuota varía según el servicio

### Tiempos de gestión

- La revisión de un aumento puede tardar
- Conviene solicitar capacidad antes de un pico

## Fuentes

Fuente: Service Quotas User Guide, https://docs.aws.amazon.com/servicequotas/latest/userguide/intro.html (29-dic-2026).
