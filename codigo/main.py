from xorshift import Xorshift32
from lcg import LCG
from mt19937 import MT19937
from sim import n_sims
from graficadores import (graficar_cola, graficar_tasa_utilizacion, graficar_tiempos_espera, 
                         graficar_tiempo_promedio, graficar_utilizacion_servidor, graficar_tiempo_ejecucion,
                         graficar_tiempos_entre_arribos, graficar_tiempos_servicio, graficar_tiempos_servicio_segundos)
import time
import os

def main():
    nsim = 1000

    # SIMULAR PARA EL GENERADOR LCG

    seed_lcg = 12345
    lcg_gen = LCG(seed_lcg)
    tiempo_de_ejecucion_lcg = time.time()
    (tasa_de_utilicacion_por_hora_lcg, tiempo_promedio_por_cliente_total_lcg, 
     tiempos_espera_normalizados_lcg, porcentaje_de_ocupacion_total_lcg, 
     evolucion_de_la_cola_lcg, tiempos_entre_arribos_lcg) = n_sims(nsim, lcg_gen)
    tiempo_de_ejecucion_lcg = time.time() - tiempo_de_ejecucion_lcg

    # SIMULAR PARA EL GENERADOR XORSHIFT

    seed_xorshift = 12345
    xorshift_gen = Xorshift32(seed_xorshift)
    tiempo_de_ejecucion_xorshift = time.time()
    (tasa_de_utilicacion_por_hora_xorshift, tiempo_promedio_por_cliente_total_xorshift, 
     tiempos_espera_normalizados_xorshift, porcentaje_de_ocupacion_total_xorshift, 
     evolucion_de_la_cola_xorshift, tiempos_entre_arribos_xorshift) = n_sims(nsim, xorshift_gen)
    tiempo_de_ejecucion_xorshift = time.time() - tiempo_de_ejecucion_xorshift

    # SIMULAR PARA EL GENERADOR MT

    seed_mt = 12345
    mt = MT19937(seed_mt)
    tiempo_de_ejecucion_mt = time.time()
    (tasa_de_utilicacion_por_hora_mt, tiempo_promedio_por_cliente_total_mt, 
     tiempos_espera_normalizados_mt, porcentaje_de_ocupacion_total_mt, 
     evolucion_de_la_cola_mt, tiempos_entre_arribos_mt) = n_sims(nsim, mt)
    tiempo_de_ejecucion_mt = time.time() - tiempo_de_ejecucion_mt
    
    # Graficar comparaciones
    graficar_cola(evolucion_de_la_cola_lcg, evolucion_de_la_cola_xorshift, evolucion_de_la_cola_mt)
    graficar_tasa_utilizacion(tasa_de_utilicacion_por_hora_lcg, tasa_de_utilicacion_por_hora_xorshift, tasa_de_utilicacion_por_hora_mt)
    graficar_tiempos_espera(tiempos_espera_normalizados_lcg, tiempos_espera_normalizados_xorshift, tiempos_espera_normalizados_mt)
    graficar_tiempo_promedio(tiempo_promedio_por_cliente_total_lcg, tiempo_promedio_por_cliente_total_xorshift, tiempo_promedio_por_cliente_total_mt)
    graficar_utilizacion_servidor(porcentaje_de_ocupacion_total_lcg, porcentaje_de_ocupacion_total_xorshift, porcentaje_de_ocupacion_total_mt)
    graficar_tiempo_ejecucion(tiempo_de_ejecucion_lcg, tiempo_de_ejecucion_xorshift, tiempo_de_ejecucion_mt)
    graficar_tiempos_entre_arribos(tiempos_entre_arribos_lcg, tiempos_entre_arribos_xorshift, tiempos_entre_arribos_mt)
    graficar_tiempos_servicio(tiempos_espera_normalizados_lcg, tiempos_espera_normalizados_xorshift, tiempos_espera_normalizados_mt)
    graficar_tiempos_servicio_segundos(tiempos_espera_normalizados_lcg, tiempos_espera_normalizados_xorshift, tiempos_espera_normalizados_mt)
    

if __name__ == '__main__':
    main()




