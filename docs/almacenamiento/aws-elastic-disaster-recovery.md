# AWS Elastic Disaster Recovery

> Ancla mental: tu centro de datos replicado en AWS, listo para arrancar

![Mapa mental de AWS Elastic Disaster Recovery](../mapas/aws-elastic-disaster-recovery.png)

[Abrir el mapa interactivo (HTML)](../mapas/aws-elastic-disaster-recovery.html){ .md-button }

## Propiedades

### Qué hace

- Réplica continua a nivel de bloque hacia AWS
- Recupera servidores locales o de otras nubes
- Convierte los servidores para arrancar nativos en AWS

### Área de staging

- Los datos van a una subred de tu cuenta y región
- Almacenamiento barato y cómputo mínimo para replicar

### Puntos en el tiempo

- Snapshot cada 10 min la última hora y cada hora 24 h
- Uno al día durante 7 días por defecto
- La retención diaria se ajusta de 1 a 365 días

### Recuperación y vuelta

- Lanzas instancias de recuperación en minutos
- Eliges el último estado o un punto anterior
- Puedes replicar de vuelta al sitio principal

### Agente

- AWS Replication Agent en cada servidor origen
- Solo 64 bits; arm64 únicamente de AWS a AWS
- Máximo 63 volúmenes y 16 TiB por volumen

## Ventajas

### Objetivos de recuperación

- RPO típico de segundos y RTO de 5 a 20 minutos
- Datos siempre al día, sin ventana de copia

### Pruebas sin riesgo

- Los drills no afectan al origen ni a la réplica
- Usan los mismos ajustes y snapshots que la recuperación

### Coste bajo

- Tarifa plana por servidor replicado: $0,028/hora
- Solo pagas cómputo completo al lanzar instancias

## Desventajas

### Requisitos

- El agente necesita 300 MB de RAM y 4 GB en raíz
- En Windows hay que desactivar BitLocker
- Si cambia la MAC, se detiene la réplica

### Límites

- 300 servidores replicando por cuenta
- 100 servidores por trabajo de recuperación
- Lo que está en memoria no se replica hasta escribirse

### Coste y riesgo

- La tarifa no incluye EBS, EC2 ni snapshots
- Los drills crean recursos que se facturan hasta borrarlos
- Si borran tus snapshots, solo queda el último estado

## Fuentes

AWS Elastic Disaster Recovery User Guide (qué es, conceptos, política PIT, drills, requisitos del agente y cuotas) y AWS Elastic Disaster Recovery pricing (consultadas el 29-dic-2026).
