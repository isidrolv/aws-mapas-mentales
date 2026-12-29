# AWS Budgets

> Ancla mental: techo de gasto con avisos a tiempo

![Mapa mental de AWS Budgets](../mapas/aws-budgets.png)

[Abrir el mapa interactivo (HTML)](../mapas/aws-budgets.html){ .md-button }

## Propiedades

### Tipos de presupuesto

- Presupuestos de coste y de uso
- De utilización y cobertura de RI
- De utilización y cobertura de Savings Plans
- De coste de IA: Bedrock, Kiro y AWS Quick

### Alertas

- Avisos por gasto real y por previsión
- A email, temas SNS o a ambos
- Alertas también en apps de chat
- Actualiza datos hasta 3 veces al día

### Acciones

- Aplican políticas IAM o SCP
- Pueden frenar instancias EC2 y RDS
- Automáticas o con aprobación manual
- Pueden bloquear peticiones de Bedrock

### Alcance

- Periodos a medida por proyecto
- Filtrado por servicio, cuenta o etiqueta
- Compatible con facturación consolidada

## Ventajas

### Precio

- Monitorizar y recibir alertas es gratis
- Los dos primeros con acciones, gratis
- Siguientes con acciones: 0,10 USD al día

### Control

- Avisa de la previsión antes de pasarte
- Actúa por ti al superar un umbral
- Un presupuesto por equipo o proyecto

### Visibilidad

- Vigila RI y Savings Plans sin usar
- Alerta en minutos del gasto de IA
- Reportes por email diarios o periódicos

## Desventajas

### Retraso

- El aviso llega horas después del gasto
- Puedes pasarte antes de recibir alerta
- Entre actualizaciones pasan 8-12 horas

### Límites

- Sin uso compartido entre cuentas
- Solo ve un presupuesto quien tiene acceso
- Cada informe por email: 0,01 USD

### Alcance de acciones

- EC2 y RDS solo en tu propia cuenta
- Los de IA por usuario solo alertan

## Fuentes

AWS Cost Management User Guide (Managing your costs with AWS Budgets; Configuring budget actions), página AWS Budgets Pricing y página Cloud Financial Management de AWS (consultadas el 28-dic-2026).
