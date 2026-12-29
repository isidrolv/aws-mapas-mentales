# Amazon VPC

> Ancla mental: tu propia red aislada dentro de AWS

![Mapa mental de Amazon VPC](../mapas/amazon-vpc.png)

[Abrir el mapa interactivo (HTML)](../mapas/amazon-vpc.html){ .md-button }

## Propiedades

### Estructura

- Red virtual aislada que defines por región
- Subredes: una por zona de disponibilidad
- 200 subredes por VPC por defecto

### Direcciones IP

- IPv4 e IPv6 para VPCs y subredes
- BYOIP: trae tus propios rangos a AWS
- 5 bloques CIDR IPv4 por VPC, hasta 50

### Enrutamiento

- Una tabla de rutas por subred
- 500 rutas estáticas por tabla, hasta 1.000
- 100 rutas propagadas por tabla, fijas

### Firewalls

- Security groups: con estado, por recurso
- NACL: sin estado, a nivel de subred
- 60 reglas por sentido en cada security group

### Conectividad

- Gateways de internet, NAT y VPN
- Endpoints privados hacia servicios AWS
- Peering y Transit Gateway entre VPCs

## Ventajas

### Control

- Redes aisladas por entorno: prod, dev, etc.
- Subredes públicas y privadas a tu medida
- Cada subred en su zona: resiste fallos de zona

### Coste

- La VPC en sí no tiene coste adicional
- Security groups y NACLs son gratis

### Observabilidad

- Flow logs registran el tráfico de tus interfaces
- Traffic Mirroring copia tráfico a tus appliances

### Compartir

- Subredes compartidas entre cuentas (hasta 100)
- El dueño de la VPC ve las ENIs de los participantes

## Desventajas

### Costes

- NAT gateways, EIPs e IPAM se pagan aparte
- IPs públicas IPv4 con cargo por dirección
- Solo 5 EIPs por región por defecto

### Límites

- 5 VPCs por región por defecto (ampliable)
- 20 reglas por sentido por NACL (hasta 40)
- 5 security groups por interface por defecto

### Diseño

- Un solo IGW por VPC en todo momento
- Sin estado: hay que permitir el retorno
- CIDRs solapados: AWS los desaconseja

## Fuentes

Amazon VPC User Guide (qué es, cuotas, security groups, network ACLs) y página oficial de precios de Amazon VPC (consultadas el 28-dic-2026).
