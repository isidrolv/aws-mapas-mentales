# Amazon EC2

> Ancla mental: servidores virtuales bajo tu control total

![Mapa mental de Amazon EC2](../mapas/amazon-ec2.png)

[Abrir el mapa interactivo (HTML)](../mapas/amazon-ec2.html){ .md-button }

## Propiedades

### Qué es

- Servidores virtuales bajo demanda en la nube
- Eliges tipo de instancia, SO y almacenamiento
- Consola, CLI, SDK, API o CloudFormation

### Tipos de instancia

- Familias de uso general, cómputo y memoria
- También optimizadas en almacenamiento y GPU
- El nombre indica familia, generación y tamaño
- Las series T suben de CPU con créditos

### AMI

- Plantilla con SO y software para arrancar
- De AWS, públicas, compartidas o Marketplace
- Ligada a región, SO, arquitectura y raíz

### Claves y cortafuegos

- AWS guarda la clave pública; la privada, tú
- La privada descifra la contraseña de Windows
- Security group: cortafuegos por instancia
- Con estado: se evalúan todas las reglas

### Metadatos

- Datos de la instancia, solo desde dentro
- Endpoint 169.254.169.254 (servicio IMDS)
- User data: script que corre al arrancar

## Ventajas

### Control

- Control total del sistema operativo
- Escalar: añadir o quitar capacidad
- Session Manager: shell sin usar claves

### AMI reutilizables

- Una AMI lanza muchas instancias iguales
- Copias la AMI a otra región y despliegas
- Compartes tu AMI con otras cuentas

### Hibernación

- Reanuda los procesos donde iban
- Precalienta apps de arranque lento

## Desventajas

### Gestión IaaS

- Parchear el SO y el software es cosa tuya
- La clave privada perdida no se recupera
- Cambiar de tipo de instancia exige pararla

### Ciclo de vida

- Tras stop/start la IP pública cambia
- Hibernar guarda la RAM en EBS, que se paga
- Terminate es irreversible: borra el raíz

### Metadatos

- User data no es lugar para secretos
- IMDSv2 añade token frente a SSRF

## Fuentes

Amazon EC2 User Guide (What is Amazon EC2, instance types, AMIs, key pairs, security groups, instance metadata, lifecycle e hibernación) y Amazon EC2 Instance Types Guide (consultadas el 28-dic-2026).
