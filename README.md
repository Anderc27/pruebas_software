# Proyecto Python con Unittest

Este proyecto es un ejemplo básico de cómo configurar un entorno en *Python* y realizar pruebas unitarias con *unittest*.

Version de Python 3.13.3

---

## 1. Creación del proyecto y configuración inicial

1. Crea una carpeta para tu proyecto y entra en ella:
```bash
mkdir pruebas_software
cd pruebas_software
```

2. (Opcional) Crea un entorno virtual:
```bash
python -m venv v1
```

3. Activa el entorno virtual:
- En **Windows**:
```bash
v1\Scripts\activate
```

---

## 2. Instalación de librerías necesarias

Para este ejemplo usaremos únicamente la librería estándar `unittest`, por lo que **no es necesario instalar nada adicional**.

---

## 3. Estructura de carpetas y archivos

```
pruebas_software/
  ├── src/
  │   └── suma.py
  ├── test/
  │   └── testeo.py
  ├── README.md
```

---

## 4. Creación del archivo a probar (src/suma.py)

```python
def sumar(a, b):
    a + b

if __name__ == "__main__":
    print("Resultado:", sumar(3, 5))
```

---

## 5. Creación del archivo de prueba (test/test_suma.py)

```python
import unittest
from src.suma import sumar

class TestSuma(unittest.TestCase):
    
    def test_suma_enteros(self):
        self.assertEqual(sumar(2, 3), 5)
    
    def test_suma_negativos(self):
        self.assertEqual(sumar(-2, -3), -5)
    
    def test_suma_mixto(self):
        self.assertEqual(sumar(-2, 3), 1)

if __name__ == '__main__':
    unittest.main()
```

- *class TestSuma* → Agrupa pruebas relacionadas.  
- *test_...* → Cada método define un caso de prueba.  
- *assertEqual(...)* → Verifica que el resultado sea el esperado.

---

## 6. Ejecución de las pruebas

Desde la raíz del proyecto ejecuta:

```bash
python -m unittest discover -s test -v
```

---

## 7. Resultado esperado

```
....
----------------------------------------------------------------------

test_suma_enteros (testeo.TestSuma.test_suma_enteros) ... ok
test_suma_mixto (testeo.TestSuma.test_suma_mixto) ... ok
test_suma_negativos (testeo.TestSuma.test_suma_negativos) ... ok
----------------------------------------------------------------------
Ran 3 tests in 0.002s

OK

---

Se puede verificar que cada validacion correcta aparece con ok.  
Si algún test falla, aparecerá un `F` y el detalle del error.  

---
