from math import log, pi, cos
import numpy as np

def lamda_t(t : float) -> float:
    '''
    Calcula la tasa de llegada de clientes en el tiempo t
    Entradas:
        t: float - Tiempo en horas
    Salidas:
        lamda_t: float - Tasa de llegada de clientes en el tiempo t
    '''
    return 20 + 10 * cos(pi * t / 12)

def tiempo_de_atencion(rand_fun : callable) -> float:
    '''
    Calcula el tiempo de atencion de un cliente
    Entradas:
        rand_fun: callable - Generador de numeros aleatorios
    Salidas:
        tiempo_de_atencion: float - Tiempo de atencion de un cliente
    '''
    lamda = 35
    U = 1-rand_fun(None)
    return -log(U)/lamda

def simular_poisson(T : int, rand_fun : callable) -> tuple[int, list[float]]:
    'Devuelve el numero de eventos NT(Numero de clientes que llegan) y los tiempos en Eventos (tiempos (en horas) de llegada de cada cliente)'
    'lamda_t(t): intensidad, lamda_t(t)<=lamda'
    'lamda: tasa de llegada de clientes tiene distribución exponencial con mu = 35'
    lamda = 30 # Valor maximo de lamda_t(t)
    NT = 0
    Eventos = []
    U = 1 - rand_fun(None)
    t = -log(U) / lamda
    while t <= T:
        V = rand_fun(None)
        if V < lamda_t(t) / lamda:
            NT += 1
            Eventos.append(t)
        t += -log(1 - rand_fun(None)) / lamda
    return NT, Eventos

def calcular_tiempo_promedio_atencion(atenciones: list[float], NT: int) -> float:
    '''
    Calcula el tiempo promedio de atencion de los clientes
    Entradas:
        atenciones: list[float] - Tiempos de atencion de los clientes
        NT: int - Numero de clientes
    Salidas:
        tiempo_promedio: float - Tiempo promedio de atencion de los clientes
    '''
    tiempo_promedio = 0
    for i in range(NT):
        tiempo_promedio += atenciones[i]
    return tiempo_promedio / NT

def calcular_tasa_utilizacion_hora(entrada_salida: list[list[float]], atenciones: list[float], NT: int) -> list[float]:
    '''
    Calcula la tasa de utilizacion del servidor por hora
    Entradas:
        entrada_salida: list[list[float]] - Tiempos de llegada y salida de los clientes
        atenciones: list[float] - Tiempos de atencion de los clientes
        NT: int - Numero de clientes
    Salidas:
        tasa_utilizacion: list[float] - Tasa de utilizacion de la sala de espera por hora
    '''
    tasa_utilizacion = [0] * 49
    salida_anterior = 0
    
    for i in range(NT):
        ingreso = entrada_salida[i][0]
        salida = max(salida_anterior, ingreso) + atenciones[i]
        empieza = salida - atenciones[i]
        
        if int(empieza) != int(salida):
            # En este caso, el cliente se empieza a atender en una hora y termina en otra
            # Entonces tenemos que sumar en las 2
            hora_salida = int(salida)
            hora_empieza = int(empieza)
            if hora_salida < 48: # Si se pasa del 48 no lo tengo en cuenta
                tasa_utilizacion[hora_salida] += salida - hora_salida
            if hora_empieza < 48: # Si se pasa del 48 no lo tengo en cuenta
                tasa_utilizacion[hora_empieza] += hora_salida - empieza
        else:
            hora_empieza = int(empieza)
            if hora_empieza < 48: # Si se pasa del 48 no lo tengo en cuenta
                tasa_utilizacion[hora_empieza] += atenciones[i]
        
        salida_anterior = salida
    
    return tasa_utilizacion

def calcular_tiempos_espera(llegadas: list[float], atenciones: list[float], NT: int) -> list[int]:
    '''
    Calcula los tiempos de espera de los clientes en minutos enteros.
    Entradas:
        llegadas: list[float] - Tiempos de llegada de los clientes
        atenciones: list[float] - Tiempos de atencion de los clientes
        NT: int - Numero de clientes
    Salidas:
        tiempos_espera: list[int] - Tiempos de espera de los clientes en minutos (redondeados)
    '''
    salida_anterior = 0
    tiempos_espera = []
    
    for i in range(NT):
        ingreso = llegadas[i]
        empieza = max(salida_anterior, ingreso)
        salida = empieza + atenciones[i] 
        tiempo_espera_min = round((empieza - ingreso) * 60) # tiempo de espera en minutos, redondeado
        tiempos_espera.append(tiempo_espera_min)
        salida_anterior = salida
    
    return tiempos_espera

def calcular_tiempos_llegada_salida(llegadas: list[float], atenciones: list[float], NT: int) -> list[list[float]]:
    '''
    Calcula los tiempos de llegada y salida de los clientes
    Se utiliza para hacer otros calculos de manera mas simple
    Entradas:
        llegadas: list[float] - Tiempos de llegada de los clientes
        atenciones: list[float] - Tiempos de atencion de los clientes
        NT: int - Numero de clientes
    Salidas:
        tiempos_llegada_salida: list[list[float]] - Tiempos de llegada y salida de los clientes
    '''
    tiempos_llegada_salida = []
    salida_anterior = 0
    
    for i in range(NT):
        ingreso = llegadas[i]
        salida = max(salida_anterior, ingreso) + atenciones[i]
        tiempos_llegada_salida.append([ingreso, salida])
        salida_anterior = salida
    
    return tiempos_llegada_salida

def calcular_porcentaje_ocupacion(llegadas: list[float], atenciones: list[float], NT: int) -> float:
    '''
    Calcula el porcentaje de ocupacion total del servidor
    Entradas:
        llegadas: list[float] - Tiempos de llegada de los clientes
        atenciones: list[float] - Tiempos de atencion de los clientes
        NT: int - Numero de clientes
    Salidas:
        porcentaje_ocupacion: float - Porcentaje de ocupacion de la sala de espera
    '''
    salida_anterior = 0
    porcentaje_ocupacion = 0
    
    for i in range(NT):
        ingreso = llegadas[i]
        salida = max(salida_anterior, ingreso) + atenciones[i]
        porcentaje_ocupacion += salida - ingreso
        salida_anterior = salida
    
    return porcentaje_ocupacion

def calcular_cola_tiempo(llegadas_y_salidas: list[list[float]], NT: int) -> list[int]:
    '''
    Calcula la evolucion de la cola en el tiempo
    Entradas:
        llegadas_y_salidas: list[list[float]] - Tiempos de llegada y salida de los clientes
        NT: int - Numero de clientes
    Salidas:
        cola_tiempo: list[int] - Cola en el tiempo
    '''
    cola = []
    for i in range(NT):
        cola.append([llegadas_y_salidas[i][0], 0])  # 0 = llegada
        cola.append([llegadas_y_salidas[i][1], 1])  # 1 = salida
    
    cola.sort()
    
    cola_tiempo = np.zeros(2880)
    personas_en_cola = 0
    tiempo_actual = 0
    
    for tiempo, tipo in cola:
        tiempo_minutos = int(tiempo * 60)
        
        while tiempo_actual < tiempo_minutos and tiempo_actual < 2880: #2880 es el numero de minutos en 48 horas
            cola_tiempo[tiempo_actual] = personas_en_cola
            tiempo_actual += 1
        
        if tipo == 0:  # llegada
            personas_en_cola += 1
        else:  # salida
            personas_en_cola = max(0, personas_en_cola - 1)
    
    while tiempo_actual < 2880:
        cola_tiempo[tiempo_actual] = personas_en_cola
        tiempo_actual += 1
    
    return cola_tiempo