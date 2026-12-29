# Amazon Detective

> Ancla mental: el detective que une los puntos y explica el porqué

![Mapa mental de Amazon Detective](../mapas/amazon-detective.png)

[Abrir el mapa interactivo (HTML)](../mapas/amazon-detective.html){ .md-button }

## Propiedades

### Grafo de comportamiento

- Une eventos de varias cuentas en un solo grafo
- Usa ML, estadística y teoría de grafos
- Hasta un año de datos históricos

### Fuentes de datos

- Núcleo: CloudTrail, VPC Flow Logs y GuardDuty
- Opcionales: auditoría de EKS y Security Hub CSPM
- No usa tu configuración de CloudTrail ni Flow Logs

### Investigación

- Grupos de hallazgos para ver la causa raíz
- Investigaciones con indicadores de compromiso
- Security Lake: consulta los logs en bruto

### Cuentas y cuotas

- Una cuenta administradora e invitaciones a miembros
- Organizations designa la cuenta administradora
- Hasta 1.200 cuentas miembro por grafo

## Ventajas

### Ahorra tiempo

- No escribes consultas ni configuras reglas
- Visualizaciones que resumen la actividad del recurso
- Salta de un hallazgo de GuardDuty a la investigación

### Contexto

- Responde si una llamada a la API es habitual
- Muestra qué recursos toca un actor sospechoso
- Verifica o descarta hallazgos antes de actuar

### Coste

- Prueba gratis de 30 días con todo lo incluido
- Pago por GB ingerido, sin coste por activar fuentes

## Desventajas

### No detecta

- No crea hallazgos propios: investiga los de otros
- Sin GuardDuty no hay hallazgos que investigar
- Parar un origen opcional deja huecos en los perfiles

### Coste y volumen

- De $2 a $0,25 por GB según el tramo
- El grafo avisa al llegar a 9 TB al día
- Con más de 15 TB al día hay que llamar a Soporte

### Alcance y límites

- Solo flujos de instancias EC2, no de NAT ni RDS
- No ingiere registros MAC de Elastic Fabric Adapter
- En Security Lake: CloudTrail, VPC Flow y EKS
- No está disponible en todas las Regiones

## Fuentes

Amazon Detective User Guide (qué es, fuentes de datos del grafo, grupos de hallazgos, investigaciones, Regions y cuotas) y páginas de precios y de producto de Amazon Detective (consultadas el 29-dic-2026).
