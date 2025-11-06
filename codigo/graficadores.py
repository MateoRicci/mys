import matplotlib.pyplot as plt
import numpy as np

def graficar_cola(datos_lcg, datos_xorshift, datos_mt, nombre_archivo='grafico_cola_comparativo.png'):
    """
    datos: tres listas de pares (tiempo, cantidad_personas) para cada generador
    """
    plt.figure(figsize=(12, 6))
    
    # Graficar datos de LCG
    tiempos_lcg = [t for t, _ in datos_lcg]
    personas_lcg = [p for _, p in datos_lcg]
    plt.plot(tiempos_lcg, personas_lcg, 'b-', label='LCG', alpha=0.7)
    
    # Graficar datos de Xorshift
    tiempos_xorshift = [t for t, _ in datos_xorshift]
    personas_xorshift = [p for _, p in datos_xorshift]
    plt.plot(tiempos_xorshift, personas_xorshift, 'r-', label='Xorshift32', alpha=0.7)
    
    # Graficar datos de MT
    tiempos_mt = [t for t, _ in datos_mt]
    personas_mt = [p for _, p in datos_mt]
    plt.plot(tiempos_mt, personas_mt, 'g-', label='MT19937', alpha=0.7)
    
    plt.title('Evolución de la cola en el tiempo - Comparación de Generadores')
    plt.xlabel('Tiempo (horas)')
    plt.ylabel('Cantidad de personas en la cola')
    plt.grid(True)
    plt.xlim(0, 48)
    plt.xticks(range(0, 49, 4))
    plt.legend()
    plt.tight_layout()
    plt.savefig(nombre_archivo)
    plt.close()

def graficar_tasa_utilizacion(tasa_lcg, tasa_xorshift, tasa_mt, nombre_archivo='histograma_utilizacion_comparativo.png'):
    """
    tasa_utilizacion: tres listas de valores entre 0 y 1 que representan la tasa de utilización por hora
    """
    horas = range(len(tasa_lcg))
    width = 0.25  # Ancho de las barras
    
    plt.figure(figsize=(15, 6))
    
    # Graficar barras para cada generador
    plt.bar([h - width for h in horas], tasa_lcg, width, label='LCG', alpha=0.7)
    plt.bar(horas, tasa_xorshift, width, label='Xorshift32', alpha=0.7)
    plt.bar([h + width for h in horas], tasa_mt, width, label='MT19937', alpha=0.7)
    
    plt.title('Tasa de Utilización del Servidor por Hora - Comparación de Generadores')
    plt.xlabel('Hora')
    plt.ylabel('Tasa de Utilización')
    plt.grid(True, axis='y')
    plt.xticks(range(0, len(tasa_lcg), 4))
    plt.ylim(0, 1)
    plt.legend()
    plt.tight_layout()
    plt.savefig(nombre_archivo)
    plt.close()

