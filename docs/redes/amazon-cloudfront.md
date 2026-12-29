# Amazon CloudFront

> Ancla mental: tu contenido ya está en el borde más cercano

![Mapa mental de Amazon CloudFront](../mapas/amazon-cloudfront.png)

[Abrir el mapa interactivo (HTML)](../mapas/amazon-cloudfront.html){ .md-button }

## Propiedades

### Red global

- 750+ PoPs en 100+ ciudades y 50+ países
- 1.140+ PoPs integrados en las redes ISP
- 15 Regional Edge Caches (RECs) en el mundo

### Caché

- Objetos cacheados en el borde; TTL 24 h por defecto
- Se sirve desde el borde sin tocar el origen
- Origin Shield agrupa peticiones al origen

### Acceso a origen

- OAC: firma peticiones a S3 con SigV4
- OAI: legado; sin SSE-KMS ni PUT/DELETE
- URLs y cookies firmadas para contenido privado

### Compute en el borde

- CloudFront Functions: JS en menos de 1 ms
- Lambda@Edge: serverless completo en la REC
- KeyValueStore: datos clave-valor globales de baja latencia

### Invalidaciones

- Se invalida por ruta o por etiqueta de caché
- Suele hacerse efectivo en menos de 2 minutos

## Ventajas

### Rendimiento

- Cada petición va al borde de menor latencia
- El tráfico viaja por la columna vertebral de AWS
- TLS 1.3 terminado cerca del usuario

### Protección

- WAF, Shield y Route 53 juntos en el borde
- Los ataques DDoS no llegan a tu origen

### Coste

- Sin cargo por fetch de origen con AWS como origen
- Gratis: 1 TB de salida y 10 M de peticiones al mes
- Los hits de caché reducen carga y coste de origen

### Disponibilidad

- Copias redundantes en varios bordes
- Failover de origen: respaldo automático si falla

## Desventajas

### Costes

- Tras el primer TB, la salida se cobra por GB
- Las peticiones HTTPS cuestan más que HTTP (US)
- Invalidar: 0,005 $ por ruta tras las 1.000 iniciales

### Caché

- Sin invalidar, un cambio se ve hasta en 24 horas
- Cambiar el TTL no aplica a objetos ya en caché
- Con TTL mínimo &gt; 0, no-cache y no-store se ignoran

### Complejidad

- OAC exige política de bucket con condición SourceArn
- S3 como sitio web no admite OAC
- Migrar OAI a OAC: permitir ambos antes

## Fuentes

Amazon CloudFront Developer Guide (qué es, caché e invalidaciones, acceso a origen S3 con OAC/OAI), y páginas oficiales de características, precios y ubicaciones de CloudFront (consultadas el 28-dic-2026).
