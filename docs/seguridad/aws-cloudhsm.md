# AWS CloudHSM

> Ancla mental: tu propio HSM en la nube, con claves que solo tú tocas

![Mapa mental de AWS CloudHSM](../mapas/aws-cloudhsm.png)

[Abrir el mapa interactivo (HTML)](../mapas/aws-cloudhsm.html){ .md-button }

## Propiedades

### Clústeres y HSM

- Clúster de HSM sincronizados dentro de tu VPC
- De 1 a 28 HSM repartidos en varias zonas
- Modos FIPS y no FIPS; el modo no se cambia después

### Cumplimiento

- HSM de propósito general y de un solo inquilino
- FIPS 140-2 nivel 3 o FIPS 140-3 nivel 3 en modo FIPS
- Cumple PCI DSS, PCI PIN y PCI-3DS

### Claves y usuarios

- Generas, importas, exportas y usas tus propias claves
- La autenticación ocurre en el HSM, no en IAM
- El plano de datos va cifrado de extremo a extremo

### Integración

- PKCS#11, JCE, CNG y KSP para migrar tus apps
- Copias de seguridad automáticas del clúster
- Se combina con KMS mediante key stores de CloudHSM

## Ventajas

### Control total

- AWS no ve tus claves ni tu plano de datos
- Eliges algoritmos, longitudes y tipos de clave
- Puedes descargar el procesamiento SSL/TLS

### Casos de uso

- Firma de documentos y claves privadas de una CA
- HMAC, CMAC y cifrado transparente de bases de datos
- Números aleatorios generados en HSM que tú controlas

### Operación

- Dos HSM en dos zonas: alta disponibilidad automática
- AWS gestiona firmware, salud y reemplazos

## Desventajas

### Responsabilidad

- Tú gestionas usuarios, claves y aplicaciones
- AWS no puede recuperar claves si pierdes credenciales
- Más responsabilidad que con un servicio gestionado

### Coste

- Pago por hora por cada HSM, sin coste inicial
- No hay nivel gratuito ni precios reservados
- La transferencia de red se cobra aparte

### Límites

- 4 clústeres y 6 HSM por cuenta y Región por defecto
- 16.666 claves y 1.024 usuarios por clúster hsm2m

### Migración

- hsm1.medium llegó a fin de soporte el 31-mar-2026
- Migrar a hsm2m deja el clúster en escritura limitada

## Fuentes

AWS CloudHSM User Guide (qué es, clústeres, modos FIPS y no FIPS, claves, usuarios, casos de uso, cuotas, avisos de deprecación y migración a hsm2m.medium) y AWS CloudHSM FAQs (consultadas el 29-dic-2026).
