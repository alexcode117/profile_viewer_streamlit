# 🔍 Profile Viewer - Visor de Perfiles de Hive

Una aplicación web simple que te permite buscar y visualizar información de perfiles de usuarios en la blockchain de Hive.

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![Streamlit](https://img.shields.io/badge/Streamlit-1.0+-red.svg)
![Hive](https://img.shields.io/badge/Hive-Blockchain-red.svg)

---

## 📚 Tabla de Contenidos

1. [¿Qué es este proyecto?](#-qué-es-este-proyecto)
2. [Conceptos básicos que debes conocer](#-conceptos-básicos-que-debes-conocer)
3. [Requisitos previos](#-requisitos-previos)
4. [Instalación paso a paso](#-instalación-paso-a-paso)
5. [Cómo ejecutar la aplicación](#-cómo-ejecutar-la-aplicación)
6. [Cómo usar la aplicación](#-cómo-usar-la-aplicación)
7. [Explicación del código](#-explicación-del-código)
8. [Estructura del proyecto](#-estructura-del-proyecto)
9. [Solución de problemas comunes](#-solución-de-problemas-comunes)
10. [Próximos pasos para aprender más](#-próximos-pasos-para-aprender-más)

---

## 🎯 ¿Qué es este proyecto?

**Profile Viewer** es una aplicación web que te permite:

- ✅ Buscar cualquier usuario de la blockchain Hive
- ✅ Ver su foto de perfil
- ✅ Ver información básica de su cuenta (nombre, memo key)
- ✅ Explorar los datos almacenados en la blockchain

Es un proyecto ideal para **principiantes** que quieren aprender:
- Cómo crear aplicaciones web con Python
- Cómo interactuar con la blockchain de Hive
- Cómo usar Streamlit para crear interfaces de usuario

---

## 📖 Conceptos básicos que debes conocer

Antes de empezar, es importante que entiendas algunos conceptos:

### ¿Qué es Python?

**Python** es un lenguaje de programación muy popular y fácil de aprender. Es como el idioma que usamos para "hablar" con la computadora y decirle qué hacer.

### ¿Qué es Hive?

**Hive** es una blockchain (cadena de bloques) descentralizada. Piensa en ella como una gran base de datos pública donde se almacena información de manera segura y transparente. En Hive, los usuarios pueden:
- Publicar contenido (blogs, posts)
- Votar contenido de otros
- Transferir criptomonedas
- Almacenar información de su perfil

### ¿Qué es Streamlit?

**Streamlit** es una herramienta que nos permite crear páginas web interactivas usando solo Python. Es perfecto para principiantes porque:
- No necesitas saber HTML, CSS o JavaScript
- Puedes crear interfaces bonitas con muy pocas líneas de código
- Los cambios se ven inmediatamente en el navegador

### ¿Qué es Beem?

**Beem** es una librería de Python que nos permite conectarnos a la blockchain de Hive. Con ella podemos:
- Leer información de cuentas
- Publicar posts
- Hacer transacciones
- Y mucho más

### ¿Qué es un entorno virtual (venv)?

Un **entorno virtual** es como una "caja aislada" donde instalamos las librerías de nuestro proyecto. Esto es útil porque:
- Cada proyecto puede tener sus propias versiones de librerías
- No se mezclan con otras instalaciones de Python en tu computadora
- Mantiene todo organizado y limpio

---

## ✅ Requisitos previos

Antes de instalar este proyecto, necesitas tener:

### 1. Python instalado

**¿Cómo saber si tengo Python instalado?**

Abre una terminal (PowerShell en Windows) y escribe:

```bash
python --version
```

Si ves algo como `Python 3.11.5` (o cualquier versión 3.8 o superior), ¡ya lo tienes instalado!

**¿No tienes Python? Aquí te explico cómo instalarlo:**

1. Ve a la página oficial: https://www.python.org/downloads/
2. Descarga la versión más reciente (3.11 o 3.12 recomendado)
3. Ejecuta el instalador
4. **MUY IMPORTANTE**: Marca la casilla que dice "Add Python to PATH" ✅
5. Haz clic en "Install Now"
6. Espera a que termine y cierra el instalador

### 2. Un editor de código (opcional pero recomendado)

Puedes usar cualquier editor de texto, pero te recomiendo:
- **Visual Studio Code** (gratuito): https://code.visualstudio.com/
- **Cursor** (el que probablemente estás usando ahora)

### 3. Conexión a Internet

La aplicación necesita conectarse a los servidores de Hive para obtener información.

---

## 📥 Instalación paso a paso

Sigue estos pasos **en orden** y **uno por uno**:

### Paso 1: Abre una terminal

**En Windows:**
- Presiona `Win + X` y selecciona "Terminal" o "PowerShell"
- O busca "PowerShell" en el menú inicio

### Paso 2: Navega hasta la carpeta del proyecto

Usa el comando `cd` (change directory) para ir a la carpeta donde está el proyecto:

```bash
cd "C:\Users\admin\Desktop\Hive Tutorials\apps\building apps python\profile-viewer"
```

> 💡 **Tip**: Si la ruta tiene espacios, debes ponerla entre comillas como en el ejemplo.

**¿Cómo saber si estás en la carpeta correcta?**

Escribe `dir` (en Windows) o `ls` (en Mac/Linux) y deberías ver estos archivos:
- `profile_viewer.py`
- `requirements.txt`

### Paso 3: Crea un entorno virtual

Escribe este comando exactamente como aparece:

```bash
python -m venv venv
```

**¿Qué hace este comando?**
- `python`: Llama al programa Python
- `-m venv`: Le dice a Python que use el módulo "venv" (virtual environment)
- `venv`: Es el nombre de la carpeta donde se guardará el entorno virtual

Después de ejecutarlo, verás una nueva carpeta llamada `venv` en tu proyecto.

### Paso 4: Activa el entorno virtual

**En Windows (PowerShell):**

```bash
.\venv\Scripts\Activate.ps1
```

**En Windows (CMD - Símbolo del sistema):**

```bash
.\venv\Scripts\activate.bat
```

**En Mac o Linux:**

```bash
source venv/bin/activate
```

**¿Cómo saber si se activó correctamente?**

Verás `(venv)` al principio de la línea en tu terminal, algo así:

```
(venv) PS C:\Users\admin\...\profile-viewer>
```

> ⚠️ **Problema común en Windows**: Si ves un error de "ejecución de scripts deshabilitada", ejecuta primero este comando:
> ```bash
> Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
> ```
> Luego intenta activar el entorno virtual de nuevo.

### Paso 5: Instala las librerías necesarias

Primero, actualiza pip (el instalador de paquetes de Python):

```bash
python -m pip install --upgrade pip
```

Luego, instala Streamlit (no está en el requirements.txt):

```bash
pip install streamlit
```

Finalmente, instala todas las demás librerías del proyecto:

```bash
pip install -r requirements.txt
```

**¿Qué hace este comando?**
- `pip install`: Instala paquetes de Python
- `-r requirements.txt`: Lee el archivo `requirements.txt` e instala todo lo que está listado ahí

> 💡 Este proceso puede tardar unos minutos. Verás muchas líneas de texto mientras se descargan e instalan las librerías.

**¿Cómo saber si todo se instaló bien?**

No deberías ver ningún mensaje de error en rojo. Si ves "Successfully installed...", ¡todo está bien!

---

## ▶️ Cómo ejecutar la aplicación

### Paso 1: Asegúrate de estar en la carpeta del proyecto

```bash
cd "C:\Users\admin\Desktop\Hive Tutorials\apps\building apps python\profile-viewer"
```

### Paso 2: Asegúrate de que el entorno virtual esté activado

Deberías ver `(venv)` al inicio de la línea. Si no lo ves, actívalo:

```bash
.\venv\Scripts\Activate.ps1
```

### Paso 3: Ejecuta la aplicación

```bash
streamlit run profile_viewer.py
```

**¿Qué hace este comando?**
- `streamlit run`: Le dice a Streamlit que ejecute una aplicación
- `profile_viewer.py`: Es el archivo principal de nuestra aplicación

### Paso 4: Abre la aplicación en tu navegador

Después de ejecutar el comando, verás algo como:

```
  You can now view your Streamlit app in your browser.

  Local URL: http://localhost:8501
  Network URL: http://192.168.1.100:8501
```

- **Local URL**: Abre esta dirección en tu navegador (generalmente se abre automáticamente)
- **Network URL**: Usa esta si quieres acceder desde otro dispositivo en la misma red

### Paso 5: Para detener la aplicación

En la terminal, presiona `Ctrl + C`

---

## 🖱️ Cómo usar la aplicación

Una vez que la aplicación esté corriendo en tu navegador:

1. **Escribe un nombre de usuario de Hive**
   - En el campo de texto, escribe el nombre de cualquier usuario de Hive
   - Por ejemplo: `theycallmedan`, `blocktrades`, `guiltyparties`

2. **Haz clic en el botón "Buscar"**
   - La aplicación buscará la información del usuario

3. **Ve los resultados**
   - Aparecerá la foto de perfil del usuario
   - Verás información de la cuenta como el nombre y la memo key

> 💡 **Tip**: Si no conoces usuarios de Hive, puedes buscar en https://hive.blog para encontrar nombres de usuarios.

---

## 🔍 Explicación del código

Vamos a explicar cada parte del archivo `profile_viewer.py` línea por línea:

### Importaciones (líneas 1-4)

```python
import streamlit as st
from beem import Hive
from beem.account import Account
import json
```

- `import streamlit as st`: Importamos Streamlit y le damos el alias "st" para escribir menos
- `from beem import Hive`: Importamos la clase Hive de la librería beem
- `from beem.account import Account`: Importamos la clase Account para manejar cuentas
- `import json`: Importamos json para trabajar con datos en formato JSON

### Conexión a Hive (línea 7)

```python
h = Hive(node=["https://api.hive.blog"])
```

Creamos una conexión a la blockchain de Hive usando un "nodo" (servidor). El nodo `api.hive.blog` es un servidor público gratuito.

### Función para obtener información (líneas 9-19)

```python
def get_account_info(username):
    # Crear una instancia de Account
    account = Account(username, blockchain_instance=h)

    # Obtener la metadata de la cuenta
    account_profile = json.loads(account["posting_json_metadata"])

    # Obtener la foto de perfil de la cuenta
    account_photo = account_profile["profile"]["profile_image"]
    
    return account, account_profile, account_photo
```

Esta función:
1. Recibe un nombre de usuario como parámetro
2. Crea un objeto `Account` conectado a Hive
3. Obtiene los metadatos del perfil (información adicional como foto, bio, etc.)
4. Extrae la URL de la foto de perfil
5. Devuelve toda esta información

### Crear el layout de la página (líneas 21-22)

```python
col1, col2 = st.columns([3, 1])
col3, col4 = st.columns([1, 3])
```

`st.columns()` divide la página en columnas:
- `[3, 1]` significa que la primera columna ocupa 3/4 del espacio y la segunda 1/4
- Esto nos permite poner el campo de texto y el botón lado a lado

### Campo de entrada y botón (líneas 24-30)

```python
with col1:
    username = st.text_input("Ingrese el nombre de la cuenta")

with col2:
    st.markdown("<br>", unsafe_allow_html=True)
    search_button = st.button(label="Buscar", type="primary", use_container_width=True)
```

- `st.text_input()`: Crea un campo donde el usuario puede escribir
- `st.markdown("<br>")`: Añade un espacio en blanco (para alinear el botón)
- `st.button()`: Crea un botón clickeable

### Mostrar resultados (líneas 33-49)

```python
if search_button and username:
    account, account_profile, account_photo = get_account_info(username)
    
    st.image(account_photo, width=150)
    st.write(account)
    
    with col3:
        st.write(f"Nombre: {account['name']}")
    
    with col4:
        st.write(f"Memo key: {account['memo_key']}")
```

Esta sección:
1. Se ejecuta SOLO si se presionó el botón Y hay un nombre de usuario escrito
2. Llama a nuestra función para obtener la información
3. Muestra la imagen de perfil
4. Muestra toda la información de la cuenta
5. Muestra el nombre y la memo key en columnas separadas

---

## 📁 Estructura del proyecto

```
profile-viewer/
│
├── profile_viewer.py    # Archivo principal de la aplicación
│
├── requirements.txt     # Lista de librerías necesarias
│
├── README.md           # Este archivo que estás leyendo
│
└── venv/               # Entorno virtual (se crea después de la instalación)
    ├── Scripts/        # Archivos ejecutables (Windows)
    ├── Lib/            # Librerías instaladas
    └── ...
```

---

## 🔧 Solución de problemas comunes

### Error: "python no se reconoce como comando"

**Problema**: Python no está instalado o no está en el PATH.

**Solución**:
1. Reinstala Python y asegúrate de marcar "Add Python to PATH"
2. Reinicia la terminal después de instalar

### Error: "No module named 'streamlit'"

**Problema**: Streamlit no está instalado.

**Solución**:
```bash
pip install streamlit
```

### Error: "No module named 'beem'"

**Problema**: Las librerías del proyecto no están instaladas.

**Solución**:
```bash
pip install -r requirements.txt
```

### Error: "Account does not exist"

**Problema**: El nombre de usuario que escribiste no existe en Hive.

**Solución**: Verifica que el nombre de usuario esté bien escrito. Los nombres de Hive:
- Son en minúsculas
- No tienen espacios
- No tienen el símbolo @

### Error: "KeyError: 'profile'"

**Problema**: El usuario existe pero no tiene un perfil configurado (no tiene foto de perfil).

**Solución**: Intenta con otro usuario que sí tenga perfil configurado, como `theycallmedan` o `blocktrades`.

### Error: "ejecución de scripts está deshabilitada"

**Problema**: PowerShell no permite ejecutar scripts por seguridad.

**Solución**:
```bash
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

### La página se queda cargando mucho tiempo

**Problema**: Puede ser una conexión lenta o el nodo de Hive está sobrecargado.

**Solución**: Espera un momento y vuelve a intentar. Si el problema persiste, verifica tu conexión a Internet.

---

## 🚀 Próximos pasos para aprender más

¡Felicidades por llegar hasta aquí! Si quieres seguir aprendiendo, te sugiero:

### 1. Modifica el código

Intenta hacer pequeños cambios para entender mejor cómo funciona:
- Cambia el tamaño de la imagen (`width=150` por otro número)
- Añade más información del perfil (como la biografía)
- Cambia los colores del botón

### 2. Aprende más sobre Streamlit

- Documentación oficial: https://docs.streamlit.io/
- Tutorial interactivo: https://streamlit.io/gallery

### 3. Aprende más sobre Beem

- Documentación: https://beem.readthedocs.io/
- Ejemplos: https://github.com/holgern/beem

### 4. Explora la blockchain de Hive

- Explorador de bloques: https://hiveblocks.com/
- Documentación de la API: https://developers.hive.io/

### 5. Proyectos sugeridos

Una vez que domines este proyecto, intenta crear:
- Un visor de posts de un usuario
- Un buscador de transacciones
- Un dashboard de estadísticas de Hive

---

## 🤝 ¿Necesitas ayuda?

Si tienes problemas o preguntas:

1. **Lee este README completo** - La mayoría de problemas comunes están aquí
2. **Busca en Google** - Copia el error exacto y búscalo
3. **Pregunta en comunidades de Hive** - Hay muchos desarrolladores dispuestos a ayudar

---

## 📄 Licencia

Este proyecto es de código abierto y libre para usar, modificar y distribuir.

---

**¡Feliz aprendizaje! 🎉**

