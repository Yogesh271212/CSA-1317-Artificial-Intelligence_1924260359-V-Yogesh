# P35: Genetic Algorithm for Optimizing a Simple Mathematical Function
# Objective: Maximize f(x) = -x^2 + 10x + 25 for x in range [0, 15]

import random

def fitness(x):
    return -(x ** 2) + 10 * x + 25


def genetic_algorithm(pop_size=10, generations=20, mutation_rate=0.2):
    random.seed(42)
    # Initialize population with random floats in [0, 15]
    population = [random.uniform(0, 15) for _ in range(pop_size)]

    for gen in range(1, generations + 1):
        # Sort population by fitness (descending)
        population.sort(key=fitness, reverse=True)
        best = population[0]

        if gen in (1, 5, 10, 20):
            print(f"Generation {gen:2d} | Best x = {best:.4f} | f(x) = {fitness(best):.4f}")

        # Selection: keep top half as parents
        parents = population[: pop_size // 2]

        # Crossover and Mutation to create next generation
        next_gen = parents[:]
        while len(next_gen) < pop_size:
            p1, p2 = random.sample(parents, 2)
            child = (p1 + p2) / 2.0  # Arithmetic crossover
            if random.random() < mutation_rate:
                child += random.uniform(-1.0, 1.0)
                child = max(0.0, min(15.0, child))
            next_gen.append(child)

        population = next_gen

    best_solution = max(population, key=fitness)
    print(f"\nOptimal Solution Found: x = {best_solution:.4f}, Max f(x) = {fitness(best_solution):.4f}")


if __name__ == "__main__":
    genetic_algorithm()
