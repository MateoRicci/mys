class Xorshift32:
    def __init__(self, seed: int):
        self.state = [seed]

    def __call__(self, _):
        x = self.state[0]
        x ^= (x << 13) & 0xFFFFFFFF
        x ^= (x >> 17) & 0xFFFFFFFF
        x ^= (x << 5) & 0xFFFFFFFF
        self.state[0] = x & 0xFFFFFFFF  # Asegura que siga siendo un entero de 32 bits
        return self.state[0] / 0xFFFFFFFF