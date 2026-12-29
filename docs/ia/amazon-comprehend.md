# Amazon Comprehend

> Ancla mental: NLP que extrae sentido y sentimiento del texto

![Mapa mental de Amazon Comprehend](../mapas/amazon-comprehend.png)

[Abrir el mapa interactivo (HTML)](../mapas/amazon-comprehend.html){ .md-button }

## Propiedades

### Qué extrae

- Entidades: personas, lugares y objetos
- Frases clave del documento
- Sentimiento: positivo, neutro o negativo
- Idioma dominante del texto

### Más insights

- PII: direcciones, cuentas y teléfonos
- Sentimiento por cada entidad (targeted)
- Sintaxis: partes del discurso

### Modos

- Análisis en tiempo real o trabajos asíncronos
- Entrada UTF-8; custom acepta PDF e imágenes

### Custom

- Clasificadores con tus propias categorías
- Reconocedores de tus términos propios
- Flywheels gestionan versiones del modelo

### Clustering

- Agrupa documentos por temas (topic modeling)
- Útil para corpus grandes y desordenados

## Ventajas

### Sin expertise

- NLP potente con una API simple
- Modelos preentrenados y siempre mejorando

### Escala

- Analiza millones de documentos
- Tiempo real con Firehose o con Lambda

### Seguridad

- Cifra resultados y volumen con tu KMS
- Control de acceso con IAM

## Desventajas

### Privacidad

- Puede guardar contenido para mejorar modelos
- Revisa la política antes de datos sensibles

### Coste

- Pagas por documentos analizados
- Entrenar custom y su endpoint se cobran

### Calidad

- Los modelos genéricos no entienden tu jerga
- Custom exige datos etiquetados tuyos

## Fuentes

Amazon Comprehend Developer Guide (qué es, insights, Custom, flywheels y precios), consultada el 28-dic-2026.