def graficar_tiempos_espera(tiempos_lcg, tiempos_xorshift, tiempos_mt, nombre_archivo='histograma_tiempos_espera_comparativo.png'):
    """
    Grafica la distribución de tiempos de espera para los tres generadores (en minutos).
    El eje x representa la cantidad de minutos y el eje y la cantidad de personas.
    Solo grafica hasta el mayor valor observado.
    """
    plt.figure(figsize=(15, 6))
    
    # Encontrar el último índice con valor > 0 en cada arreglo
    max_lcg = np.max(np.nonzero(tiempos_lcg)) if np.any(tiempos_lcg) else 0
    max_xorshift = np.max(np.nonzero(tiempos_xorshift)) if np.any(tiempos_xorshift) else 0
    max_mt = np.max(np.nonzero(tiempos_mt)) if np.any(tiempos_mt) else 0
    max_val = max(max_lcg, max_xorshift, max_mt)
    
    # El eje x son los minutos hasta el máximo observado
    x = np.arange(max_val + 1)
    width = 0.25
    
    # Graficar histogramas para cada generador
    plt.bar(x - width, tiempos_lcg[:max_val+1], width, label='LCG', alpha=0.7)
    plt.bar(x, tiempos_xorshift[:max_val+1], width, label='Xorshift32', alpha=0.7)
    plt.bar(x + width, tiempos_mt[:max_val+1], width, label='MT19937', alpha=0.7)
    
    plt.title('Distribución de Tiempos de Espera (minutos)')
    plt.xlabel('Tiempo de Espera (minutos)')
    plt.ylabel('Cantidad de Personas')
    plt.grid(True, axis='y')
    
    # Mostrar solo algunos ticks para no saturar el eje x
    if len(x) > 20:
        step = max(1, len(x) // 20)
        plt.xticks(x[::step])
    
    plt.legend()
    plt.tight_layout()
    plt.savefig(nombre_archivo)
    plt.close()

def graficar_tiempo_promedio(tiempo_lcg, tiempo_xorshift, tiempo_mt, nombre_archivo='grafico_tiempo_promedio_comparativo.png'):
    """
    tiempo_promedio: tres valores que representan el tiempo promedio por cliente para cada generador
    """
    generadores = ['LCG', 'Xorshift32', 'MT19937']
    tiempos = [tiempo_lcg, tiempo_xorshift, tiempo_mt]
    colores = ['blue', 'red', 'green']
    
    plt.figure(figsize=(10, 6))
    barras = plt.bar(generadores, tiempos, color=colores, alpha=0.7)
    
    # Agregar el valor encima de cada barra
    for barra in barras:
        altura = barra.get_height()
        plt.text(barra.get_x() + barra.get_width()/2., altura,
                f'{altura:.2f} min',
                ha='center', va='bottom')
    
    plt.title('Tiempo Promedio por Cliente - Comparación de Generadores')
    plt.xlabel('Generador')
    plt.ylabel('Tiempo Promedio (minutos)')
    plt.grid(True, axis='y')
    plt.ylim(0, max(tiempos) * 1.1)  # Dar un poco de espacio arriba para el texto
    plt.tight_layout()
    plt.savefig(nombre_archivo)
    plt.close()

def graficar_utilizacion_servidor(utilizacion_lcg, utilizacion_xorshift, utilizacion_mt, nombre_archivo='grafico_utilizacion_servidor_comparativo.png'):
    """
    utilizacion: tres valores que representan el porcentaje de utilización del servidor para cada generador
    """
    generadores = ['LCG', 'Xorshift32', 'MT19937']
    utilizaciones = [utilizacion_lcg, utilizacion_xorshift, utilizacion_mt]
    colores = ['blue', 'red', 'green']
    
    plt.figure(figsize=(10, 6))
    barras = plt.bar(generadores, utilizaciones, color=colores, alpha=0.7)
    
    # Agregar el valor encima de cada barra
    for barra in barras:
        altura = barra.get_height()
        plt.text(barra.get_x() + barra.get_width()/2., altura,
                f'{altura:.2f}%',
                ha='center', va='bottom')
    
    plt.title('Porcentaje de Utilización del Servidor - Comparación de Generadores')
    plt.xlabel('Generador')
    plt.ylabel('Porcentaje de Utilización (%)')
    plt.grid(True, axis='y')
    plt.ylim(0, 100)  # Porcentaje va de 0 a 100
    plt.tight_layout()
    plt.savefig(nombre_archivo)
    plt.close()

def graficar_tiempo_ejecucion(tiempo_lcg, tiempo_xorshift, tiempo_mt, nombre_archivo='grafico_tiempo_ejecucion_comparativo.png'):
    """
    tiempo_ejecucion: tres valores que representan el tiempo de ejecución en segundos para cada generador
    """
    generadores = ['LCG', 'Xorshift32', 'MT19937']
    tiempos = [tiempo_lcg, tiempo_xorshift, tiempo_mt]
    colores = ['blue', 'red', 'green']
    
    plt.figure(figsize=(10, 6))
    barras = plt.bar(generadores, tiempos, color=colores, alpha=0.7)
    
    # Agregar el valor encima de cada barra
    for barra in barras:
        altura = barra.get_height()
        plt.text(barra.get_x() + barra.get_width()/2., altura,
                f'{altura:.2f} s',
                ha='center', va='bottom')
    
    plt.title('Tiempo de Ejecución - Comparación de Generadores')
    plt.xlabel('Generador')
    plt.ylabel('Tiempo de Ejecución (segundos)')
    plt.grid(True, axis='y')
    plt.ylim(0, max(tiempos) * 1.1)  # Dar un poco de espacio arriba para el texto
    plt.tight_layout()
    plt.savefig(nombre_archivo)
    plt.close()

def graficar_tiempos_entre_arribos(tiempos_lcg, tiempos_xorshift, tiempos_mt, filename='grafico_tiempos_entre_arribos.png'):
    """
    Grafica la distribución de tiempos entre arribos para los tres generadores (en minutos).
    El eje x representa la cantidad de minutos y el eje y la cantidad de arribos.
    Solo grafica hasta el mayor valor observado.
    """
    plt.figure(figsize=(15, 6))
    
    # Encontrar el último índice con valor > 0 en cada arreglo
    max_lcg = np.max(np.nonzero(tiempos_lcg)) if np.any(tiempos_lcg) else 0
    max_xorshift = np.max(np.nonzero(tiempos_xorshift)) if np.any(tiempos_xorshift) else 0
    max_mt = np.max(np.nonzero(tiempos_mt)) if np.any(tiempos_mt) else 0
    max_val = max(max_lcg, max_xorshift, max_mt)
    
    # El eje x son los minutos hasta el máximo observado
    x = np.arange(max_val + 1)
    width = 0.25
    
    # Graficar histogramas para cada generador
    plt.bar(x - width, tiempos_lcg[:max_val+1], width, label='LCG', alpha=0.7)
    plt.bar(x, tiempos_xorshift[:max_val+1], width, label='Xorshift32', alpha=0.7)
    plt.bar(x + width, tiempos_mt[:max_val+1], width, label='MT19937', alpha=0.7)
    
    plt.title('Distribución de Tiempos entre Arribos (minutos)')
    plt.xlabel('Tiempo entre arribos (minutos)')
    plt.ylabel('Cantidad de arribos')
    plt.grid(True, axis='y')
    
    # Mostrar solo algunos ticks para no saturar el eje x
    if len(x) > 20:
        step = max(1, len(x) // 20)
        plt.xticks(x[::step])
    
    plt.legend()
    plt.tight_layout()
    plt.savefig(filename)
    plt.close()

def graficar_tiempos_servicio(tiempos_lcg, tiempos_xorshift, tiempos_mt, filename='grafico_tiempos_servicio.png'):
    """
    Grafica la distribución de tiempos de servicio para los tres generadores.
    
    Args:
        tiempos_lcg: Array con la distribución normalizada de tiempos de servicio para LCG
        tiempos_xorshift: Array con la distribución normalizada de tiempos de servicio para Xorshift32
        tiempos_mt: Array con la distribución normalizada de tiempos de servicio para MT19937
        filename: Nombre del archivo donde se guardará el gráfico
    """
    plt.figure(figsize=(12, 6))
    
    # Crear el eje x (tiempos en minutos)
    x = np.arange(len(tiempos_lcg))
    width = 0.25  # Ancho de las barras
    
    # Graficar histogramas para cada generador
    plt.bar([i - width for i in x], tiempos_lcg, width, label='LCG', alpha=0.7)
    plt.bar(x, tiempos_xorshift, width, label='Xorshift32', alpha=0.7)
    plt.bar([i + width for i in x], tiempos_mt, width, label='MT19937', alpha=0.7)
    
    # Configurar el gráfico
    plt.title('Distribución de Tiempos entre Inicios de Atención')
    plt.xlabel('Tiempo entre inicios de atención (minutos)')
    plt.ylabel('Frecuencia normalizada')
    plt.grid(True, axis='y')
    plt.legend()
    
    # Ajustar los límites del eje x para mostrar solo hasta donde hay datos significativos
    max_val = max(np.max(tiempos_lcg), np.max(tiempos_xorshift), np.max(tiempos_mt))
    plt.ylim(0, max_val * 1.1)  # Agregar 10% de espacio arriba
    
    # Mostrar solo algunos ticks para no saturar el eje x
    if len(x) > 20:
        step = max(1, len(x) // 20)
        plt.xticks(x[::step])
    
    # Guardar el gráfico
    plt.savefig(filename)
    plt.close()

def graficar_tiempos_servicio_segundos(tiempos_lcg, tiempos_xorshift, tiempos_mt, filename='grafico_tiempos_servicio_segundos.png'):
    """
    Grafica la distribución de tiempos de servicio en segundos para los tres generadores.
    
    Args:
        tiempos_lcg: Array con la distribución normalizada de tiempos de servicio para LCG
        tiempos_xorshift: Array con la distribución normalizada de tiempos de servicio para Xorshift32
        tiempos_mt: Array con la distribución normalizada de tiempos de servicio para MT19937
        filename: Nombre del archivo donde se guardará el gráfico
    """
    plt.figure(figsize=(15, 6))
    
    # Crear el eje x (tiempos en segundos)
    x = np.arange(len(tiempos_lcg))
    width = 0.25  # Ancho de las barras
    
    # Graficar histogramas para cada generador
    plt.bar([i - width for i in x], tiempos_lcg, width, label='LCG', alpha=0.7)
    plt.bar(x, tiempos_xorshift, width, label='Xorshift32', alpha=0.7)
    plt.bar([i + width for i in x], tiempos_mt, width, label='MT19937', alpha=0.7)
    
    # Configurar el gráfico
    plt.title('Distribución de Tiempos entre Inicios de Atención (Segundos)')
    plt.xlabel('Tiempo entre inicios de atención (segundos)')
    plt.ylabel('Frecuencia normalizada')
    plt.grid(True, axis='y')
    plt.legend()
    
    # Ajustar los límites del eje x para mostrar solo hasta donde hay datos significativos
    max_val = max(np.max(tiempos_lcg), np.max(tiempos_xorshift), np.max(tiempos_mt))
    plt.ylim(0, max_val * 1.1)  # Agregar 10% de espacio arriba
    
    # Mostrar solo algunos ticks para no saturar el eje x
    if len(x) > 20:
        step = max(1, len(x) // 20)
        plt.xticks(x[::step])
    
    # Guardar el gráfico
    plt.savefig(filename)
    plt.close()