# Gateway Load Balancer

> Ancla mental: un bypass transparente por tus appliances de red

![Mapa mental de Gateway Load Balancer](../mapas/gateway-load-balancer.png)

[Abrir el mapa interactivo (HTML)](../mapas/gateway-load-balancer.html){ .md-button }

## Propiedades

### Capa de red

- Opera en capa 3 y reenvía todo el tráfico IP
- Escucha en todos los puertos y lo pasa al grupo destino
- Usa GENEVE en el puerto 6081 hacia las appliances

### Afinidad de flujo

- Fija cada flujo a un destino por tupla de 5 por defecto
- Permite afinidad de 3 tuplas o de 2 tuplas
- 2 y 3 tuplas no sirven con el modo appliance del TGW

### Rutas y tiempos

- Cruza VPC con GWLB Endpoints de PrivateLink
- Idle timeout TCP de 350 s por defecto (60 a 6000)
- UDP cierra sus flujos a los 120 s, sin cambio

### MTU y límites

- MTU de 8500 bytes; GENEVE suma 68 bytes
- Sin fragmentación IP ni Path MTU Discovery
- Cada subred del balanceador exige 8 IP libres

## Ventajas

### Inserción transparente

- Mete firewalls e IDS sin tocar las aplicaciones
- Un único punto de entrada y salida para todo el tráfico
- El appliance ve la IP de origen real del cliente

### Escala y fallos

- Escala las appliances según la demanda de tráfico
- Soporta conexiones TCP de larga duración
- Varias zonas y destinos sanos absorben fallos

### Modelo proveedor

- Ofrece appliances como servicio a VPC consumidoras
- Conecta VPC de consumidor y proveedor vía PrivateLink
- Se integra con Transit Gateway para inspección central

## Desventajas

### Appliances compatibles

- Exige appliances que hablen GENEVE en el puerto 6081
- Eres responsable de elegir y validar el software
- AWS no garantiza la fiabilidad del software de terceros

### Flujos atascados

- Por defecto, los flujos siguen yendo al destino fallido
- Sin rebalanceo, esos flujos se descartan al fallar
- La afinidad de flujo puede repartir la carga de forma desigual

### Restricciones de red

- Paquetes mayores de 8500 bytes se descartan
- No admite security groups ni terminación SSL

### Costes

- Cobro por hora por zona y por GLCU consumida
- El GWLB Endpoint se factura aparte por hora y por GB

## Fuentes

Guía de usuario de Gateway Load Balancers (qué es, cómo funciona, atributos de grupos de destino y MTU), guía de usuario de Elastic Load Balancing (funcionamiento) y páginas oficiales de características y precios de Elastic Load Balancing (consultadas el 28-dic-2026).
