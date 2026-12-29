# AWS Transit Gateway

> Ancla mental: interconectar redes, no resolver nombres DNS

![Mapa mental de AWS Transit Gateway](../mapas/aws-transit-gateway.png)

[Abrir el mapa interactivo (HTML)](../mapas/aws-transit-gateway.html){ .md-button }

## Propiedades

### Interconecta múltiples redes

- Une VPC, VPN, Direct Connect y appliances SD-WAN
- Peering con otros TGW, también entre regiones
- Compartido entre cuentas con AWS RAM

### Centraliza el enrutamiento

- Cada attachment usa exactamente una tabla de rutas
- Propaga CIDR de VPC y rutas BGP de VPN o Direct Connect
- Rutas estáticas y blackhole; gana la más específica

### Funciona como router central

- Router virtual regional: reenvía por IP (capa 3)
- Escala elástica según el volumen de tráfico
- Una subred por zona de disponibilidad en cada VPC

## Ventajas

### Simplicidad

- Evita una malla de peerings: un attachment por red
- Las rutas entre redes se administran en el TGW

### Escala

- Hasta 5000 attachments por TGW (ajustable)
- Hasta 10000 rutas totales entre todas sus tablas
- Hasta 100 Gbps por sentido en cada attachment de VPC

### Aislamiento

- Varias tablas de rutas separan entornos, como prod y dev
- Servicios compartidos accesibles desde todos los entornos

### Seguridad

- Cifrado automático entre centros de datos de AWS
- Encryption control obliga a cifrar el tráfico de las VPC
- Referencia security groups entre VPC, solo en reglas de entrada
- Inspección con Network Firewall como attachment

## Desventajas

### Costes

- Cobro por hora por cada attachment
- Cobro adicional por cada GB procesado

### Límites

- CIDR solapados: sus rutas no se propagan
- Solo un attachment de VPC por cada VPC
- MTU de 8500 bytes; en VPN baja a 1500

### No resuelve DNS

- No resuelve zonas privadas de Route 53 de las VPC
- Los nombres DNS se gestionan aparte, con Route 53

### Operación

- Cada VPC necesita rutas hacia el TGW en sus subredes
- No filtra tráfico: solo enruta y descarta con blackhole
- Peering entre TGW: solo rutas estáticas

## Fuentes

documentación de AWS Transit Gateway (Amazon VPC, guía de Transit Gateways): qué es, cómo funciona, cuotas, attachments de VPC y precios.
