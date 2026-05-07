# Proyecto Python - Unidad 1

## Información general

Este repositorio contiene el proyecto de Python desarrollado en la Unidad 1 de la asignatura Puesta en Producción Segura.

El software está formado por un programa principal, `mychar.py`, y un fichero de pruebas, `test_mychar.py`. El objetivo del programa es pedir al usuario 5 palabras y devolver la cadena más larga. En caso de que haya varias cadenas con la misma longitud, devuelve la primera ordenada alfabéticamente.

El funcionamiento del programa se verifica mediante pruebas unitarias con `unittest`, comprobando el caso principal del enunciado, listas vacías, empates, argumentos inválidos y otros casos de prueba.

### Tecnologías utilizadas

- Lenguaje: Python 3.13
- Sistema de control de versiones: Git
- Plataforma remota: GitHub
- Documentación: Markdown
- Pruebas: unittest

---

## Guía de despliegue

### 1. Clonar el repositorio

```bash
git clone https://github.com/omonhin/proyecto_mychar.git
```

### 2. Acceder a la carpeta del proyecto

```bash
cd proyecto_mychar
```

### 3. Ejecutar el programa principal

```bash
python mychar.py
```

### 4. Ejecutar las pruebas unitarias

```bash
python test_mychar.py
```

---

## Tabla de trazabilidad

| Versión | Fecha | Descripción de cambios |
|---|---|---|
| 1.0 | 05/05/2026 | Commit inicial del proyecto con los archivos `mychar.py` y `test_mychar.py`. |
| 1.1 | 05/05/2026 | Creación del fichero `README.md` y configuración del fichero `.gitignore`. |
| 1.2 | 06/05/2026 | Introducción de firma de commits |
| 1.3 | 07/05/2026 | Añadido workflow de Gitleaks en GitHub Actions |
| 1.4 | 07/05/2026 | Retoques finales de `README.md` |




---

## Checklist de seguridad

| Archivo o carpeta | Acción aplicada | Razón técnica |
|---|---|---|
| `.venv/` | Ignorado | Contiene el entorno virtual local del proyecto y no debe subirse al repositorio. |
| `venv/` | Ignorado | Puede contener otro entorno virtual generado durante el desarrollo. |
| `env/` | Ignorado | Puede contener dependencias locales del entorno de ejecución. |
| `__pycache__/` | Ignorado | Contiene archivos de caché generados automáticamente por Python. |
| `*.pyc` | Ignorado | Son archivos compilados de Python que no forman parte del código fuente. |
| `*.log` | Ignorado | Los ficheros de log pueden contener errores, rutas internas o información sensible. |
| `*.sqlite3` | Ignorado | Las bases de datos locales pueden contener datos de prueba o información sensible. |
| `*.db` | Ignorado | Puede tratarse de bases de datos locales o temporales. |
| `.env` | Ignorado | Puede contener variables de entorno, claves o credenciales privadas. |
| `secrets.env` | Ignorado | Puede contener secretos o tokens, por lo que no debe subirse al repositorio. |

---

## Firma de commits

Como medida adicional de integridad, este repositorio utiliza commits firmados con GPG. De esta forma, GitHub puede verificar que los cambios han sido realizados por el autor legítimo y no por otra persona que haya configurado manualmente el mismo nombre o correo en Git.