# AWS Lambda

> Ancla mental: tu código, sin servidores, por fracciones de segundo

![Mapa mental de AWS Lambda](../mapas/aws-lambda.png)

[Abrir el mapa interactivo (HTML)](../mapas/aws-lambda.html){ .md-button }

## Propiedades

### Ejecución

- Tiempo máximo: 30 minutos por invocación
- Managed Instances: hasta 90 min en async o ciertos eventos
- Memoria de 128 a 10.240 MB; vCPU proporcional
- /tmp de 512 a 10.240 MB, en incrementos de 1 MB

### Tamaños

- Payload sincrónico: 6 MB en petición y respuesta
- Payload asíncrono: 1 MB máximo
- ZIP directo: 50 MB; descomprimido: hasta 250 MB
- Hasta 5 capas por función para compartir código

### Invocaciones

- Síncrona: esperas la respuesta (RequestResponse)
- Asíncrona: encola el evento y responde al instante
- Event source mappings: lotes desde colas y streams
- También con Function URL o API Gateway

### Escala y concurrencia

- 1.000 ejecuciones concurrentes por cuenta y región
- Cada entorno sirve 10 peticiones por segundo en sync
- Red: 625 Mbps por entorno; ampliable sin VPC
- Variables de entorno: 4 KB en total por función

## Ventajas

### Sin servidores

- Sin aprovisionar: AWS escala con el tráfico
- Pagas por cada invocación y por el tiempo de ejecución

### Eventos

- Se dispara con eventos de S3, SQS, Kinesis o API Gateway
- También lo activan DynamoDB Streams, MSK o EventBridge

### Integración

- Accede a recursos de tu VPC con interfaces gestionadas
- Lambda@Edge: se ejecuta en la red de CloudFront

### Despliegue

- Sin parches de SO ni de nodo: el runtime lo gestiona AWS
- Se despliega desde consola, CLI, SDK o CloudFormation

## Desventajas

### Tamaños

- ZIP mayor de 50 MB: súbelo mediante Amazon S3
- Más de 30 min requiere otra opción de ejecución

### Concurrencia

- Tráfico alto: hay que pedir aumento de la concurrencia
- La cuota de ENI se comparte con otros servicios de la VPC

### Semántica

- No debes depender del estado entre invocaciones
- Control plane: 15 peticiones por segundo para todas las APIs

## Fuentes

AWS Lambda Developer Guide (cuotas, modos de invocación, capas, VPC) y FAQ oficial de Amazon SNS (descripción y facturación de AWS Lambda), consultadas el 28-dic-2026.
