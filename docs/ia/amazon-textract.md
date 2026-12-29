# Amazon Textract

> Ancla mental: convierte documentos escaneados en datos

![Mapa mental de Amazon Textract](../mapas/amazon-textract.png)

[Abrir el mapa interactivo (HTML)](../mapas/amazon-textract.html){ .md-button }

## Propiedades

### Extracción

- Detecta texto impreso y manuscrito
- Extrae formularios en pares clave-valor
- Lee tablas con celdas, filas y columnas
- Conserva el layout del documento original

### Ediciones

- Core: la extracción clásica con API por tarea
- Insights: capa de IA generativa sobre Core
- Insights solo en Virginia y Oregón

### Modos

- Síncrono para documentos de una página
- Asíncrono para documentos multipágina

### Especialidades

- Facturas y recibos con campos predefinidos
- Documentos de identidad analizados
- Paquetes de préstamos hipotecarios

## Ventajas

### Sin ML propio

- API simple, sin experiencia en machine learning
- Cada campo llega con su score de confianza

### GenAI

- Insights separa paquetes de documentos mixtos
- Devuelve Markdown o HTML para LLM y RAG
- Detecta y redacta PII antes de entregar datos

### Casos de uso

- Automatiza la captura de datos de formularios
- Crea índices de búsqueda desde escaneos
- Clasifica expedientes de préstamos y siniestros

## Desventajas

### Cobertura

- Insights solo está en 2 regiones de EE. UU.
- Formularios y Queries viven solo en Core

### Decisiones

- Hay que elegir Core o Insights según el flujo
- Insights es asíncrono: nada de respuesta al instante

### Calidad

- La precisión depende del escaneo y del original
- Campos propios requieren Queries o Insights

## Fuentes

Amazon Textract Developer Guide (qué es, Textract Core e Insights), consultada el 28-dic-2026.
