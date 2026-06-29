# Guía de Configuración del Proyecto (Setup)

Esta guía describe los pasos necesarios para preparar el entorno de desarrollo de **JustIA Colombia**.

---

# 1. Verificar las versiones de Python instaladas

Listar todas las versiones de Python disponibles en Windows:

```powershell
py -0
```

Listar las versiones junto con su ubicación:

```powershell
py -0p
```

Verificar la versión predeterminada de Python:

```powershell
python --version
```

---

# 2. Crear el entorno virtual

Crear un entorno virtual utilizando Python 3.12:

```powershell
py -3.12 -m venv .venv
```

Si solamente existe una versión instalada:

```powershell
python -m venv .venv
```

---

# 3. Activar el entorno virtual

### PowerShell

```powershell
.\.venv\Scripts\Activate.ps1
```

### CMD

```cmd
.venv\Scripts\activate.bat
```

Una vez activado, la terminal mostrará algo similar a:

```text
(.venv) F:\Windows\Programming\Builder\Uniasturias\justia-colombia>
```

---

# 4. Desactivar el entorno virtual

```powershell
deactivate
```

---

# 5. Actualizar pip

```powershell
python -m pip install --upgrade pip
```

Verificar la versión instalada:

```powershell
pip --version
```

---

# 6. Instalar todas las dependencias del proyecto

```powershell
pip install -r requirements.txt
```

---

# 7. Instalar una dependencia individual

Ejemplo:

```powershell
pip install pandas
```

---

# 8. Listar los paquetes instalados

```powershell
pip list
```

Obtener información de un paquete:

```powershell
pip show pandas
```

---

# 9. Guardar las dependencias instaladas

Generar el archivo requirements.txt:

```powershell
pip freeze > requirements.txt
```

---

# 10. Eliminar el entorno virtual

Eliminar la carpeta del entorno virtual:

```powershell
Remove-Item -Recurse -Force .venv
```

o eliminarla manualmente desde el explorador de archivos.

---

# 11. Verificar el intérprete de Python utilizado

```powershell
where python
```

Verificar el ejecutable del entorno virtual:

```powershell
python -c "import sys; print(sys.executable)"
```

---

# 12. Seleccionar el intérprete en Visual Studio Code

1. Presionar **Ctrl + Shift + P**.
2. Buscar **Python: Select Interpreter**.
3. Seleccionar:

```text
.venv\Scripts\python.exe
```

---

# 13. Buenas prácticas

* Utilizar siempre **Python 3.12** para este proyecto.
* Crear un entorno virtual independiente para cada proyecto.
* No subir la carpeta `.venv` al repositorio.
* Instalar las dependencias únicamente desde `requirements.txt`.
* Mantener actualizado el archivo `requirements.txt` cuando se agreguen nuevas librerías.
