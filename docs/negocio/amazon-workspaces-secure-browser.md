# Amazon WorkSpaces Secure Browser

> Ancla mental: navegador remoto aislado para recursos web

![Mapa mental de Amazon WorkSpaces Secure Browser](../mapas/amazon-workspaces-secure-browser.png)

[Abrir el mapa interactivo (HTML)](../mapas/amazon-workspaces-secure-browser.html){ .md-button }

## Propiedades

### Navegador remoto

- Servicio de navegador gestionado en la nube
- El contenido web se procesa aislado en AWS
- Se usa desde el navegador que ya tiene el usuario

### Acceso a aplicaciones

- Facilita acceso a sitios privados y apps SaaS
- No exige instalar un cliente especializado
- Cada sesión usa un navegador actualizado

### Controles de sesión

- Admite reglas para permitir o bloquear URL
- Controla portapapeles, archivos e impresión
- Puede restringir redes o dispositivos de acceso

### Estado del servicio

- Antes se llamaba Amazon WorkSpaces Web
- Cerró a clientes nuevos el 29-oct-2026
- Los clientes existentes pueden seguir utilizándolo

## Ventajas

### Aislamiento web

- El contenido se transmite desde un entorno remoto
- Ayuda a reducir la exposición del dispositivo local

### Gestión simplificada

- AWS gestiona capacidad e imágenes del navegador
- Evita mantener infraestructura de navegador propia

### Acceso controlado

- Permite aplicar políticas de navegación por sesión
- Facilita acceso a sitios internos y servicios SaaS

## Desventajas

### Cierre a altas

- Los clientes nuevos ya no pueden contratarlo
- AWS documenta alternativas para la migración

### Dependencia de red

- La sesión requiere transmitir contenido al navegador
- La experiencia depende de la conexión del usuario

### Alcance de uso

- Está diseñado para cargas de trabajo web
- No equivale a un escritorio virtual completo

## Fuentes

Fuente: WorkSpaces Secure Browser Administration Guide, https://docs.aws.amazon.com/workspaces-web/latest/adminguide/what-is-workspaces-secure-browser.html (29-dic-2026).
