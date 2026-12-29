# Amazon Macie

> Ancla mental: el radar que encuentra datos sensibles en tus buckets de S3

![Mapa mental de Amazon Macie](../mapas/amazon-macie.png)

[Abrir el mapa interactivo (HTML)](../mapas/amazon-macie.html){ .md-button }

## Propiedades

### Qué detecta

- Datos sensibles en S3 con ML y patrones
- Identificadores gestionados: PII, financiero y credenciales
- Identificadores propios: regex que tú defines

### Dos análisis

- Descubrimiento automático: muestrea objetos a diario
- Jobs de descubrimiento: análisis profundo y periódico
- Ambos generan hallazgos de datos sensibles

### Inventario y hallazgos

- Evalúa y vigila los buckets para seguridad y acceso
- Hallazgos de política: bucket público o compartido
- Guarda los hallazgos durante 90 días

### Alcance de archivos

- No analiza imágenes, audio, vídeo ni multimedia
- Admite CSV, JSON, Parquet, PDF, Office, ZIP y TAR
- Descomprime: hasta 10 niveles y 1.000.000 de archivos

## Ventajas

### Visibilidad

- Sabes dónde vive el dato sensible sin configurar jobs
- Panel con buckets públicos o compartidos fuera
- Inventario con tamaño, objetos y cifrado por bucket

### Automatización

- Hallazgos hacia EventBridge y Security Hub CSPM
- Jobs programados para vigilar el cumplimiento
- Administrador central para cuentas de Organizations

### Coste

- Prueba gratis de 30 días por cuenta
- Cuota de 5 TB al mes en jobs, ampliable a 1 PB

## Desventajas

### Solo S3

- No analiza bases de datos ni otros almacenes
- Salta Glacier Deep Archive y S3 Express One Zone
- No entra en buckets de directorio de S3

### Límites de archivos

- Un archivo mayor que la cuota se omite entero
- Lo no soportado se trata como objeto no clasificable
- Necesita acceso a la clave para leer lo cifrado

### Coste

- Se paga por bucket, por objeto y por GB inspeccionado
- Los jobs suman cargos de GET y LIST de S3
- Descomprimir archivos grandes puede subir el coste

### Hallazgos

- Genera hallazgos: no corrige ni bloquea nada
- Los de política solo aparecen tras un cambio

## Fuentes

Amazon Macie User Guide (qué es, descubrimiento de datos sensibles, formatos y clases admitidos, tipos de hallazgos y cuotas) y página de precios de Amazon Macie (consultadas el 29-dic-2026).
