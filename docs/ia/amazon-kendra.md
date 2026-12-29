# Amazon Kendra

> Ancla mental: búsqueda empresarial que entiende la pregunta

![Mapa mental de Amazon Kendra](../mapas/amazon-kendra.png)

[Abrir el mapa interactivo (HTML)](../mapas/amazon-kendra.html){ .md-button }

## Propiedades

### Búsqueda semántica

- Entiende preguntas en lenguaje natural
- Usa similitud semántica, no solo palabras clave
- Responde con el pasaje o el documento correcto

### Índices

- GenAI Enterprise: máxima precisión para RAG
- Basic Enterprise y Basic Developer como opciones
- El índice GenAI sirve a Q Business y Bedrock

### Conectores

- Conecta SharePoint, S3 y otros orígenes
- Rastrea y sincroniza los documentos solos

### Consultas

- Factoides: quién, qué, cuándo o dónde
- Descriptivas: devuelve el pasaje entero

### Estado del servicio

- Ya no admite clientes nuevos
- AWS recomienda Bedrock Knowledge Bases

## Ventajas

### Precisión

- Devuelve respuestas, no listas de enlaces
- Reordena resultados de otro buscador (rerank)

### Integración y seguridad

- Integrado con S3, Q Business y Bedrock
- Filtra resultados por usuario y por grupo

### Arranque

- Prueba de 750 horas durante 30 días
- Gestiona documentos desde consola o API

## Desventajas

### Cerrado a nuevos

- Los proyectos nuevos empiezan en Bedrock KB
- Al no admitir altas, planea la migración

### Coste

- El índice se factura aun estando vacío
- Escanear y sincronizar orígenes cuesta extra

### Operación

- Developer Edition no sirve para producción
- La calidad depende de indexar bien los datos

## Fuentes

Amazon Kendra Developer Guide (qué es, ediciones, precios) y aviso oficial de cambio de disponibilidad, consultadas el 28-dic-2026.
