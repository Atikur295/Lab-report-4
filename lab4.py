import random

# Parameters
N = 8
POPULATION_SIZE = 100
MUTATION_RATE = 0.1
MAX_GENERATIONS = 1000

# Fitness function
def fitness(chromosome):
    non_attacking = 0
    max_pairs = N * (N - 1) // 2
    
    for i in range(N):
        for j in range(i + 1, N):
            if chromosome[i] != chromosome[j] and \
               abs(chromosome[i] - chromosome[j]) != j - i:
                non_attacking += 1
                
    return non_attacking

# Generate initial population
def generate_population():
    return [[random.randint(0, N - 1) for _ in range(N)]
            for _ in range(POPULATION_SIZE)]

# Selection
def selection(population):
    population.sort(key=lambda x: fitness(x), reverse=True)
    return population[:POPULATION_SIZE // 2]

# Crossover
def crossover(parent1, parent2):
    point = random.randint(1, N - 2)
    child = parent1[:point] + parent2[point:]
    return child

# Mutation
def mutate(chromosome):
    if random.random() < MUTATION_RATE:
        index = random.randint(0, N - 1)
        chromosome[index] = random.randint(0, N - 1)

# Genetic Algorithm
def genetic_algorithm():
    population = generate_population()
    max_fitness = N * (N - 1) // 2

    for generation in range(MAX_GENERATIONS):
        population = selection(population)
        new_population = population.copy()

        while len(new_population) < POPULATION_SIZE:
            p1, p2 = random.sample(population, 2)
            child = crossover(p1, p2)
            mutate(child)
            new_population.append(child)

        population = new_population

        best = max(population, key=fitness)
        if fitness(best) == max_fitness:
            print("Solution found in generation:", generation)
            return best

    return None

# Run the algorithm
solution = genetic_algorithm()
print("Solution:", solution)
