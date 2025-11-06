from xorshift import Xorshift32
from lcg import LCG
from mt19937 import MT19937
import numpy as np
import time

if __name__ == '__main__':
    n_valores = 1000000  # Número de valores a generar
    # Inicializar generadores con la misma seed
    seed = 12345
    lcg_gen = LCG(seed)
    xorshift_gen = Xorshift32(seed)
    mt_gen = MT19937(seed)

    # Generar valores
    tiempo_lcg = time.time()
    valores_lcg = [lcg_gen(None) for _ in range(n_valores)]
    tiempo_lcg = time.time() - tiempo_lcg

    tiempo_xorshift = time.time()
    valores_xorshift = [xorshift_gen(None) for _ in range(n_valores)]
    tiempo_xorshift = time.time() - tiempo_xorshift

    tiempo_mt = time.time()
    valores_mt = [mt_gen(None) for _ in range(n_valores)]
    tiempo_mt = time.time() - tiempo_mt

    print("Resultados teoricos")
    print("Media: 0.5")
    print("Desviación estándar: " + str(np.sqrt(1/12)))

    print(f"\nResultados de los generadores de números aleatorios con {n_valores} generados:")

    print("\nLCG:")
    print(f"Media: {np.mean(valores_lcg):.6f}")
    print(f"Desviación estándar: {np.std(valores_lcg):.6f}")
    print(f"Mínimo: {min(valores_lcg):.6f}")
    print(f"Máximo: {max(valores_lcg):.6f}")
    print(f"Tiempo de generación: {tiempo_lcg:.6f} segundos")
    
    print("\nXorshift32:")
    print(f"Media: {np.mean(valores_xorshift):.6f}")
    print(f"Desviación estándar: {np.std(valores_xorshift):.6f}")
    print(f"Mínimo: {min(valores_xorshift):.6f}")
    print(f"Máximo: {max(valores_xorshift):.6f}")
    print(f"Tiempo de generación: {tiempo_xorshift:.6f} segundos")

    print("\nMT19937:")
    print(f"Media: {np.mean(valores_mt):.6f}")
    print(f"Desviación estándar: {np.std(valores_mt):.6f}")
    print(f"Mínimo: {min(valores_mt):.6f}")
    print(f"Máximo: {max(valores_mt):.6f}")
    print(f"Tiempo de generación: {tiempo_mt:.6f} segundos")
