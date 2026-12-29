# AWS Resource Access Manager (RAM)

> Ancla mental: comparte recursos entre cuentas sin duplicarlos

![Mapa mental de AWS Resource Access Manager (RAM)](../mapas/aws-ram.png)

[Abrir el mapa interactivo (HTML)](../mapas/aws-ram.html){ .md-button }

## Propiedades

### Recurso compartido

- Un resource share agrupa recursos y destinatarios
- La cuenta propietaria conserva el recurso
- Una subred VPC puede compartirse entre cuentas

### Destinatarios

- Comparte con cuentas de AWS específicas
- También con una organización o unidad organizativa
- Algunos tipos admiten roles y usuarios IAM

### Permisos gestionados

- Cada tipo compartido usa permisos gestionados
- El consumidor necesita los permisos IAM adecuados
- Las políticas SCP de la cuenta siguen aplicando

### Ámbito regional

- Los recursos regionales se comparten en su región
- También admite tipos de recursos globales
- CloudTrail registra actividad de recursos compartidos

## Ventajas

### Menos duplicación

- Un recurso puede servir a varias cuentas
- Reduce el trabajo de mantener copias

### Gobierno central

- La organización se comparte sin listar cuentas
- El propietario ve qué principales tienen acceso

### Modelo de coste

- RAM no cobra por crear recursos compartidos
- El uso se factura según el servicio propietario

## Desventajas

### Tipos compatibles

- Solo se comparten tipos admitidos por RAM
- No todos admiten compartir con usuarios o roles

### Acceso externo

- Fuera de la organización puede requerirse invitación
- El destinatario debe aceptar cuando corresponda

### Responsabilidad IAM

- Compartir no elimina los controles IAM
- Los recursos regionales permanecen en su región

## Fuentes

Fuente: AWS RAM User Guide, https://docs.aws.amazon.com/ram/latest/userguide/what-is.html (29-dic-2026).
