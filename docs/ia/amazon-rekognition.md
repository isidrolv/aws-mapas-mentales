# Amazon Rekognition

> Ancla mental: ojos de IA para tus imágenes y vídeos

![Mapa mental de Amazon Rekognition](../mapas/amazon-rekognition.png)

[Abrir el mapa interactivo (HTML)](../mapas/amazon-rekognition.html){ .md-button }

## Propiedades

### Análisis de imagen

- Detecta objetos, escenas y conceptos etiquetados
- Lee texto impreso y manuscrito en varios idiomas
- Detecta contenido inapropiado con etiquetas finas
- Analiza caras: emociones, edad y atributos

### Análisis de vídeo

- Las mismas detecciones sobre vídeo almacenado
- Segmenta vídeo: frames negros y créditos
- Caras en streaming y prueba de liveness

### Famosos y colecciones

- Reconoce decenas de miles de celebridades
- Busca caras indexadas en colecciones propias
- Verifica que hay un usuario real (liveness)

### Integración

- API simple, sin experiencia en machine learning
- Analiza lo que guardas en S3; llama desde Lambda

### Personalización

- Custom Labels: detecta tus propios objetos
- Adaptadores afinan la moderación con ejemplos
- Mide calidad, color, nitidez y contraste

## Ventajas

### Sin equipo ML

- Visión por computador con una sola llamada
- AWS añade etiquetas nuevas sin que hagas nada

### Escala y precio

- De prototipo a millones de imágenes sin planificar
- Pago por uso, sin mínimos ni compromiso

### Casos de uso

- Verificar identidad comparando caras
- Moderar contenido de usuarios a gran escala
- Detectar EPI para normas de seguridad
- Bibliotecas de fotos buscables por contenido

## Desventajas

### Coste

- Cada llamada suma: vigila el volumen
- El free tier solo cubre el arranque

### Calidad

- Los resultados dependen de la calidad de la imagen
- Devuelve scores de confianza: fija tu umbral
- Custom Labels exige etiquetar ejemplos propios

### Privacidad

- Procesar rostros pide base legal y consentimiento
- Las colecciones guardan vectores faciales en AWS

## Fuentes

Amazon Rekognition Developer Guide (qué es, capacidades, casos de uso y beneficios), consultada el 28-dic-2026.
