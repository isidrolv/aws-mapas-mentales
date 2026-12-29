# IAM Permission Sets

> Ancla mental: un permiso escrito una vez, replicado en cada cuenta

![Mapa mental de IAM Permission Sets](../mapas/iam-permission-sets.png)

[Abrir el mapa interactivo (HTML)](../mapas/iam-permission-sets.html){ .md-button }

## Propiedades

### Definición

- Plantilla con una o más políticas de IAM
- Vive en IAM Identity Center, no en cada cuenta
- Se adopta como rol IAM en cada cuenta asignada

### Construcción

- Predefinido: una política gestionada de AWS
- Personalizado: políticas de AWS, propias o inline
- Admite permissions boundary en la plantilla

### Sesiones

- Sesión en cuenta: 1 hora por defecto, máximo 12
- Sesión del portal: 8 horas por defecto
- La sesión del portal admite hasta 90 días

### Límites

- Hasta 3.500 permission sets por instancia
- Hasta 500 permission sets por cuenta
- Hasta 251 políticas gestionadas o propias por set
- Una sola política inline de hasta 32.768 bytes

## Ventajas

### Escala

- Defines el permiso una vez y lo asignas a muchas cuentas
- Asignas por usuario o grupo, no cuenta por cuenta

### Mínimo privilegio

- Permite roles por función: admin, lectura, base de datos
- Un usuario puede tener varios permission sets
- Puedes acotar con permisos predefinidos primero

### Mantenimiento

- Al editar la plantilla, AWS actualiza los roles
- Se gestiona por consola, CLI, API o CloudFormation
- Sin coste extra: IAM Identity Center no se cobra

## Desventajas

### Alcance limitado

- Solo funciona con instancia de organización
- No define trust policies ni etiquetas de rol
- Para eso existe account access manager de IAM

### Aprovisionamiento

- Los cambios se propagan cuenta a cuenta
- Cada cuenta actualiza un solo rol a la vez
- Aprovisionar en lote cubre hasta 3.500 cuentas

### Cuotas heredadas

- Cuentan las cuotas de IAM de cada cuenta
- Añadir más de 20 políticas gestionadas exige subir cuota
- Máximo 100 grupos asignados por set y cuenta

### Operación

- Los roles los controla el servicio, no tu equipo
- No es un directorio para clientes externos de tu app
- Muchos sets llenan el portal y exigen elegir bien

## Fuentes

AWS IAM Identity Center User Guide (permission sets, cuotas y sesiones) y AWS IAM Identity Center FAQs (consultadas el 28-dic-2026).
