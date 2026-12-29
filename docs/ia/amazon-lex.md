# Amazon Lex

> Ancla mental: chatbots de voz y texto que entienden la intención

![Mapa mental de Amazon Lex](../mapas/amazon-lex.png)

[Abrir el mapa interactivo (HTML)](../mapas/amazon-lex.html){ .md-button }

## Propiedades

### Motores

- Reconocimiento de voz (ASR) integrado
- Comprensión de lenguaje natural (NLU)
- Detecta la intención del usuario y sus slots

### Construcción

- El bot se construye, prueba y publica en consola
- Ramas condicionales sin código Lambda

### IA asistida

- Assisted NLU: un LLM mejora la clasificación
- Vocabularios propios en 17 idiomas extra

### Alta disponibilidad

- Multi-Region Replication para bots globales
- Un mismo bot para voz y texto

### Casos de uso

- Soporte al cliente con paso a agentes humanos
- Citas, reservas y recordatorios
- Helpdesk interno: contraseñas y tickets

## Ventajas

### Sin equipo de ML

- Con frases de ejemplo basta para empezar
- Lex gestiona el diálogo y ajusta respuestas

### Integración

- Lambda aporta la lógica de negocio al bot
- Conecta con Connect, Comprehend y Kendra
- Slack, Teams, WhatsApp o Messenger

### Coste

- Pago solo por peticiones de texto o de voz
- Free tier para probar sin inversión inicial

### Escala

- Escalado automático sin aprovisionar nada
- Publica en web, móvil y plataformas de chat

## Desventajas

### Diseño

- Intents y slots exigen diseño cuidadoso
- Las conversaciones complejas acaban en código
- Afinar el bot lleva iteraciones de prueba

### Coste de peticiones

- Cada petición se cobra: los picos suben el coste
- Las solicitudes pueden ser de voz o de texto

### Funciones disponibles

- No todas las funciones están en todos los idiomas
- Ramas condicionales: bots tras el 17-ago-2022

## Fuentes

Amazon Lex V2 Developer Guide (qué es, casos de uso, integraciones y precios), consultada el 28-dic-2026.
