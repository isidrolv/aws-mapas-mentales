# AWS Firewall Manager

> Ancla mental: una política de firewall para toda la organización

![Mapa mental de AWS Firewall Manager](../mapas/aws-firewall-manager.png)

[Abrir el mapa interactivo (HTML)](../mapas/aws-firewall-manager.html){ .md-button }

## Propiedades

### Qué administra

- WAF, Shield Advanced, Network Firewall y DNS Firewall
- También grupos de seguridad y ACL de red de VPC
- Firewalls de terceros: Palo Alto y Fortinet

### Políticas y alcance

- Una política por tipo; puedes crear varias
- Alcance por cuenta, por OU o por etiquetas
- Se aplica sola a cuentas y recursos nuevos

### Administradores

- Un administrador por defecto y hasta 9 más
- Alcance por cuentas, Regiones y tipos de política
- La cuenta de administración crea el administrador

### Cumplimiento

- Estado de cumplimiento por cuenta y por recurso
- Puedes auditar o remediar lo no conforme
- Integra los hallazgos con Security Hub CSPM

## Ventajas

### A escala

- Configuras la protección una vez para toda la organización
- Protege todos los recursos de un tipo o con una etiqueta
- No repites la política en cada cuenta

### Control

- Ves qué recursos incumplen y por qué
- Suscribe cuentas nuevas a Shield Advanced
- Delegas administración por OU o por tipo

### Coste

- Incluido sin coste si tienes Shield Advanced
- Se paga por política y Región, no por cuenta

## Desventajas

### Requisitos

- Exige Organizations con todas las funciones activas
- Exige AWS Config en cada cuenta y Región
- Las reglas de Config que crea se pagan aparte

### Coste

- $100 al mes por política en la mayoría de Regiones
- Se suman WAF, Network Firewall y Config
- En algunas Regiones la política supera los $100

### Límites

- 50 políticas por organización y Región
- 20 OUs y hasta 2.500 cuentas por política
- No quita protecciones al salir del alcance sin tu permiso
- WAF Classic llegó a fin de soporte el 7-oct-2026

## Fuentes

AWS WAF, AWS Firewall Manager and AWS Shield Advanced Developer Guide (Firewall Manager, requisitos previos, tipos de política, alcance, administradores, cumplimiento y cuotas), página de precios de AWS Firewall Manager y AWS General Reference (servicios en cierre total) (consultadas el 29-dic-2026).
