# Amazon FSx

> Ancla mental: cuatro sistemas de ficheros, un servicio gestionado

![Mapa mental de Amazon FSx](../mapas/amazon-fsx.png)

[Abrir el mapa interactivo (HTML)](../mapas/amazon-fsx.html){ .md-button }

## Propiedades

### Cuatro sistemas

- Windows File Server, Lustre, NetApp ONTAP y OpenZFS
- Eliges por familiaridad o por caso de uso

### Windows File Server

- SMB 2.0 a 3.1.1 y Active Directory para autenticar
- Copias diarias con VSS, incrementales por defecto
- Single-AZ o Multi-AZ, con SSD o HDD

### Lustre

- POSIX y latencia submilisegundo para HPC y ML
- Scratch para temporal y persistente para largo plazo
- Presenta objetos de S3 como ficheros y escribe de vuelta

### NetApp ONTAP

- NFS, SMB, iSCSI y NVMe sobre el mismo sistema
- Tiering automático, deduplicación y compresión
- SnapMirror y FlexCache de NetApp

### OpenZFS

- NFS v3 a v4.2 desde Linux, Windows y macOS
- Hasta 2 millones de IOPS y snapshots instantáneos
- Multi-AZ, Single-AZ HA y Single-AZ sin HA

## Ventajas

### Sin administración

- AWS aprovisiona, parchea y hace copias por ti
- Sustituye componentes o salta al servidor de reserva

### Rendimiento

- Latencia submilisegundo y millones de IOPS
- Throughput y capacidad se ajustan por separado

### Migración sin cambios

- Mismas funciones que tu sistema de ficheros local
- Acceso desde on-premises por Direct Connect o VPN

## Desventajas

### Elegir bien

- Cada sabor cubre un caso: no hay uno para todo
- Los protocolos cambian mucho entre los cuatro

### Coste

- Factura por capacidad, IOPS, throughput y copias
- En ONTAP el throughput se cobra por MBps-mes

### Límites

- Lustre scratch no replica: se pierde si falla el servidor
- Windows File Server exige unirlo a Active Directory
- OpenZFS sin HA se recupera en unos 30 minutos

## Fuentes

página de producto Amazon FSx y guías de FSx for Windows File Server, FSx for Lustre, FSx for NetApp ONTAP y FSx for OpenZFS (consultadas el 29-dic-2026).
