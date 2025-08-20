import random
import matplotlib.pyplot as plt
import numpy as np


def init_population(size, lower_bound, upper_bound):
    population = []
    for _ in range(size):
        individual = (
            random.randint(lower_bound, upper_bound),
            random.randint(lower_bound, upper_bound),
            random.randint(lower_bound, upper_bound),
        )
        population.append(individual)
    return population


pop_size = 10
lower_bound = 1
upper_bound = 12

population = init_population(pop_size, lower_bound, upper_bound)

for dt in population:
    print(dt)

print(" ")


def encoding_chromosome(population):
    encoding = []

    for i in range(len(population)):
        binary_str = " "
        for dt in population[i]:
            binary_str = "".join(f"{dt:04b}" for dt in population[i])

        print(binary_str)
        encoding.append(binary_str)


encoding_chromosome(population)
