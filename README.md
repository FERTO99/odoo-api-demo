# Odoo API Demo — Gestión de Contactos

Proyecto desarrollado durante vacaciones como parte de mi exploración autodidacta del stack técnico de Odoo.

## Aprendizajes

- Primera aproximación al lenguaje Python. Sintaxis, variables, funciones y manejo de módulos
- Cómo funciona la arquitectura de módulos de Odoo
- Qué es XML-RPC y por qué Odoo lo usa para su API externa
- Cómo se estructuran los modelos en Odoo (`res.partner`, `execute_kw`)
- Manejo seguro de credenciales con variables de entorno
- Operaciones CRUD completas contra una API real


## ¿Qué es Odoo?

Odoo es un ERP (Enterprise Resource Planning) de código abierto que permite gestionar procesos empresariales como ventas, inventario, contabilidad y CRM desde una sola plataforma. Es ampliamente usado en empresas medianas y grandes para centralizar sus operaciones.

## ¿Qué es XML-RPC?

XML-RPC es el protocolo que Odoo expone para que aplicaciones externas se comuniquen con él. Permite hacer operaciones sobre los modelos internos de Odoo (como contactos, productos, ventas) desde cualquier lenguaje de programación. En este proyecto se usa desde Python.

## ¿Qué hace este proyecto?

Una herramienta de línea de comandos (CLI) en Python que se conecta a una instancia real de Odoo mediante su API y permite gestionar contactos del módulo CRM:

- Listar contactos registrados
- Crear un contacto nuevo
- Actualizar datos de un contacto existente
- Eliminar un contacto

## Tecnologías

- Python 3.13
- `xmlrpc.client` — librería estándar de Python para comunicarse con la API de Odoo
- `python-dotenv` — manejo seguro de credenciales mediante variables de entorno
- Odoo 17 — instancia cloud

## Autor

Fernando Torres Aguirre  
TSU con especialidad en Desarrollo de Software — UTL  
León, Guanajuato, México
