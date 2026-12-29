# Product

<!-- impeccable:product-schema 1 -->

## Platform

web

## Users

El autor es el usuario principal: crea y consulta los mapas para estudiar y repasar.
Aun así, la colección debe ser usable por **cualquier persona que quiera aprender y
familiarizarse con AWS**, sin necesidad de contexto previo ni instrucciones del autor.
Lectura en español, en un navegador cualquiera.

## Product Purpose

Colección de infografías en forma de mapa mental handwritten sobre AWS y cloud.
Sirve para entender un servicio de un vistazo (ancla mental), repasar sus propiedades,
ventajas y desventajas en tres niveles y compartir el resultado como imagen.
El éxito es que alguien nuevo en el tema capte la idea clave en segundos y pueda
confiar en cada detalle porque tiene fuente oficial.

## Positioning

Apuntes visuales en español, con una estructura fija (Propiedades, Ventajas, Desventajas),
un ancla mental por tema y afirmaciones verificadas en la documentación oficial de AWS.
No es un curso, ni un resumen generado sin fuentes, ni documentación exhaustiva:
es la chuleta visual fiable que complementa a la documentación.

## Operating Context

- Colección mantenida localmente y preparada para publicarse como sitio de GitHub Pages.
- `index.html` es la puerta de entrada; cada mapa se abre como HTML con zoom o se comparte como PNG.
- Los mapas se crean y regeneran con el skill `infografia-mapa-mental`;
  el JSON es la fuente del contenido y MkDocs publica una página por mapa.
- Para imprimir o guardar en PDF se usa el navegador, en orientación horizontal.

## Capabilities and Constraints

- Un mapa = `<slug>.json` + `<slug>.html` + `<slug>.png` (PNG a escala 2×).
- Temas: **solo AWS y cloud** (decisión del usuario).
- Contenido en español; cada afirmación técnica debe salir de la documentación oficial
  y citarse en el pie (`footer`). Lo no verificable se omite y se comenta.
- Estructura: tres niveles bajo el nodo central (ramas, subramas, detalles); sin cuarto nivel.
- Los HTML necesitan internet para las tipografías de Google Fonts; sin conexión, cursiva genérica.
- La exportación a PNG requiere Edge o Chrome; la visualización, solo un navegador.
- El JSON de EC2 Spot vive en `examples\` del skill, no en la carpeta de la colección.

## Brand Commitments

- Voz: español claro de apuntes de estudio, directo y sin jerga innecesaria.
- Nombre de la colección en el índice: "Infografías en mapa mental".

## Evidence on Hand

- **154 mapas** en 13 categorías de AWS, con HTML y PNG (escala 2×); sus fuentes JSON
  están en la colección salvo la excepción de EC2 Spot.
- El catálogo incluye cómputo, redes, almacenamiento, bases de datos, integración,
  migración, seguridad, administración, finanzas, herramientas, IA, IoT y aplicaciones.
- El JSON fuente de `ec2-spot-instances` es el ejemplo del skill; `sources/` conserva
  una copia para reproducir la documentación en otros equipos.
- Los mapas incluyen avisos de fin de soporte o cierre a nuevos clientes cuando se conocen;
  la disponibilidad y los precios deben contrastarse con AWS antes de tomar decisiones.
- Fuentes citadas en el pie de cada mapa. No hay métricas de uso, testimonios ni audiencia externa:
  no deben inventarse.

## Product Principles

1. **Verificable o fuera.** Ninguna cifra o afirmación sin fuente oficial.
2. **Una idea ancla por mapa.** Si solo se recuerda una frase, que sea esa.
3. **Tres niveles, sin saturar.** Pocos detalles concretos por subrama; el mapa se lee de un vistazo.
4. **Local y simple.** Archivos estáticos y un script; nada de infraestructura innecesaria.
5. **Cualquier persona debe poder usarlo.** Navegación obvia, textos en español, controles accesibles.

## Accessibility & Inclusion

- Navegación por teclado con foco visible y zoom con botones y teclas (`+`, `−`, `0`).
- Respeta `prefers-reduced-motion`; imágenes con texto alternativo descriptivo.
