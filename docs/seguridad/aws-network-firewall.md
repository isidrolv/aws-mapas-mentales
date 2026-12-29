# AWS Network Firewall

> Ancla mental: el firewall gestionado que inspecciona el tráfico de tu VPC

![Mapa mental de AWS Network Firewall](../mapas/aws-network-firewall.png)

[Abrir el mapa interactivo (HTML)](../mapas/aws-network-firewall.html){ .md-button }

## Propiedades

### Qué protege

- Firewall gestionado con estado para tu VPC
- Filtra el perímetro y también entre subredes
- Inspección este-oeste y norte-sur con rutas

### Motores y reglas

- Suricata, IPS libre, para las reglas con estado
- Reglas sin estado: solo en políticas Classic
- Next Generation: motor de firewall y motor IPS
- Inspecciona el paquete entero, no solo cabeceras

### Despliegue

- Un endpoint de firewall por zona de disponibilidad
- Diriges el tráfico con tablas de rutas de la VPC
- Routed firewall o NAT/Proxy firewall con NAT propio

### Funciones extra

- Inspección TLS: descifra, inspecciona y recifra
- Active threat defense: reglas de AWS que se actualizan
- Logs de flujo y alertas hacia CloudWatch

## Ventajas

### Gestionado

- Sin appliances que instalar ni parchear
- Admite reglas Suricata que ya conoces
- Se gestiona con Firewall Manager y Organizations

### Control

- Filtra por dominio, IP, protocolo y contenido
- Detecta protocolos con estado sin mirar el puerto
- Bloquea destinos maliciosos conocidos

### Escala

- Hasta 100 Gbps por zona de disponibilidad
- Puedes asociar endpoints en otras VPC

## Desventajas

### Coste

- En N. Virginia: $0,395 por hora y $0,065 por GB
- Inspección TLS y threat defense se pagan aparte
- Filtrar tráfico de otra zona genera cargos cruzados

### Complejidad de red

- Exige tocar las tablas de rutas de la VPC
- La subred del firewall no admite otras cargas
- El endpoint no filtra el tráfico de su propia subred

### Límites

- 5 firewalls y 20 políticas por cuenta y Región
- 30.000 reglas con estado por política
- 20 grupos de reglas con estado por política

## Fuentes

AWS Network Firewall Developer Guide (qué es, versiones de política, reglas Suricata, inspección TLS, grupos gestionados y cuotas) y página de precios de AWS Network Firewall (consultadas el 29-dic-2026).
