# AWS CodeBuild

> Ancla mental: compilación gestionada; pagas por minuto de build

![Mapa mental de AWS CodeBuild](../mapas/aws-codebuild.png)

[Abrir el mapa interactivo (HTML)](../mapas/aws-codebuild.html){ .md-button }

## Propiedades

### Núcleo

- Compila código y pasa tests unitarios
- Produce artefactos listos para desplegar
- Servicio de build totalmente gestionado

### Entornos

- Entornos preempaquetados: Maven, Gradle y más
- Personalizable con tus propias herramientas

### Ejecución

- Se lanza desde consola, CLI o SDK
- Se añade a CodePipeline como acción de build
- Escala solo con la cola de builds

### Consola

- Buscador de recursos con la tecla /
- Solo ves recursos con permiso

### Modelo

- Bajo demanda: sin aprovisionar servidores
- Pagas por minuto de compilación consumido

## Ventajas

### Sin servidores

- Nada que parchear ni mantener tú
- Escalado automático en picos de builds

### Rapidez

- Apunta a tu script y primer build en marcha
- Entornos listos para los lenguajes top

### Pago

- Solo pagas los minutos que consumes
- Sin coste de infraestructura ociosa

## Desventajas

### Coste

- Cada minuto de build se factura
- Colas largas = facturas largas

### Control

- Menos control que un servidor propio
- Los entornos custom requieren mantenimiento

### Acoplamiento

- Brilla integrado en CodePipeline
- Debes configurar el acceso a la fuente de código

## Fuentes

AWS CodeBuild User Guide (qué es, beneficios y precios), consultada el 29-dic-2026.
