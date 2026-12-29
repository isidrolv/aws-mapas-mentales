# AWS Service Catalog

> Ancla mental: catálogo de productos aprobados, listos para lanzar

![Mapa mental de AWS Service Catalog](../mapas/aws-service-catalog.png)

[Abrir el mapa interactivo (HTML)](../mapas/aws-service-catalog.html){ .md-button }

## Propiedades

### Catálogo gobernado

- Productos IT aprobados para AWS
- Portafolios con restricciones y etiquetas
- Versiones que se propagan a los portafolios

### Autoservicio

- El usuario lanza productos por sí mismo
- Acceso por usuarios y grupos de IAM
- Sin acceso directo a los servicios base

### Gobierno

- Restringe tipo de instancia y configuración
- Mismo producto en varios portafolios
- Compartir entre cuentas de la organización

### Precio

- 1.000 llamadas API gratis por cuenta y mes
- Después, $0,0007 por llamada
- AppRegistry: apps y tags siempre gratis

## Ventajas

### Estandarización

- Misma configuración aprobada en toda la org
- Cumplimiento por diseño

### Agilidad

- Lanzamientos rápidos sin tickets
- Actualiza una vez, actualiza todo

### Coste mínimo

- Sin cuotas ni compromisos
- 1.000 llamadas gratis cubren montajes típicos

## Desventajas

### Costes indirectos

- Pagas los recursos lanzados
- Al superar 1.000 API calls, $0,0007 cada una

### Administración

- Hay que curar productos y versiones
- Configurar restricciones lleva trabajo
- Multi-cuenta requiere montar hub y spokes

### Alcance

- Solo despliega lo publicado por el admin
- El autoservicio depende de portafolios compartidos

## Fuentes

AWS Service Catalog Developer Guide (qué es, beneficios) y página oficial de precios de Service Catalog y AppRegistry, consultados el 28-dic-2026.
