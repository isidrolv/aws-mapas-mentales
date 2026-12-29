# AWS Application Migration Service (MGN)

> Ancla mental: tu servidor completo, replicado y listo en EC2

![Mapa mental de AWS Application Migration Service (MGN)](../mapas/aws-application-migration-service.png)

[Abrir el mapa interactivo (HTML)](../mapas/aws-application-migration-service.html){ .md-button }

## Propiedades

### Qué hace

- Rehosting automático de servidores a EC2 nativos
- Replicación continua a nivel de bloque
- El cutover final suele durar minutos

### Fuentes admitidas

- Servidores físicos, VMware vSphere e Hyper-V
- Nubes ajenas y EC2 entre regiones o cuentas
- También de EC2-Classic a VPC

### Sistema operativo

- Windows Server y distribuciones Linux
- IPv4 e IPv6, este solo en regiones dual-stack

### Arquitectura

- Agente en cada servidor origen
- EC2 de replicación gestionado por AWS
- Instancias de prueba y de cutover bajo demanda
- Tres plantillas: replicar, lanzar y post-lanzar

### Alcance

- Destino: AZs, Local Zones y Outposts
- Agrupar servidores en aplicaciones y olas
- Los datos replicados se quedan en tu VPC
- Rebautizado como AWS Transform MGN

## Ventajas

### Downtime mínimo

- Tests no disruptivos antes del cutover
- La fuente sigue operando mientras se replica

### Sin cambios

- No hay que tocar apps ni arquitectura
- Un mismo proceso para muchas cargas

### Escala

- Operaciones en bloque a nivel de ola o app
- Migra grandes números de servidores a la vez

### Flexibilidad

- Período gratis de 90 días por servidor
- Ruta privada por VPN o Direct Connect
- Post-lanzamiento: DR, cambio de SO y licencias

## Desventajas

### Coste oculto

- Cobra EC2 y EBS aunque estés en el periodo gratis
- Pasados 90 días, se cobra por hora

### Alcance

- Solo rehosting: el refactoring va aparte
- Replicación sin agente y vCenter acaban en dic-2027

### Operación

- La instancia de cutover no recibe cambios posteriores
- Hay que prever una subred de staging en tu VPC

## Fuentes

AWS Transform MGN User Guide (qué es, terminología y regiones), AWS Transform MGN FAQs (precios, facturación y seguridad) y AWS Transform MGN pricing (consultadas el 28-dic-2026).
