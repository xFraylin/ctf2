IntraCorp Hack ERP – CTF Lab

Laboratorio vulnerable desarrollado para prácticas de pentesting y explotación de vulnerabilidades web.

El sistema simula la infraestructura interna de una empresa ficticia llamada IntraCorp, donde múltiples servicios internos contienen vulnerabilidades intencionales para ser explotadas durante un CTF o laboratorio de seguridad ofensiva.

Este laboratorio fue diseñado para escenarios educativos como:

talleres de ciberseguridad

ejercicios de pentesting

conferencias técnicas

eventos como HackConRD

Arquitectura

El laboratorio utiliza una arquitectura de microservicios con Docker Compose.

Cada servicio representa un sistema interno de la empresa y se ejecuta en un puerto diferente.

Portal Service        → http://localhost:8091
Document API          → http://localhost:8092
Network Tools         → http://localhost:8093
Billing System        → http://localhost:8094
Partner Invite Portal → http://localhost:8095

Todos los servicios comparten:

base de datos SQLite

estructura visual común

navegación interna

Vulnerabilidades Incluidas

Este laboratorio contiene múltiples vulnerabilidades reales utilizadas en pentesting.

Servicio	Vulnerabilidad
Portal	SQL Injection
Document Repository	Local File Inclusion (LFI)
Network Tools	Command Injection
Billing System	IDOR (Insecure Direct Object Reference)
Partner Portal	SSTI (Server Side Template Injection)

Cadena de explotación posible:

SQL Injection → acceso interno
LFI → lectura de archivos
Command Injection → ejecución remota
IDOR → acceso a facturas privadas
SSTI → ejecución de código en servidor
Tecnologías Utilizadas

Python

Flask

SQLite

Docker

Docker Compose

Jinja2 Templates

HTML / CSS

Instalación

Clonar el repositorio:

git clone https://github.com/xFraylin/ctf2.git
cd ctf2

Construir y levantar los contenedores:

docker compose up --build

Una vez iniciado el laboratorio, los servicios estarán disponibles en:

http://localhost:8091
http://localhost:8092
http://localhost:8093
http://localhost:8094
http://localhost:8095
Objetivo del laboratorio

Los participantes deben descubrir y explotar las vulnerabilidades presentes en cada servicio para obtener las flags ocultas dentro del sistema.

El laboratorio está diseñado para simular un entorno corporativo real donde múltiples sistemas internos contienen configuraciones inseguras.

Advertencia

Este proyecto contiene vulnerabilidades intencionales y fue creado únicamente con fines educativos.

No debe utilizarse en entornos de producción.