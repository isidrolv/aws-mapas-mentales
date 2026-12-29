# EC2 Instance Store

> Ancla mental: disco local del host que muere con la instancia

![Mapa mental de EC2 Instance Store](../mapas/ec2-instance-store.png)

[Abrir el mapa interactivo (HTML)](../mapas/ec2-instance-store.html){ .md-button }

## Propiedades

### Naturaleza

- Almacenamiento de bloques efímero en el host
- Discos físicos pegados a la máquina de la instancia
- Se expone como bloques ephemeral0 a ephemeral23
- Cada tipo de instancia decide tamaño y número de discos

### Ciclo de vida

- Solo se monta al lanzar la instancia, no después
- No se puede desmontar y mover a otra instancia
- Existe solo mientras la instancia sigue en marcha

### Persistencia

- Sobrevive a un reinicio de la instancia o del sistema
- Al borrar, se hace con borrado criptográfico
- No deja rastro al crear una AMI basada en EBS

### Coste

- Sin cargo extra: va incluido en el precio de la instancia
- El tipo de instancia define si existe o no

## Ventajas

### Coste

- No añade ni un céntimo a la factura de la instancia
- Ideal para cachés, buffers y trabajo intermedio

### Rendimiento

- Local al host: sin red ni cola de EBS de por medio
- Apta para datos que se replican en la flota
- Conviene para sitios web equilibrados en varias instancias

### Sencillez

- No hay que gestionar volúmenes separados ni snapshots
- Listo para uso tras formatearlo y montarlo

## Desventajas

### Riesgo de pérdida

- Apagar la instancia borra sus datos para siempre
- Un cambio de tipo de instancia pierde los datos
- Si el disco falla, se pierde todo lo que tenía

### Limitaciones

- No genera snapshots: no hay copia del dato
- No sirve para datos que deben conservarse
- Hay que copiar a EBS, S3 o EFS si quieres retenerlo

### Tamaño fijo

- El tamaño viene fijado por el tipo de instancia
- No todos los tipos de instancia la traen

## Fuentes

Amazon EC2 User Guide (Instance store temporary block storage for EC2 instances y Data persistence for Amazon EC2 instance store volumes) (consultadas el 28-dic-2026).
