# AWS Certificate Manager (ACM)

> Ancla mental: certificados TLS gestionados y renovados solos

![Mapa mental de AWS Certificate Manager (ACM)](../mapas/aws-certificate-manager.png)

[Abrir el mapa interactivo (HTML)](../mapas/aws-certificate-manager.html){ .md-button }

## Propiedades

### Públicos

- Los certificados públicos no cuestan nada
- Vigencia de 198 días desde febrero de 2026
- Claves: RSA 2048 o ECDSA 256 y 384 bits

### Renovación

- Se renueva sola 45 días antes de expirar
- Requiere estar en uso y conservar el registro DNS
- Si falla, avisa a 30, 15, 7, 3 y 1 días de la expiración

### Exportables

- Desde 2025 puedes exportar certificado y clave privada
- Cuestan $7 por dominio y $79 por comodín
- Los creados antes del 17-jun-2025 no se pueden exportar

### Integración

- Funciona con ALB, CloudFront y API Gateway sin coste
- También soporta el protocolo ACME para clientes propios

## Ventajas

### Coste

- El exportable sale más barato tras la nueva vigencia
- Sin CA externa: no firmas contratos ni anualidades

### Operación

- Ni vigilar fechas ni volver a firmar dominios
- Elimina el riesgo de un certificado caducado

### Flexibilidad

- Centraliza la gestión de certificados de todo el stack
- Sirve dentro de AWS y en servidores locales

## Desventajas

### Regiones

- Cada certificado vive en una región y no viaja
- CloudFront exige el certificado en us-east-1
- Para otra región hay que pedir un certificado nuevo

### Vigencia

- Con 198 días, cada renovación que falla duele más
- Si el CNAME se quita, expira en menos de 7 meses

### Limitaciones

- Los certificados importados no se renuevan solos
- La validación por email exige dominos accesibles
- ACME: la renovación la gestiona el cliente, no ACM

### Claves

- Si no eliges exportable, la clave queda atrapada en ACM
- La clave privada exportada te toca protegerla tú

## Fuentes

AWS Certificate Manager User Guide (certificados públicos, renovación gestionada y certificados exportables), FAQs de AWS Certificate Manager, página de precios de ACM y avisos de AWS What's New de febrero de 2026 (consultadas el 28-dic-2026).
