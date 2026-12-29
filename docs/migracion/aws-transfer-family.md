# AWS Transfer Family

> Ancla mental: un SFTP gestionado que escribe en S3

![Mapa mental de AWS Transfer Family](../mapas/aws-transfer-family.png)

[Abrir el mapa interactivo (HTML)](../mapas/aws-transfer-family.html){ .md-button }

## Propiedades

### Qué es

- Servidor de ficheros totalmente gestionado
- No necesitas correr un solo servidor
- Reemplaza un SFTP on-premises entero

### Protocolos

- SFTP (versión 3 del protocolo)
- FTPS y FTP, con puertos de datos 8192-8200
- AS2 para intercambio entre empresas
- Apps web de navegador que escriben en S3

### Almacenamiento

- S3 como destino principal de los ficheros
- EFS como sistema de ficheros gestionado

### Redundancia

- Hasta 3 zonas de disponibilidad por servidor
- Flota redundante detrás del endpoint

### Flujos MFTW

- Copia, etiqueta, filtra y comprime ficheros
- Cifra y descifra con PGP al llegar
- Notificaciones de entrega configurables

## Ventajas

### Operación

- Escalas en tiempo real según la demanda
- Multi-AZ sin coste extra por las zonas

### Coste

- Sin costes iniciales: pagas el uso
- Tasa horaria predecible: $0.30/h por protocolo
- Web apps no cobran por GB transferido

### Migración

- Tus clientes siguen con su configuración
- Autenticación vía IAM, AD o Cognito
- Compatible con OpenSSH, WinSCP, Cyberduck y más

### Datos en AWS

- Datos listos para servicios AWS de análisis
- Aprovecha auditoría y analítica nativas de AWS

## Desventajas

### Costes variables

- Se cobra por hora, por GB y por mensaje
- Pagas por GB subido y por GB bajado
- AS2: $0.01 por mensaje hasta 100k, luego $0.005
- Workflows PGP: $0.10 por GB procesado

### Limitaciones

- Solo S3 y EFS como almacén trasero
- Más de 1M de mensajes AS2/mes exige hablar con AWS
- Web apps: $0.50/hora por unidad de 250 sesiones

### Protocolos

- Si eliges FTP, los datos viajan sin cifrar
- PGP es opcional: hay que activar los flujos

## Fuentes

AWS Transfer Family User Guide (qué es, protocolos, MFTW y blogs de identidad) y AWS Transfer Family pricing (consultadas el 28-dic-2026).
