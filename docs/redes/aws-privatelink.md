# AWS PrivateLink

> Ancla mental: acceso privado a servicios, sin salir a internet

![Mapa mental de AWS PrivateLink](../mapas/aws-privatelink.png)

[Abrir el mapa interactivo (HTML)](../mapas/aws-privatelink.html){ .md-button }

## Propiedades

### Conexión privada

- Conecta tu VPC a servicios por IP privada
- Sin IGW, NAT, IP pública ni VPN
- El tráfico no sale de la red de AWS

### Tipos de endpoints

- Interface: servicios AWS, SaaS y otras cuentas
- Resource y Tunnel: recursos y segmentos CIDR
- Gateway Load Balancer: appliances de seguridad
- Gateway (S3/DynamoDB) no usa PrivateLink

### Cómo se accede

- Una ENI con IP privada por subred
- DNS privado resuelve el nombre del servicio
- Security groups y endpoint policies controlan

### Compartir servicios

- El proveedor publica un endpoint service con LB
- Permisos por principal; acepta o rechaza conexiones
- Endpoints de interfaz también entre regiones

## Ventajas

### Seguridad

- Reduce la superficie expuesta a internet
- Controlas qué endpoints son alcanzables
- Endpoint policies limitan principals IAM

### Simplicidad

- Como si el servicio estuviera en tu VPC
- DNS privado con los mismos nombres públicos
- Se crea con consola, CLI o CloudFormation

### Escenarios híbridos

- Acceso desde on-premises a servicios
- Compartir servicios entre cuentas y partners

## Desventajas

### Costes

- Cargo por hora por endpoint y AZ
- Datos: $0,01 por GB (primer PB)
- Entre regiones: $0,05/h por región remota

### Operación

- El proveedor debe aceptar la conexión
- DNS privado exige DNS hostnames y resolution
- Los endpoints no responden a ping (ICMP)

### Alcance

- Una subred por AZ, no varias
- No se crean en subredes compartidas
- El endpoint service requiere load balancer

## Fuentes

guía de AWS PrivateLink (qué es, conceptos, endpoints de interfaz) y página oficial de precios de PrivateLink, consultados el 28-dic-2026.
