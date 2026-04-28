import numpy as np
def generate_population(pop_size, chrom_len, gene_range):
    return [np.random.randint(gene_range[0], gene_range[1] + 1, size=chrom_len) for _ in range(pop_size)]

def crossover(parent1, parent2):
    point = np.random.randint(1, len(parent1))
    return parent1[:point] + parent2[point:], parent2[:point] + parent1[point:]

def mutate(individual, mutation_rate):
    return [np.random.randint(0, 10) if np.random.rand() < mutation_rate else gene for gene in individual]

population = generate_population(4, 3, (0, 3))
print("Population:", population)

parent1, parent2 = [1, 2, 3, 4, 5], [5, 4, 3, 2, 1]
child1, child2 = crossover(parent1, parent2)
print("Crossover Result:", child1, child2)

mutated = mutate([1, 2, 3, 4, 5], 0.1)
print("Mutated Individual:", mutated)

