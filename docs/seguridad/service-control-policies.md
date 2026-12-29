# Service Control Policies (SCP)

> Ancla mental: un techo de permisos que baja por el árbol de OUs

![Mapa mental de Service Control Policies (SCP)](../mapas/service-control-policies.png)

[Abrir el mapa interactivo (HTML)](../mapas/service-control-policies.html){ .md-button }

## Propiedades

### Naturaleza

- Fijan el máximo de permisos; no conceden permisos
- Su sintaxis es casi idéntica a las políticas IAM
- Solo están disponibles con todas las funciones activas

### Herencia

- Se adjuntan al root, a OUs o a cuentas miembro
- Un permiso exige Allow explícito en cada nivel de la ruta
- Un Deny en cualquier nivel de la ruta bloquea
- Permisos efectivos: intersección de SCP, RCP e IAM

### Alcance

- Afectan a usuarios y roles de cuentas miembro
- Incluyen al usuario root de la cuenta miembro
- No afectan a la cuenta de administración
- No restringen roles vinculados a servicios

### Cuotas

- Máximo 10 SCP adjuntos por root, OU o cuenta
- Documento de hasta 10.240 caracteres
- Hasta 10.000 SCP por organización

## Ventajas

### Control central

- Un SCP en el root aplica a todas las cuentas
- Aplica guardrails por OU sin tocar cada cuenta

### Seguridad

- Limita incluso al usuario root de cuentas miembro
- Puede impedir que una cuenta abandone la organización
- Los Deny de niveles altos no se saltan con IAM local

### Gestión

- Datos de último acceso de IAM ayudan a afinar SCPs
- Admite estrategia de lista de denegación o de permiso
- Se recomienda probar en una OU pequeña antes

## Desventajas

### Riesgo de bloqueo

- Quitar FullAWSAccess sin reemplazo bloquea todo
- Un Deny en el root alcanza a toda la organización

### Listas de permiso

- Los servicios nuevos quedan fuera hasta añadirlos
- Allow amplios pueden anular restricciones más finas
- Mantener una lista blanca exige revisar cada servicio

### Mantenimiento

- Desactivar el tipo SCP borra todos los adjuntos
- Al reactivarlo solo queda FullAWSAccess por defecto
- Depurar por capas exige revisar cada nivel de la ruta

### Límites

- No otorgan permisos: sin políticas IAM no hay acceso
- No protegen la cuenta de administración
- No bloquean accesos externos por política de recursos

## Fuentes

AWS Organizations User Guide (Service control policies, SCP evaluation y cuotas) (consultadas el 28-dic-2026).
