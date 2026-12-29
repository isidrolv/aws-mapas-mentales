# AWS CodeArtifact

> Ancla mental: el almacén de paquetes de tu organización

![Mapa mental de AWS CodeArtifact](../mapas/aws-codeartifact.png)

[Abrir el mapa interactivo (HTML)](../mapas/aws-codeartifact.html){ .md-button }

## Propiedades

### Núcleo

- Gestión de paquetes segura y gestionada
- Almacena y comparte entre cuentas
- Sin montar servidor de artefactos

### Repositorios públicos

- Proxy de npm Registry, Maven Central, PyPI y NuGet
- Descarga paquetes públicos a demanda

### Paquetes privados

- Publica paquetes privados de tu org
- Repositorio central para toda la empresa
- Comparte entre cuentas con permisos

### Gobierno

- Flujos de aprobación con API y EventBridge
- Visibilidad de uso con CloudTrail
- Seguridad con IAM en cada paquete

### Precio

- Pagas por paquetes almacenados
- También por peticiones y datos salidos

## Ventajas

### Menos trabajo

- Sin infraestructura de repos que mantener
- Niveles de acceso por equipo y por build

### Integración

- CodeBuild tira dependencias de aquí
- Publica versiones nuevas desde tus builds

### Auditoría

- Trazas de quién usó cada paquete
- Aprobaciones antes de usar versiones

## Desventajas

### Coste

- Almacenamiento, peticiones y salida se cobran
- Cada org grande debe vigilar el volumen

### Alcance

- Los formatos de repos tienen lista cerrada
- El proxy público depende de terceros

### Complejidad

- Configurar dominios y repos lleva pasos
- EventBridge y API para aprobaciones: código

## Fuentes

Página de producto de AWS CodeArtifact (beneficios y casos de uso), consultada el 29-dic-2026.
