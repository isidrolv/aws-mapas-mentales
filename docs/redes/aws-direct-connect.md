# AWS Direct Connect

> Ancla mental: un cable dedicado de tu red a la columna vertebral de AWS

![Mapa mental de AWS Direct Connect](../mapas/aws-direct-connect.png)

[Abrir el mapa interactivo (HTML)](../mapas/aws-direct-connect.html){ .md-button }

## Propiedades

### Conexión

- Cable Ethernet de fibra de tu red a un sitio DX
- Dedicado de 1 a 400 Gbps; hospedado por partners
- IPv4 e IPv6 sobre VLAN 802.1Q obligatoria

### Tipos de VIF

- Pública: servicios públicos, en todas las regiones
- Privada: acceso a tu VPC por IP privada
- Transit: hacia Transit Gateways de varias cuentas

### Gateway de VPC

- Gateway DX: recurso global, tipo route reflector BGP
- Se asocia a VGW, TGW o red core de Cloud WAN
- Sin gateway DX: solo VPCs de la región asociada

### Ubicaciones

- Cada sitio tiene una o varias regiones asociadas
- Un sitio puede alojar dispositivos de distintas regiones
- La región asociada administra, no enruta

### Requisitos

- Tu router debe soportar BGP y MD5
- BFD asíncrono activado por defecto en AWS
- Frames Ethernet de 1522 o 9023 bytes

## Ventajas

### Rendimiento

- Sin ISPs en el camino: la ruta más corta a AWS
- Tráfico por la red global, nunca internet público
- Menos probabilidades de cuellos o latencia extra

### Coste

- Datos de entrada: 0 $/GB en todas las ubicaciones
- Salida más barata que por internet en varios pares
- Sin coste de instalación ni tarifa mínima

### Alcance

- Una conexión alcanza todas las regiones públicas
- También GovCloud (US) y Local Zones
- SiteLink: privado entre tus propios sitios

## Desventajas

### Costes

- Puerto dedicado: de 0,30 $/h (1 Gbps) a 85 $/h (400 Gbps)
- Cobras el puerto aunque no pase datos
- La salida se cobra por GB según regiones

### Dependencia

- Exige estar colocado en un sitio DX o usar un partner
- Los partners añaden sus propios términos y precios
- Las regiones de China no son alcanzables desde el resto

### Complejidad

- El gateway DX no conecta sus asociaciones entre sí
- MACsec: solo en sitios y velocidades marcadas (M)

## Fuentes

AWS Direct Connect User Guide (qué es, acceso a regiones, ubicaciones, gateways), y páginas oficiales de producto y precios de Direct Connect (consultadas el 28-dic-2026).
