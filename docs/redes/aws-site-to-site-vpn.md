# AWS Site-to-Site VPN

> Ancla mental: dos túneles IPsec cifrados hacia tu VPC

![Mapa mental de AWS Site-to-Site VPN](../mapas/aws-site-to-site-vpn.png)

[Abrir el mapa interactivo (HTML)](../mapas/aws-site-to-site-vpn.html){ .md-button }

## Propiedades

### Conexión

- IPsec entre tu red on-prem y tu VPC sobre internet
- Dos túneles simultáneos por conexión, para HA
- Endpoint AWS gestionado: VGW o Transit Gateway

### Protocolo

- IKEv2; AES-256, SHA-2 y grupos Diffie-Hellman extra
- Soporta NAT traversal entre redes
- BGP: ASN de 4 bytes en VGW, de 2 en tu CGW

### Rutas

- Enrutamiento dinámico BGP o rutas estáticas
- Hasta 100 rutas dinámicas de tu CGW al VGW
- Hasta 1.000 rutas del VGW hacia tu CGW

### MTU

- MTU máximo de 1446 bytes; MSS de 1406
- El ancho real depende de tu red e internet

### IPv6

- IPv6 solo con TGW o Cloud WAN (no en VGW)
- IPv4 e IPv6 no viajan juntos en la misma conexión

## Ventajas

### Sencillez

- Sin hardware dedicado: usa tu router existente
- Se crea por consola, CLI o CloudFormation
- Métricas en CloudWatch sin coste extra

### Redundancia

- Dos túneles activos a la vez en el lado AWS
- Varios CGWs para redundancia en tu lado

### Coste

- 0,05 $/hora por conexión (US East Ohio)
- Sin cargo extra por habilitar IPv6
- Logs gratis: solo pagas CloudWatch

## Desventajas

### Internet

- El tráfico va por internet: depende de su estado
- No soporta Path MTU Discovery
- Jumbo frames no soportados

### Ancho de banda

- Túnel estándar: máximo 1,25 Gbps (140.000 pps)
- 5 Gbps solo en TGW o Cloud WAN, a 0,60 $/h
- Para más ancho, hay que sumar conexiones

### Costes

- 0,60 $/h por conexión de 5 Gbps
- VPN acelerada: suma dos Global Accelerators
- La salida de datos se cobra a tarifa EC2

### Límites

- 10 conexiones por VGW (ampliable)
- CGWs por región: 50 por defecto (ampliable)
- IPs públicas de túnel: cargo por dirección IPv4

## Fuentes

AWS Site-to-Site VPN User Guide (qué es, características, límites y cuotas) y página oficial de precios de AWS VPN (consultadas el 28-dic-2026).
