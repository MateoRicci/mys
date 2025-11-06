from funciones import simular_poisson, tiempo_de_atencion, calcular_tiempo_promedio_atencion, calcular_tiempos_espera, calcular_tiempos_llegada_salida, calcular_porcentaje_ocupacion, calcular_tasa_utilizacion_hora, calcular_cola_tiempo
import numpy as np

def n_sims(nsims: int, rand_fun : callable):
    #valores a devolver
    tiempo_promedio_por_cliente = 0
    porcentaje_de_ocupacion_total = 0
    tasa_de_utilicacion_por_hora = [0] * 49
    cola = np.zeros(2880)
    max_espera_minutos = 32 # vimos que no llega nunca a esperar mas de 32
    max_arribo_minutos = 60    # 1 hora en minutos
    tiempos_espera_totales = np.zeros(max_espera_minutos)
    tiempos_entre_arribos_totales = np.zeros(max_arribo_minutos)

    for _ in range(nsims):
        NT, Llegadas = simular_poisson(48, rand_fun)
        Atenciones = [tiempo_de_atencion(rand_fun) for _ in range(NT)]

        # Calcular tiempos entre arribos en minutos (redondeados)
        for i in range(1, len(Llegadas)):
            tiempo_entre_arribos = round((Llegadas[i] - Llegadas[i-1]) * 60) # en minutos
            if 0 <= tiempo_entre_arribos < max_arribo_minutos:
                tiempos_entre_arribos_totales[tiempo_entre_arribos] += 1

        # Calcular tiempos de espera en minutos
        tiempos_espera = calcular_tiempos_espera(Llegadas, Atenciones, NT)
        for t in tiempos_espera:
            if 0 <= t < max_espera_minutos:
                tiempos_espera_totales[t] += 1

        # Calcular tiempo promedio de atención
        tiempo_promedio_por_cliente += calcular_tiempo_promedio_atencion(Atenciones, NT)

        # Nos va a servir para los calculos de la cola y la tasa de utilizacion
        llegadas_y_salidas = calcular_tiempos_llegada_salida(Llegadas, Atenciones, NT)

        # Calcular tasa de utilización por hora
        tasa_utilizacion = calcular_tasa_utilizacion_hora(llegadas_y_salidas, Atenciones, NT)
        for i in range(48):
            tasa_de_utilicacion_por_hora[i] += tasa_utilizacion[i]

        # Calcular cola en el tiempo
        cola_tiempo = calcular_cola_tiempo(llegadas_y_salidas, NT)
        cola += cola_tiempo

        # Calcular porcentaje de ocupación
        porcentaje_ocupacion = calcular_porcentaje_ocupacion(Llegadas, Atenciones, NT)
        porcentaje_de_ocupacion_total += (porcentaje_ocupacion * 48) / 100

    # Normalización final
    for i in range(48):
        tasa_de_utilicacion_por_hora[i] /= nsims

    cola /= nsims
    tiempos_espera_totales /= nsims
    tiempos_entre_arribos_totales /= nsims
    porcentaje_de_ocupacion_total /= nsims
    tiempo_promedio_por_cliente = (tiempo_promedio_por_cliente / nsims) * 60

    # Convertir la cola al formato esperado para graficarla
    cola_para_graficar = []
    for i in range(2880):
        if i % 60 == 0:
            cola_para_graficar.append([i/60, cola[i]])
            
    return (tasa_de_utilicacion_por_hora, tiempo_promedio_por_cliente, 
            tiempos_espera_totales, porcentaje_de_ocupacion_total, 
            cola_para_graficar, tiempos_entre_arribos_totales)