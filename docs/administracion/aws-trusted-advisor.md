# AWS Trusted Advisor

> Ancla mental: un auditor que vigila tu cuenta y sugiere mejoras

![Mapa mental de AWS Trusted Advisor](../mapas/aws-trusted-advisor.png)

[Abrir el mapa interactivo (HTML)](../mapas/aws-trusted-advisor.html){ .md-button }

## Propiedades

### Categorías

- Coste, rendimiento, seguridad y tolerancia a fallos
- También límites de servicio y excelencia operativa

### Comprobaciones

- 56 checks gratis para cualquier plan de soporte
- Con planes Business+ o más: 482 checks en total
- Cada check muestra estado y recomendación

### Estados

- Acción recomendada en rojo
- Investigación recomendada en amarillo
- Sin problemas detectados en verde

### Refresco

- Basic: el refresco es manual, check a check
- Planes Business+: refresco automático semanal
- En límites, el amarillo marca el 80 % del uso

## Ventajas

### Sin coste

- No cuesta nada: viene con la cuenta AWS
- Detecta recursos sin usar y ahorros posibles

### Seguridad

- Avisa si el root no lleva MFA activada
- Encuentra buckets S3 públicos y SG abiertos

### Operación

- Mide el uso frente a los límites de cada servicio
- Con planes premium: API y reglas EventBridge
- Prioriza recomendaciones con equipo Enterprise

## Desventajas

### Acceso

- Categorías completas exigen plan Business o superior
- Basic solo ve 6 checks de seguridad y tolerancia

### Frescura

- En Basic, sin refresco no verás los cambios
- El uso de cuotas puede tardar hasta 24 h en actualizarse

### Naturaleza

- Recomienda, pero no aplica ni corrige nada
- El catálogo de checks lo define AWS, no el cliente
- Es una foto puntual, no vigilancia continua

## Fuentes

AWS Support User Guide (AWS Trusted Advisor: categorías, checks, refresco y referencia de checks), páginas de AWS Trusted Advisor y FAQs de AWS Premium Support (consultadas el 28-dic-2026).
