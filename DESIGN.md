---
name: Infografías en mapa mental
description: Apuntes visuales handwritten de AWS en un cuaderno de campo digital.
colors:
  paper: "#fbf8f0"
  desk: "#e6e0d1"
  card-paper: "#fffdf6"
  paper-line: "#c8dbed"
  margin-red: "#f0a39a"
  ink: "#2d2a32"
  ink-soft: "#5b5566"
  accent-link: "#2f6fb2"
  accent-link-hover: "#174a7d"
  marker: "#ffd84d"
  marker-soft: "#ffe58a"
  branch-blue: "#2f6fe4"
  branch-blue-ink: "#1d4eb3"
  branch-blue-tint: "#e2ebff"
  branch-green: "#1f9d55"
  branch-green-ink: "#15743a"
  branch-green-tint: "#d9f3e2"
  branch-red: "#dc3b30"
  branch-red-ink: "#a1261c"
  branch-red-tint: "#ffe1dc"
typography:
  display:
    fontFamily: "Caveat, cursive"
    fontSize: "64px"
    fontWeight: 700
    lineHeight: 1.05
    letterSpacing: "0em"
  headline:
    fontFamily: "Caveat, cursive"
    fontSize: "42px"
    fontWeight: 700
    lineHeight: 1
    letterSpacing: "0em"
  title:
    fontFamily: "Caveat, cursive"
    fontSize: "40px"
    fontWeight: 700
    lineHeight: 1.1
    letterSpacing: "0em"
  body:
    fontFamily: "Patrick Hand, Comic Sans MS, cursive"
    fontSize: "20px"
    fontWeight: 400
    lineHeight: 1.45
  detail:
    fontFamily: "Patrick Hand, Comic Sans MS, cursive"
    fontSize: "24px"
    fontWeight: 400
    lineHeight: 1.2
  label:
    fontFamily: "Patrick Hand, Comic Sans MS, cursive"
    fontSize: "16px"
    fontWeight: 400
    lineHeight: 1.45
rounded:
  card: "14px 18px 12px 20px"
  button: "12px 16px 10px 15px"
  control: "10px 14px 9px 13px"
  dot: "52% 46% 55% 45%"
spacing:
  sm: "10px"
  md: "18px"
  lg: "28px"
  xl: "46px"
components:
  button-primary:
    backgroundColor: "{colors.marker-soft}"
    textColor: "{colors.ink}"
    rounded: "{rounded.button}"
    padding: "3px 18px"
  button-primary-hover:
    backgroundColor: "#ffd94f"
    textColor: "{colors.ink}"
  card:
    backgroundColor: "{colors.card-paper}"
    rounded: "{rounded.card}"
  link:
    textColor: "{colors.accent-link}"
  link-hover:
    textColor: "{colors.accent-link-hover}"
---

# Design System: Infografías en mapa mental

## Overview

**Creative North Star: "El Cuaderno de Campo"**

Apuntes de campo de quien explora AWS: un cuaderno abierto, con líneas azules, margen rojo,
marcadores de colores y una idea ancla por página. El ambiente es **cálido, didáctico,
artesanal, ordenado y sobrio**: la personalidad está en el trazo manual, no en el ruido
visual ni en lo lúdico por sí mismo.

Hay dos superficies que comparten el mismo mundo: el **índice** (categorías en acordeón,
cada una con un carrusel de fichas con vistas previas) y las **páginas de mapa** (la hoja de
cuaderno a pantalla completa, con su barra de herramientas). Todo lo que se dibuje nuevo debe
parecer hecho con el mismo rotulador sobre el mismo papel.

**Key Characteristics:**
- Papel crema con líneas azules y margen rojo como lienzo constante.
- Amarillo marcador solo para el nodo central y las acciones primarias.
- Contornos irregulares: radios asimétricos en CSS y trazo SVG con ruido en los mapas.
- Sombras ambientales suaves con desplazamiento; nunca bloques duros ni halos.
- Anti-referencias confirmadas: estética corporativa e iconos planos; gradientes y neón.

## Colors

Paleta de papelería: papel y tinta como base, un marcador amarillo y tres colores de rama
con significado fijo.

### Primary
- **Amarillo Marcador** (marker): nodo central del mapa y acento principal.
- **Amarillo Marcador Suave** (marker-soft): botones primarios, selección de texto y hover de controles.
- **Azul Tinta** (accent-link): enlaces y anillos de foco; su variante oscura (accent-link-hover) al pasar el ratón.

### Secondary
- **Azul Propiedades** (branch-blue, con branch-blue-ink para el trazo y branch-blue-tint para las subramas).
- **Verde Ventajas** (branch-green, con branch-green-ink y branch-green-tint).
- **Rojo Desventajas** (branch-red, con branch-red-ink y branch-red-tint).
- La plantilla también define naranja, morado y turquesa para una cuarta rama o mapas con otras categorías.

