# AWS Directory Service

> Ancla mental: directorios para identidades y aplicaciones en AWS

![Mapa mental de AWS Directory Service](../mapas/aws-directory-service.png)

[Abrir el mapa interactivo (HTML)](../mapas/aws-directory-service.html){ .md-button }

## Propiedades

### Directorio gestionado

- Managed Microsoft AD usa Active Directory real
- AWS supervisa y recupera el directorio
- Admite extensiones de esquema y grupos

### Conector AD

- AD Connector conecta con el AD local
- Reenvía la autenticación al directorio local
- No requiere sincronizar el directorio

### Directorio simple

- Simple AD es compatible con AD mediante Samba 4
- Incluye cuentas, grupos y políticas de grupo
- Es un directorio independiente en la nube

### Aplicaciones compatibles

- Managed AD se integra con WorkSpaces
- Identity Center puede usar Managed AD
- Permite unir instancias EC2 al dominio

## Ventajas

### Identidad existente

- Reutiliza credenciales de un AD local
- La confianza permite conectar directorios

### Operación gestionada

- AWS realiza instantáneas diarias
- Admite controladores de dominio adicionales

### Opciones distintas

- Elige un proxy o un directorio propio
- Standard y Enterprise atienden distintas escalas

## Desventajas

### Límites de Simple AD

- Simple AD no admite relaciones de confianza
- Simple AD no admite MFA ni extensiones de esquema

### Dependencia local

- AD Connector depende del directorio local
- Los usuarios y contraseñas se administran allí

### Compatibilidad

- Simple AD no es Microsoft AD completo
- AD Connector y Simple AD no admiten RDS SQL Server

## Fuentes

Fuente: AWS Directory Service Administration Guide, https://docs.aws.amazon.com/directoryservice/latest/admin-guide/what\_is.html (29-dic-2026).
