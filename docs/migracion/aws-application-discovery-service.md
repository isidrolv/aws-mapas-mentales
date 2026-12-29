# AWS Application Discovery Service

> Ancla mental: el inventario de tu centro de datos antes de migrar

![Mapa mental de AWS Application Discovery Service](../mapas/aws-application-discovery-service.png)

[Abrir el mapa interactivo (HTML)](../mapas/aws-application-discovery-service.html){ .md-button }

## Propiedades

### Qué recopila

- Uso y configuración de servidores y bases locales
- Datos de CPU, RAM y disco de cada servidor
- Conexiones de red entre servidores

### Sin agente

- OVA que se despliega en VMware vCenter
- No ve procesos ni conexiones dentro de cada VM
- Recoge datos cada 60 minutos aprox.

### Con agente

- Se instala en cada VM o servidor físico
- Windows y Linux; datos cada 15 segundos
- Sí captura procesos en ejecución y series temporales

### Datos en Migration Hub

- Todo se guarda en la región de inicio de Migration Hub
- Agrupa servidores en aplicaciones y ve recomendaciones EC2

### Bases de datos

- Módulo para Oracle, SQL Server, MySQL y PostgreSQL
- Usa LDAP de Active Directory para inventariar

## Ventajas

### Sin coste

- El servicio no se cobra; solo los recursos que uses
- El Agentless Collector se ofrece sin coste

### Planificación

- Exporta datos a Excel, Athena o QuickSight
- Sirve para calcular el coste en AWS con tu propio modelo

### Varios métodos

- Agente, sin agente o importación por fichero
- Admite datos de socios de AWS Partner Network

## Desventajas

### Retirada

- Cerrado a clientes nuevos desde el 7-nov-2025
- Se retira el 31-mar-2027; alternativa AWS Transform

### Discovery Connector

- Su soporte terminó el 17-nov-2025
- Solo queda el histórico; usa el Agentless Collector

### Límites

- Sin agente solo cubre VMware, no servidores físicos
- Los datos solo se guardan en la región de inicio
- No descubre nada en AWS: es para on-premises

## Fuentes

Application Discovery Service User Guide (qué es, Agentless Collector, Discovery Agent y cambio de disponibilidad), blog de deprecación del Discovery Connector y AWS Prescriptive Guidance (consultadas el 29-dic-2026).
