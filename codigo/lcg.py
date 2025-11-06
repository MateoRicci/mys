class LCG:
    def __init__(self, seed: int):
        self.seed = seed
        self.a = 16807
        self.c = 0  # => multiplicativo = mixto
        self.m = 2**31 - 1

    def __call__(self, _):
        self.seed = (self.a * self.seed) % self.m
        return self.seed / (self.m + 1)