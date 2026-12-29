# AWS Global Accelerator

> Ancla mental: IP anycast fijas y la red global de AWS

![Mapa mental de AWS Global Accelerator](../mapas/aws-global-accelerator.png)

[Abrir el mapa interactivo (HTML)](../mapas/aws-global-accelerator.html){ .md-button }

## Propiedades

### Entrada fija anycast

- Dos IPv4 estáticas anycast de AWS
- Dual-stack: dos IPv4 y dos IPv6
- Puedes traer tus propias IP (BYOIP)

### Cómo enruta

- Entra a la red AWS en el edge más cercano
- Elige endpoint por salud, cercanía y pesos
- Endpoints: NLB, ALB, EC2 o Elastic IP

### Control de tráfico

- Traffic dial por grupo de endpoints
- Pesos por endpoint: 0-255, defecto 128
- Health checks automáticos y failover

### Dos tipos

- Standard: disponibilidad y rendimiento global
- Custom routing: destino exacto por IP y puerto
- TCP y UDP; termina TCP en el edge

## Ventajas

### Rendimiento

- Menos latencia y más throughput por red AWS
- Evita la congestión de internet público

### Disponibilidad

- Failover instantáneo a endpoints sanos
- IPs fijas aunque cambies de región

### Operación

- Blue/green y A/B con dials y pesos
- Preserva IP del cliente en algunos endpoints
- Compatible con zonal shift de ARC

## Desventajas

### Costes

- Fijo: $0,025/hora por acelerador
- DT-Premium por GB en dirección dominante
- Se suma al data transfer estándar

### Comportamiento

- Conexiones vivas no cambian de endpoint al fallar
- Idle timeout fijo: 340 s TCP, 30 s UDP
- Fragmentos TCP se descartan en el edge

### Alcance

- Al borrar el acelerador pierdes sus IP
- Custom routing: solo IPv4 y sin failover
- Sin endpoints sanos, enruta a todos

## Fuentes

AWS Global Accelerator Developer Guide (qué es, cómo funciona, health checks, traffic dials y pesos) y página oficial de precios, consultados el 28-dic-2026.
