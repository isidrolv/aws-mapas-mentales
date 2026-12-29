# AWS Data Exchange

> Ancla mental: el mercado de datos de AWS cierra en 2028

![Mapa mental de AWS Data Exchange](../mapas/aws-data-exchange.png)

[Abrir el mapa interactivo (HTML)](../mapas/aws-data-exchange.html){ .md-button }

## Propiedades

### Propósito

- Comparte y gestiona derechos de datos a escala
- Data grants: el emisor cede, el receptor acepta
- Productos de datos publicados en AWS Marketplace

### Tipos de datos

- Data sets: archivos, API, Redshift, S3 y Lake Formation
- Redshift: consulta de solo lectura sin ETL
- S3: acceso directo a buckets del proveedor

### Acceso

- Consola, API de Data Exchange y Catalog API
- El catálogo de Marketplace es único entre regiones
- Open Data on AWS disponible sin cuenta AWS

### Estado del servicio

- Fin de soporte anunciado el 15-dic-2026
- Sin nuevos suscriptores desde el 15-ene-2027
- Cierre total el 28-feb-2028
- Alternativa oficial: Data as a Service en Marketplace

## Ventajas

### Para proveedores

- Evita construir infra de entrega y licencias
- Cualquier cuenta AWS puede enviar data grants
- Marketplace gestiona contratos y facturación

### Para receptores

- Grants y suscripciones visibles en un solo lugar
- Analiza con herramientas de AWS o de socios
- Suscripciones con condiciones estándar públicas

### Descubrimiento

- Catálogo con datos de terceros revisados por AWS
- Muestras de datos visibles antes de suscribirse

## Desventajas

### Cierre anunciado

- Sin funciones nuevas: solo parches de seguridad
- Tras 28-feb-2028 consola y API desaparecen
- Datos no exportados por ADX se pierden

### Migración

- Hay que migrar a DaaS en AWS Marketplace
- El proveedor pasa a gestionar la entrega él mismo
- Scripts y plantillas IaC dejarán de funcionar

### Alcance

- Solo 11 regiones soportadas
- Desde ene-2027 vendedores sin productos nuevos

## Fuentes

guía de usuario de AWS Data Exchange (What is AWS Data Exchange; AWS Data Exchange end of support) y AWS General Reference, Services in Sunset (consultadas el 28-dic-2026).
