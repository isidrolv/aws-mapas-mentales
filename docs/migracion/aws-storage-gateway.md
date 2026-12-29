# AWS Storage Gateway

> Ancla mental: tu app local usando el storage de la nube

![Mapa mental de AWS Storage Gateway](../mapas/aws-storage-gateway.png)

[Abrir el mapa interactivo (HTML)](../mapas/aws-storage-gateway.html){ .md-button }

## Propiedades

### Qué es

- Puente entre apps locales y storage de AWS
- Se instala como VM o como instancia EC2
- VMware, Hyper-V o KVM como virtualizadores

### File Gateway

- Comparte S3 como carpeta SMB o NFS
- Variante FSx para Windows en la nube

### Volume Gateway

- Volúmenes de bloque expuestos por iSCSI
- Los datos viven en S3 o se migran a EBS
- Dos arquitecturas: en caché y almacenada

### Tape Gateway

- Cintas virtuales para apps de backup
- Almacena en S3 o en S3 Glacier
- Reemplaza cintas físicas sin tocar el backup
- Caché local de cintas para latencia baja

### Seguridad

- Cifrado y registro de auditoría incluidos
- Soporta almacenamiento WORM

## Ventajas

### Acceso

- Apps locales sin cambiar flujos de usuario
- Latencia baja con el dato caliente en local

### Elasticidad

- Almacenamiento prácticamente ilimitado
- No exige comprar nuevo hardware de storage

### Coste

- Primeros 100 GB al mes gratis por cuenta
- Tape Gateway con tope de $125 al mes por gateway
- Traslado a la VM en EC2 de la misma región: gratis

### Operación

- Backup de SQL, Oracle y SAP directo a S3
- Ideal para alimentar data lakes

## Desventajas

### Operación

- Tú despliegas y mantienes la VM del gateway
- Cada tipo de gateway cubre un caso distinto

### Costes

- CloudWatch, si se configura, añade cargos
- El uso de EC2 para el gateway se paga aparte

### Requisitos

- Volume exige iSCSI en tus servidores
- File necesita buckets S3 como almacén

## Fuentes

AWS Storage Gateway documentation (overview, tipos de gateway y conceptos) y AWS Storage Gateway pricing (consultadas el 28-dic-2026).
