# AWS CloudTrail

> Ancla mental: la bitácora inmutable de todo lo que pasa en tu cuenta

![Mapa mental de AWS CloudTrail](../mapas/aws-cloudtrail.png)

[Abrir el mapa interactivo (HTML)](../mapas/aws-cloudtrail.html){ .md-button }

## Propiedades

### Eventos

- Gestiona, datos, red e Insights: cuatro tipos de evento
- Por defecto solo se registran eventos de gestión
- Los eventos de datos hay que activarlos por recurso

### Event history

- Historial de 90 días, sin necesidad de trail
- Es inmutable: no se pueden borrar sus eventos

### Trails

- Máximo cinco trails por región
- Multi-región: todos los eventos en un bucket S3
- Solo por CLI se puede crear un trail de una región

### Organización

- Trails de organización: eventos de todas las cuentas
- Entrega opcional a CloudWatch Logs y EventBridge

### Lake

- CloudTrail Lake: almacenamiento y consultas SQL
- Cerrado a clientes nuevos desde el 31-may-2026

## Ventajas

### Gratis

- El historial de 90 días no cuesta nada
- La primera copia de gestión a S3 es gratuita

### Seguridad

- Bitácora inmutable para investigar incidentes
- Pistas quién ejecutó cada API y desde dónde

### Gobernanza

- Ahorra mantener un trail por cuenta y por región
- Alimenta auditorías y herramientas de cumplimiento

## Desventajas

### Coste

- Copias extra de gestión: $2,00 por 100.000 eventos
- Eventos de datos: $0,10 por 100.000, sin copia gratis
- Insights: $0,35 por 100.000 eventos analizados

### Historial

- Pasados 90 días, el historial ya no muestra eventos
- Descargas del historial: 200.000 eventos por fichero

### Eventos

- Activar eventos de datos en un bucket puede ser caro
- Los eventos de datos no salen en el historial

### Lake

- Lake cerrado a nuevos: migrar búsquedas a CloudWatch
- Solo correcciones críticas para clientes antiguos

## Fuentes

AWS CloudTrail User Guide (conceptos, event history, trails multi-región y cambio de disponibilidad de Lake), FAQs de AWS CloudTrail y página de precios de AWS CloudTrail (consultadas el 28-dic-2026).
