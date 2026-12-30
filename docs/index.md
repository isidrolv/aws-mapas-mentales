# Mapas mentales de AWS

Colección de infografías con estilo dibujado a mano (un cuaderno de campo) sobre
servicios de AWS. Cada mapa resume **propiedades, ventajas y desventajas** en tres
niveles (ramas, subramas y detalles), incluye un ancla mental para recordar la idea
clave y cita las fuentes oficiales al pie.

**154 mapas** en 13 categorías. Todos los textos están en español.

## Cómo leer un mapa

- Azul = Propiedades, verde = Ventajas, rojo = Desventajas.
- El PNG es la versión para compartir; el HTML es el mapa interactivo con zoom.
- Las fuentes de cada mapa aparecen al pie; consulta AWS para datos actualizados.
- La [guía CLF-C02 de AWS](https://docs.aws.amazon.com/aws-certification/latest/cloud-practitioner-02/clf-02-in-scope-services.html) presenta una lista no exhaustiva, sujeta a cambios.

## Categorías

| Categoría | Mapas |
| --- | --- |
| [Cómputo](computo/index.md) | 16 |
| [Redes y entrega de contenido](redes/index.md) | 15 |
| [Almacenamiento](almacenamiento/index.md) | 12 |
| [Bases de datos y análisis](bases-datos/index.md) | 16 |
| [Integración y mensajería](integracion/index.md) | 6 |
| [Migración y transferencia de datos](migracion/index.md) | 10 |
| [Seguridad, identidad y cumplimiento](seguridad/index.md) | 22 |
| [Administración y gobernanza](administracion/index.md) | 18 |
| [Facturación, precios y soporte](finanzas/index.md) | 7 |
| [Herramientas de desarrollador](herramientas/index.md) | 13 |
| [Inteligencia artificial y machine learning](ia/index.md) | 11 |
| [Internet de las cosas (IoT)](iot/index.md) | 2 |
| [Aplicaciones de negocio y usuario final](negocio/index.md) | 6 |

## Sobre esta documentación

Estas páginas se generan con `python tools/gen_docs.py` a partir del JSON de cada
mapa (la fuente de verdad del contenido). Si cambias un mapa, regenera la
documentación y vuelve a compilar con `python -m zensical build --strict`.
