# AWS Client VPN

> Ancla mental: acceso remoto de usuarios a redes de AWS

![Mapa mental de AWS Client VPN](../mapas/aws-client-vpn.png)

[Abrir el mapa interactivo (HTML)](../mapas/aws-client-vpn.html){ .md-button }

## Propiedades

### Acceso remoto

- VPN gestionada para usuarios individuales
- Un cliente compatible con OpenVPN inicia la sesión
- Conecta con recursos de AWS y redes locales

### Autenticación

- Admite certificados y autenticación federada
- Puede integrarse con Active Directory
- Las conexiones emplean TLS

### Red y rutas

- El endpoint concentra las sesiones de clientes
- Puede asociarse a subredes de una VPC
- Las rutas indican a qué redes dirigir tráfico

### Autorización y registro

- Las reglas limitan qué usuarios acceden a una red
- Puede registrar eventos de conexión
- El portal permite descargar cliente y configuración

## Ventajas

### Menos administración

- AWS gestiona el servicio de acceso remoto
- La capacidad escala con los usuarios conectados

### Una conexión

- Permite acceso a AWS y a recursos locales
- Se integra con VPC y Directory Service

### Visibilidad operativa

- Permite supervisar sesiones de cliente
- El administrador puede terminar conexiones activas

## Desventajas

### Configuración inicial

- Por defecto no hay reglas de autorización
- Cada usuario necesita configuración de cliente

### Coste de conexión

- Se cobra por asociación de endpoint y conexión
- El registro en CloudWatch puede generar cargos

### Alcance de red

- Las rutas y grupos de seguridad deben configurarse
- No sustituye una VPN entre dos sedes

## Fuentes

Fuente: AWS Client VPN Administrator Guide, https://docs.aws.amazon.com/vpn/latest/clientvpn-admin/what-is.html (29-dic-2026).
