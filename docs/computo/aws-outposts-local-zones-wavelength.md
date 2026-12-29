# AWS Outposts, Local Zones y Wavelength

> Ancla mental: AWS se acerca: tu sala, tu ciudad o el 5G

![Mapa mental de AWS Outposts, Local Zones y Wavelength](../mapas/aws-outposts-local-zones-wavelength.png)

[Abrir el mapa interactivo (HTML)](../mapas/aws-outposts-local-zones-wavelength.html){ .md-button }

## Propiedades

### Outposts

- Racks de AWS dentro de tu centro de datos
- AWS los opera como parte de una región
- Mismas APIs y consola que la nube
- Subredes con EC2, EBS, RDS, ECS y EKS

### Local Zones

- Extensión de la región en tu ciudad
- Internet y Direct Connect propios
- Hay que habilitarla y crear subred

### Wavelength

- Zona dentro del datacenter del operador
- Cómputo en el borde 5G del carrier
- Carrier gateway: entrada y salida móvil

## Ventajas

### Latencia

- Outposts: proceso junto a tus datos
- Local Zones: baja latencia local
- Wavelength: ultrabaja para 5G

### Continuidad AWS

- Servicios y APIs estándar de AWS
- La misma VPC se extiende a la zona
- Todo se gestiona desde la región

### Cuándo usarlas

- Outposts: datos que no salen del sitio
- Local Zones: usuarios en una ciudad
- Wavelength: apps para móviles 5G

## Desventajas

### Disponibilidad

- Wavelength: solo 5 zonas, 3 regiones
- Local Zones: pocas ciudades por región
- Outposts: sitio, potencia y capacidad

### Catálogo recortado

- Solo un subconjunto de servicios AWS
- Fargate no corre en ninguna de las tres
- En Outposts varía según la región

### Barreras de entrada

- Opt-in previo y subred específica
- Carrier IP desde un border group
- Outposts: plazo y pago por pedido

### Fin de venta Outposts

- Servidores 1U/2U ya no se venden
- Servers sin clientes nuevos: a racks
- Racks Gen1 sin pedidos desde 2027

## Fuentes

Amazon EC2 User Guide (Regions and Zones), AWS Outposts User Guide (What is AWS Outposts), páginas de producto de AWS Outposts (avisos de fin de venta), AWS Wavelength Developer Guide (What is AWS Wavelength y Available Wavelength Zones) y Amazon ECS Developer Guide (consultadas el 28-dic-2026).
