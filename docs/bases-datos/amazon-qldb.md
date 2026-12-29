# Amazon QLDB

> Ancla mental: ledger inmutable con verificación criptográfica

![Mapa mental de Amazon QLDB](../mapas/amazon-qldb.png)

[Abrir el mapa interactivo (HTML)](../mapas/amazon-qldb.html){ .md-button }

## Propiedades

### Ledger

- Recurso principal; tabla = vista materializada
- Journal append-only de bloques encadenados
- Documentos en Ion con revisiones versionadas

### Integridad

- Cada bloque guarda su hash SHA-256 y el anterior
- Árbol Merkle: el digest resume todo el historial
- Terceros verifican sin confiar en el proveedor

### Consultas

- history() reconstruye el estado en el pasado
- ACID con aislamiento totalmente serializable
- Vistas user (datos) y committed (con metadatos)

### Fin de soporte

- Fin de soporte: 31 de julio de 2025
- AWS lo recomienda: migrar a Aurora PostgreSQL
- En el listado oficial de full shutdown

## Ventajas

### Transparencia

- Historial completo y legible de cada cambio
- Cada transacción queda registrada en el journal

### Verificación

- Prueba de un documento sin leer todo el ledger
- Verificación en tiempo log(n) de nodos

### Operación

- Serverless: pagas lo que consumes, sin mínimos
- Los bloques se streamen a Kinesis en tiempo real

## Desventajas

### Servicio cerrado

- Sin soporte desde el 31-jul-2025
- Su página de producto redirige a Aurora
- El servicio ya no admite ledgers nuevos

### Sin sucesor

- No hay sucesor propio: sugirió Aurora PostgreSQL
- En Aurora, la inmutabilidad exige diseño extra

### Modelo rígido

- Solo un strand de journal por ledger
- Borrar un documento no libera su historia

## Fuentes

Amazon QLDB Developer Guide (What is Amazon QLDB, core concepts, con aviso oficial de fin de soporte), AWS General Reference (servicios en full shutdown) y aviso oficial de AWS (migración recomendada a Aurora PostgreSQL) (consultadas el 28-dic-2026).
