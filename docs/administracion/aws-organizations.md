# AWS Organizations

> Ancla mental: muchas cuentas, una gobernanza y una factura

![Mapa mental de AWS Organizations](../mapas/aws-organizations.png)

[Abrir el mapa interactivo (HTML)](../mapas/aws-organizations.html){ .md-button }

## Propiedades

### Estructura

- Agrupa cuentas en OUs
- Crea cuentas por API, CLI o SDK
- Facturación consolidada en una sola

### Políticas

- SCPs limitan el máximo permiso posible
- No otorgan permisos por sí mismas
- RCPs protegen el uso de recursos

### Servicios integrados

- GuardDuty, Config y CloudTrail centralizados
- Compartir recursos con AWS RAM
- Delegar administración a cuentas

### Alcance de SCPs

- Solo afectan a cuentas miembro
- No afectan a la management account
- Tampoco a roles service-linked

## Ventajas

### Gobierno a escala

- Políticas por OU, no cuenta a cuenta
- CloudTrail que miembros no pueden apagar

### Coste y visión

- Una factura para toda la organización
- Gratis: pagas solo los recursos

### Seguridad

- Root también queda limitado por SCP
- Acceso central para el equipo de seguridad

## Desventajas

### Riesgo de bloqueo

- Una SCP mal puesta puede dejarte fuera
- Prueba en OUs pequeñas primero
- Quitar FullAWSAccess sin sustituto rompe todo

### Operación

- Management account paga todo el uso
- La factura no refleja tus OUs
- Desactivar SCPs pierde los adjuntos previos

### Alcance

- SCPs exigen todas las funciones activadas
- No sustituyen a las políticas IAM
- Sin efecto en usuarios externos a la org

## Fuentes

AWS Organizations User Guide (qué es, características, SCPs, facturación y precios), consultada el 28-dic-2026.
