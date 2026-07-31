# 🐛 Bichos - Detector de Picaduras

**¿Qué bicho me picó?** es una aplicación web interactiva desarrollada en Python utilizando el framework **Flask**. Su objetivo principal es ayudar a los usuarios a identificar qué insecto los ha picado (basándose en los síntomas y lesiones) o identificar a un insecto visualmente (basándose en sus características físicas) a través de un cuestionario dinámico de opciones múltiples.

![Bichos Logo](image.jpg)

---

## 🚀 Características Principales

* **Múltiples Cuestionarios:**
  * **Identificador de picaduras:** Preguntas orientadas a los síntomas como tipo de dolor, inflamación, necrosis, aparición de ampollas, etc.
  * **Identificador de insectos:** Preguntas enfocadas en la morfología del bicho (número de patas, presencia de alas, aguijón, antenas, etc.).
* **Sistema de Base de Datos Integrado:** Utiliza SQLite (`quises.sqlite3`) para gestionar las preguntas, respuestas y los perfiles de los insectos de forma dinámica. La base de datos se genera y puebla automáticamente la primera vez que se inicia la aplicación.
* **Algoritmo de Identificación:** Al finalizar el cuestionario, el sistema contrasta las respuestas del usuario con los perfiles registrados (Araña Viuda, Reclusa, Abeja/Avispa, Hormiga, Mosquito, Garrapata, Ciempiés) para mostrar la coincidencia más probable.
* **Interfaz de Usuario (UI):** Diseño limpio, moderno y responsivo con una paleta de colores personalizada (azul, amarillo y naranja) que se adapta a dispositivos móviles.

---

## 📂 Estructura del Proyecto

El código fuente está estructurado de la siguiente manera:

```text
/
├── app.py                  # Archivo principal de la aplicación Flask (Rutas y lógica web)
├── database.py             # Lógica de conexión, creación e inserción de datos en SQLite
├── requirements.txt        # Dependencias de Python necesarias para el proyecto
├── .gitignore              # Archivos ignorados por Git
├── .vscode/
│   └── launch.json         # Configuración de depuración para VS Code
├── static/
│   ├── style.css           # Hoja de estilos principal para la interfaz web
│   └── image.png / jpg     # Logotipo de la aplicación
└── templates/
    ├── index.html          # Pantalla de inicio para seleccionar el cuestionario
    ├── test.html           # Pantalla interactiva que muestra las preguntas y opciones
    └── result.html         # Pantalla de resultados que muestra el insecto identificado
```

---

## 🛠️ Tecnologías Utilizadas

* **Backend:** Python 3, Flask, Werkzeug
* **Base de Datos:** SQLite3 (Librería estándar de Python)
* **Frontend:** HTML5, CSS3, Jinja2 (Motor de plantillas de Flask)

---

## ⚙️ Instalación y Ejecución

Sigue estos pasos para probar la aplicación en tu entorno local:

### 1. Clonar el repositorio
Si tienes Git instalado, clona este proyecto o descarga los archivos en tu computadora.

### 2. Crear un entorno virtual (Recomendado)
Es una buena práctica crear un entorno aislado para las dependencias del proyecto.
```bash
python -m venv venv
```

Activa el entorno virtual:
* **Windows:** `venv\Scripts\activate`
* **macOS/Linux:** `source venv/bin/activate`

### 3. Instalar las dependencias
Instala Flask y demás librerías listadas en el archivo `requirements.txt`:
```bash
pip install -r requirements.txt
```

### 4. Ejecutar la aplicación
Inicia el servidor local de desarrollo ejecutando el archivo principal:
```bash
python app.py
```
*Nota: Al ejecutar este comando, la base de datos `quises.sqlite3` se creará e inicializará con todas las preguntas y perfiles de manera automática.*

### 5. Abrir en el navegador
Visita la siguiente dirección en tu navegador web de preferencia:
```text
http://127.0.0.1:5000/
```

---

## 🧠 ¿Cómo funciona la base de datos?

El archivo `database.py` gestiona cuatro tablas principales:
1. `quiz`: Almacena el nombre de los cuestionarios.
2. `question`: Almacena el texto de las preguntas y las opciones (correctas e incorrectas, mezcladas en tiempo de ejecución).
3. `quiz_content`: Tabla relacional que une cada cuestionario con sus preguntas correspondientes.
4. `bicho_profile`: Almacena los diferentes tipos de insectos y sus rasgos (separados por un delimitador `|`). 

Cuando la aplicación inicia, verifica si existen datos; de lo contrario, utiliza los arreglos estáticos en el código para rellenar toda la información de golpe.

---

## 💡 Notas adicionales
* Para limpiar la base de datos y forzar su regeneración, basta con borrar el archivo `quises.sqlite3` generado en la raíz y volver a ejecutar `app.py`.
* La aplicación maneja la sesión de usuario de forma temporal (`app.config['SECRET_KEY'] = 'NoTieneClave'`) para calcular las estadísticas (total de preguntas, correctas e incorrectas) por lo que perderás el progreso del cuestionario si recargas bruscamente o cierras el navegador.