### Neutral
- **Papel Crema** (paper): hoja del mapa y barra de herramientas.
- **Mesa de Escritorio** (desk): fondo exterior alrededor de la hoja.
- **Ficha** (card-paper): tarjetas del índice.
- **Línea de Cuaderno** (paper-line): rayado del papel.
- **Margen Rojo** (margin-red): línea de margen de la libreta.
- **Tinta de Pluma** (ink): texto y contornos; **Tinta Suave** (ink-soft) para metadatos y pie de fuentes.

Nota de extracción: el índice usa variantes casi idénticas de algunos neutros
(papel #fdf9ee, línea #cfe0f0, margen #e8a0a0, tinta #2b2b2b, tinta suave #5c5c55).
El frontmatter fija el valor canónico de la plantilla de mapas; si se unifica algún día,
debe hacerse de forma deliberada en ambas superficies.

**The Marker-Only Rule.** El amarillo marcador pertenece al nodo central y a las acciones primarias. Las ramas y los enlaces nunca lo usan como color propio.

**The Color-with-Meaning Rule.** Azul = Propiedades, Verde = Ventajas, Rojo = Desventajas, en todos los mapas y en la leyenda del índice. El color es vocabulario, no decoración.

## Typography

**Display Font:** Caveat (700), con fallback cursivo genérico sin internet.
**Body Font:** Patrick Hand (400), con fallback Comic Sans MS / cursiva genérica.

**Character:** dos letras de mano con papeles distintos: Caveat grita poco pero firma
(títulos, nodo central, ramas) y Patrick Hand explica con calma (detalles, textos, metadatos).

### Hierarchy
- **Display** (700, 64px, 1.05): título del índice; el nodo central del mapa usa la misma voz a 60px.
- **Headline** (700, 42px, 1): ramas principales del mapa.
- **Title** (700, 36px, 1.1): títulos de tarjeta en el índice; los nombres de categoría usan Caveat a `clamp(26px, 3.2vw, 36px)`.
- **Body** (400, 20px, 1.45): textos del índice; medida máxima 72ch.
- **Detail** (400, 24px, 1.2): detalles de nivel 3 en los mapas; las subramas usan 29px.
- **Label** (400, 16px, 1.45): metadatos (conteos de ramas) y notas secundarias.

**The Two-Handwritings Rule.** Solo Caveat y Patrick Hand. Nada de tipografías de sistema como voz visible: el fallback cursivo existe solo para el modo sin conexión.

## Layout

- **Índice:** contenedor de 1180px máximo, margen rojo fijo a 56px (24px en móvil) y
  contenido con aire a la izquierda de ese margen. Las categorías se apilan en un acordeón
  (una pestaña abierta por defecto); cada panel contiene un carrusel horizontal de fichas.
  Cada ficha ocupa hasta 330px sin superar el ancho disponible de la pista; los indicadores
  pueden ocupar varias líneas en pantallas estrechas. En anchos de 440px o menos, las
  flechas pasan debajo de la pista para dar más espacio al contenido de cada ficha.
- **Mapa:** hoja centrada con margen rojo a 40px y rayado cada 36px. El layout de nodos
  lo calcula el JS de la plantilla (dos mitades equilibradas por carga, escala automática
  entre 0.6 y 1; el usuario puede ampliar o reducir con la barra).
- **Barra de herramientas:** fija arriba (62px de reserva en el cuerpo), siempre oculta
  al exportar a PNG y al imprimir.
- **Ritmo:** grupos compactos (10px), separación entre bloques (18–28px) y aire alrededor
  de secciones (46px).
- **Responsive:** un único breakpoint en 640px para tipografía y márgenes del índice y la barra.

## Elevation & Depth

Papel con sombra ambiente: las superficies son planas y la profundidad solo separa la hoja
de la mesa o responde a la interacción. Sin neobrutalismo de sombra dura ni halos de color.

### Shadow Vocabulary
- **Hoja del mapa** (`0 8px 26px rgba(60,45,20,.25)`): la hoja flota sobre la mesa; desaparece al exportar o imprimir.
- **Tarjeta en reposo** (`0 3px 12px rgba(43,43,43,.12)`): presencia sutil en el índice.
- **Tarjeta al pasar el ratón** (`0 12px 26px rgba(43,43,43,.16)` + `translateY(-4px)`): la tarjeta se levanta hacia el lector.
- **Barra de herramientas** (`0 2px 10px rgba(60,45,20,.12)`): separación mínima del contenido.

**The Offset-Shadow Rule.** Toda sombra lleva desplazamiento vertical y desenfoque suave. Ninguna sombra de bloque duro ni resplandores sin offset.

## Shapes

- Radios **asimétricos** en tarjetas y botones (cuatro valores distintos), como esquinas
  dibujadas a mano; nunca radios perfectamente uniformes en componentes destacados.
- En los mapas, los contornos son **trazo SVG irregular**: rectángulos generados con ruido
  (`feTurbulence` + `feDisplacementMap`) y una segunda pasada de trazo al 45 % de opacidad.
- Detalles de nivel 3 precedidos por un **punto orgánico** del color de su rama.
- Destellos (*sparkles*) junto al nodo central como único ornamento recurrente.

## Components

### Buttons
- **Shape:** radios asimétricos (12px 16px 10px 15px) y borde de tinta de 2px.
- **Primary:** fondo Amarillo Marcador Suave, texto Tinta de Pluma, padding 3px 18px; hover a #ffd94f.
- **Control de barra:** variante más pequeña (10px 14px 9px 13px), fondo Ficha, hover a marcador suave.
- **Focus:** anillo azul de 3px con offset de 3px en todos los controles y enlaces.

### Links
- Azul Tinta con subrayado de 2px y offset de 3px; hover a la variante oscura.
- El enlace principal de cada tarjeta usa *stretched link*: toda la tarjeta abre el mapa.

### Cards / Containers
- Fondo Ficha, borde de tinta de 2px, radios de tarjeta y sombra en reposo.
- Vista previa superior con separador a trazos (`dashed`), cuerpo con padding de 18–22px
  y acciones alineadas abajo.

### Chips (leyenda y conteo)
- Punto orgánico de 13px con borde de tinta de 1.5px, coloreado por rama, y etiqueta en Patrick Hand.
- **Conteo de categoría:** píldora de papel con borde suave y cifras tabulares, alineada a la
  derecha de la pestaña; se oculta en pantallas estrechas.

### Accordion de categorías
- Cada categoría es una pestaña de cuaderno: botón de ancho completo con borde de tinta de 2px,
  radios asimétricos (14px 18px 12px 20px), fondo Ficha y sombra en reposo.
- **Glifo:** icono SVG propio de trazo uniforme (2px, extremos redondeados) dentro de un globo
  Amarillo Marcador; nunca emoji ni icono plano de librería.
- **Estado abierto:** clase `.abierta` en la sección; el botón aplana sus esquinas inferiores
  (14px 18px 4px 4px) y el chevrón rota 180°. El panel usa `grid-template-rows: 0fr → 1fr`
  con transición de 250ms y `visibility: hidden` al cerrar para sacar los enlaces del foco.

### Carrusel de fichas
- Pista horizontal con `scroll-snap-type: x mandatory`; cada ficha es un `<article>` con
  `scroll-snap-align: start`, `role="group"` y `aria-roledescription="ficha"`.
- Flechas anterior/siguiente de 46px con fondo Amarillo Marcador Suave, borde de tinta y radios
  asimétricos; se desactivan (`disabled`) en los extremos. La pista es enfocable por teclado
  (flechas nativas, `Home`/`End`).
- **Huellas:** puntos orgánicos (el activo relleno de marcador) y contador `1 / N` con
  `aria-live="polite"`. Si todas las fichas caben, `.estatica` oculta flechas y huellas.

### Toolbar
- Fija, fondo Papel Crema, borde inferior a trazos y tres grupos: navegación (Índice),
  zoom (−, %, +, Ajustar) y acciones (Descargar PNG, Imprimir).
- Zoom también por teclado (`+`, `−`, `0`); porcentaje con cifras tabulares y `aria-live`.
- Nunca aparece en el PNG exportado ni en la impresión (que fuerza `@page` en horizontal).

### Nodos de mapa (componente insignia)
- **Raíz:** Amarillo Marcador, Caveat a 60px y subtítulo con el ancla mental en Patrick Hand.
- **Rama:** relleno del color de rama, texto blanco en Caveat a 42px.
- **Subrama:** tinte de rama con trazo del color de rama, Patrick Hand a 29px.
- **Detalle:** texto a 24px con punto orgánico del color de rama.

### Motion
- Una aparición suave de la hoja (`aparecer`, 250ms, ease-out) al cargar la página.
- Transiciones de 150–180ms en hover de tarjetas y botones; apertura del acordeón a 250ms;
  desplazamiento del carrusel suave (instantáneo con `prefers-reduced-motion: reduce`).

## Do's and Don'ts

### Do:
- **Do** mantener el código azul/verde/rojo de las ramas en cualquier mapa nuevo.
- **Do** usar sombras suaves con desplazamiento y anillos de foco azules de 3px.
- **Do** seleccionar texto con fondo Amarillo Marcador Suave.
- **Do** ocultar la barra de herramientas al exportar a PNG y al imprimir (horizontal).
- **Do** escribir los textos en español y citar las fuentes en el pie de cada mapa.
- **Do** mantener las fichas fuera de cajas anidadas dentro del carrusel: flotan sobre el papel.
- **Do** sacar del foco los paneles cerrados del acordeón (`visibility: hidden`).

### Don't:
- **Don't** usar estética corporativa, iconos planos de librería ni tipografías de sistema como voz visible.
- **Don't** usar gradientes, neón ni texto degradado.
- **Don't** añadir un cuarto nivel de profundidad a los mapas.
- **Don't** recortar contenido para igualar la altura de los lados del mapa: con tres ramas, un lado es más alto y está bien.
