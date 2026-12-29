# AWS Secrets Manager

> Ancla mental: credenciales fuera del código que rotan solas

![Mapa mental de AWS Secrets Manager](../mapas/aws-secrets-manager.png)

[Abrir el mapa interactivo (HTML)](../mapas/aws-secrets-manager.html){ .md-button }

## Propiedades

### Qué guarda

- Credenciales de BD, claves de API, tokens OAuth y más
- Sustituye secretos escritos en código o archivos
- Incluye rotación integrada y versionado del valor

### Rotación

- Automática por horario con rotación gestionada o Lambda
- La Lambda ejecuta 4 pasos: crear, guardar, probar, cerrar
- RDS, Aurora, Redshift y Cognito ofrecen rotación gestionada

### Versiones

- Etiquetas de versión: AWSCURRENT y AWSPREVIOUS
- Hasta 100 versiones por secreto; 20 etiquetas
- Valor cifrado de hasta 65.536 bytes

### Réplica y borrado

- Replicación multirregión con secreto primario y réplicas
- Borrado diferido con ventana de recuperación de 7 a 30 días

### Cuotas

- 500.000 secretos por Región y cuenta
- GetSecretValue: hasta 10.000 solicitudes por segundo
- Política de recurso: máximo 20.480 caracteres

## Ventajas

### Seguridad

- Cifrado en reposo con KMS, con clave propia o de AWS
- Control de acceso con políticas IAM y de recurso
- Los accesos quedan registrados en CloudTrail

### Automatización

- Elimina credenciales fijas del código y las imágenes
- La rotación actualiza el secreto y la base a la vez
- AWSPREVIOUS permite volver al valor anterior

### Alcance y coste

- La rotación gestionada no usa ni cobra una Lambda
- Sin cargo por secretos marcados para eliminar

## Desventajas

### Coste

- $0,40 por secreto al mes, prorrateado por horas
- $0,05 por cada 10.000 llamadas a la API
- Cada réplica regional se factura como otro secreto
- Clave KMS propia y Lambda de rotación se cobran aparte

### Rotación

- La rotación por Lambda requiere código y permisos
- Si un paso de rotación falla, Secrets Manager reintenta

### Límites

- Escribir demasiado seguido agota las 100 versiones
- No puedes borrar el primario mientras tenga réplicas
- Sin permiso KMS no se puede leer ni replicar el secreto

### Operación

- El borrado permanente es asíncrono y sin plazo fijo
- Al programar borrado no se puede leer el valor

## Fuentes

AWS Secrets Manager User Guide (introducción, rotación, réplica, eliminación y cuotas) y página de precios de AWS Secrets Manager (consultadas el 28-dic-2026).
