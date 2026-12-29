# AWS Cloud9

> Ancla mental: un IDE completo viviendo en tu navegador

![Mapa mental de AWS Cloud9](../mapas/aws-cloud9.png)

[Abrir el mapa interactivo (HTML)](../mapas/aws-cloud9.html){ .md-button }

## Propiedades

### IDE

- IDE que se abre en el navegador web
- Editor con resaltado y formato por lenguaje
- Depuradores integrados por lenguaje
- Temas y atajos configurables

### Terminal

- Terminal integrada para ejecutar comandos
- Corre comandos AWS CLI dentro del IDE

### Entornos

- Entorno EC2 creado y gestionado por Cloud9
- Amazon Linux o Ubuntu de serie
- Entorno SSH en tu propio servidor Linux
- Paquetes listos: Git, Docker, Node.js, Python

### Colaboración

- Varios usuarios editan a la vez en tiempo real
- Tus archivos viven en la nube, no en tu PC

### Estado

- Cerrado a nuevos clientes desde 25-jul-2024
- Clientes actuales siguen usándolo normal

## Ventajas

### Sin instalación

- Nada que instalar en tu máquina
- Onboarding de desarrolladores más rápido

### Credenciales

- Credenciales temporales gestionadas por AWS
- Sin claves permanentes dentro del entorno
- La CLI queda configurada automáticamente

### Serverless y CDK

- Punta a Lambda, API Gateway y serverless
- Soporta el AWS CDK desde el propio IDE

### Múltiples entornos

- Un entorno por proyecto, a la carta
- Cambia de computadora y sigue donde ibas

## Desventajas

### Cierre

- Las cuentas nuevas no pueden usarlo
- AWS no planea añadir nuevas funciones
- Migración recomendada: Toolkits o CloudShell

### Coste

- La instancia EC2 subyacente se factura
- Al migrar, borra tus instancias EC2 viejas

### Entornos SSH

- En SSH tú configuras todo el servidor
- SSH: sin credenciales gestionadas
- Sin AWS Toolkit ni panel Git en SSH

### Operación

- Mantienes la instancia: parches y updates
- Necesita conexión: sin red no hay IDE
- En subred privada no valen credenciales temporales

## Fuentes

AWS Cloud9 User Guide (What is AWS Cloud9?, EC2 environments compared with SSH environments) y blog AWS DevOps and Developer Productivity: How to migrate from AWS Cloud9 to AWS IDE Toolkits or AWS CloudShell (25-jul-2024) (consultadas el 29-dic-2026).
