<h1> TRABAJO ESPECIAL MODELOS Y SIMULACIÓN </h1>

<h2> Joaquin Dubois, Mateo Ricci Villarruel </h2>

<h3> Distribución del código</h3>

Para este trabajo práctico dividimos el codigo en los siguientes archivos:

* Código de los generadores: _lcg.py_, _xorshift.py_, _mt19937_. En estos archivos se encuentra la implementacion de los generadores.

* Para hacer un analisis del funcionamineto de los genreadores, creamos el archivo _generadores.py_ donde llevamos a cabo pruebas de distribucion, esperanza, varianza, eficiencia.

* Código de la simulacion: En el archivo _sim.py_ llevamos a cabo las n-simulaciones del trabajo con un generador especifico. Ayudandonos con las funciones de _funciones.py_ en las cuales implementamos una función para obtener cada dato que necesitabamos para nuestro análisis.

* Codigo principal: En el archivo _main.py_ hacemos las 3 llamadas a las n-simulaciones, 1 con cada generador y luego generamos los graficos con los resultados obtenidos, utilizando las funciones que se encuentran en _graficadores.py_.

<h3> Ejecución del codigo </h3>

Para la ejecución del codigo vamos a necesitar las librerias numpy y matplotlib, las cuales pueden ser instaldas a través del siguiente comando utilizando un entorno virtual (En un sistema operativo linux)

```bash
python3 -m venv .venv
source .venv/bin/activate
pip3 install -r requirements.txt
```

Ahora con las dependencias instaladas podemos ejectuar los siguientes archivos:

* _main.py_: Aqui ejecútaremos las simulaciones y obtendremos los graficos como resultado.
```bash
python3 main.py
```

* _generadores.py_: Aqui ejectuaremos pruebas sobre los generadores y obtenendremos estadisticas sobre los generadores.
```bash
python3 generadores.py
```