# AWS Key Management Service (KMS)

> Ancla mental: el llavero gestionado donde viven y se auditan tus claves

![Mapa mental de AWS Key Management Service (KMS)](../mapas/aws-kms.png)

[Abrir el mapa interactivo (HTML)](../mapas/aws-kms.html){ .md-button }

## Propiedades

### Tipos de clave

- Clave gestionada por el cliente: control total
- Clave gestionada por AWS: rotación anual automática
- Clave propiedad de AWS: sin coste ni visibilidad

### Material

- Simétrica AES-256-GCM; también RSA, ECC y HMAC
- Claves multirregión comparten ID y material
- Material generado por KMS, importado o en key store

### Rotación

- Automática: cada 365 días por defecto, o de 90 a 2.560
- Solo en simétricas con material generado por KMS
- Rotación bajo demanda: hasta 25 veces por clave
- Asimétricas, HMAC y key stores propios: manual

### Cifrado

- Llaves protegidas en HSM con FIPS 140-3 nivel 3
- Las claves nunca salen de KMS sin cifrar

### Cuotas

- 100.000 claves gestionadas por Región y cuenta
- 50.000 grants y 50 alias por clave
- Eliminación: espera de 7 a 30 días, por defecto 30

## Ventajas

### Cumplimiento

- HSM validados FIPS 140-3 nivel 3
- Auditoría de uso con CloudTrail y registro de rotaciones

### Control

- Políticas de clave, IAM y grants por recurso
- Las claves multirregión descifran en otra Región
- La rotación automática no exige cambiar el código

### Integración y coste

- S3 y EBS cifran con claves KMS de tu cuenta
- 20.000 solicitudes gratis al mes por cuenta

## Desventajas

### Coste

- $1 al mes por clave gestionada, prorrateado por hora
- La 1.ª y 2.ª rotación suman $1 al mes cada una
- Las claves asimétricas no entran en el nivel gratis

### Rotación y borrado

- Las asimétricas y HMAC no tienen rotación automática
- La rotación no re-cifra los datos ya protegidos
- Borrar una clave es irreversible tras la espera

### Rendimiento

- 1.000 operaciones/s compartidas con claves RSA o ECC
- 10.000 op/s simétricas por defecto; 100.000 en us-east-1
- Superar la cuota de solicitudes produce throttling

### Diseño

- Las claves y sus cuotas son por Región
- No se puede convertir una clave regional en multirregión

## Fuentes

AWS KMS Developer Guide (conceptos, rotación, eliminación de claves, cuotas de recursos y de solicitudes) y página de precios de AWS KMS (consultadas el 28-dic-2026).
