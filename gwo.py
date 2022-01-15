"""
Grey Wolf Optimizer (GWO), used to optimize PWM duty cycle output.

Recovered from the original project report, which included this code in
full. The original project files didn't survive, this is transcribed
directly from the paper, not a rewrite.
"""
import random
import math  # cos() for Rastrigin
import copy  # array-copying convenience


def fitness_rastrigin(position):
    fitness_value = 0.0
    for i in range(len(position)):
        xi = position[i]
        fitness_value += (xi * xi) - (10 * math.cos(2 * math.pi * xi))
    return fitness_value


class wolf:
    def __init__(self, fitness, dim, minx, maxx, seed):
        self.rnd = random.Random(seed)
        self.position = [0.0 for i in range(dim)]

        for i in range(dim):
            self.position[i] = ((maxx - minx) * self.rnd.random() + minx)
        self.fitness = fitness(self.position)  # curr fitness


def gwo(fitness, max_iter, n, dim, minx, maxx):
    rnd = random.Random(0)

    # create n random wolves
    population = [wolf(fitness, dim, minx, maxx, i) for i in range(n)]

    # sort the population in asc order based on fitness values
    population = sorted(population, key=lambda temp: temp.fitness)

    # best 3 solutions are called alpha, beta and gamma
    alpha_wolf, beta_wolf, gamma_wolf = copy.copy(population[:3])

    Iter = 0
    while Iter < max_iter:
        if Iter % 10 == 0 and Iter > 1:
            print("Iter = " + str(Iter) + " best fitness = %.3f" % alpha_wolf.fitness)

        # linearly decreased from 2 to 0
        a = 2 * (1 - Iter / max_iter)

        for i in range(n):
            A1, A2, A3 = (
                a * (2 * rnd.random() - 1),
                a * (2 * rnd.random() - 1),
                a * (2 * rnd.random() - 1),
            )
            C1, C2, C3 = 2 * rnd.random(), 2 * rnd.random(), 2 * rnd.random()

            X1 = [0.0 for i in range(dim)]
            X2 = [0.0 for i in range(dim)]
            X3 = [0.0 for i in range(dim)]
            Xnew = [0.0 for i in range(dim)]

            for j in range(dim):
                X1[j] = alpha_wolf.position[j] - A1 * abs(
                    C1 - alpha_wolf.position[j] - population[i].position[j]
                )
                X2[j] = beta_wolf.position[j] - A2 * abs(
                    C2 - beta_wolf.position[j] - population[i].position[j]
                )
                X3[j] = gamma_wolf.position[j] - A3 * abs(
                    C3 - gamma_wolf.position[j] - population[i].position[j]
                )
                Xnew[j] += X1[j] + X2[j] + X3[j]

            for j in range(dim):
                Xnew[j] /= 3.0

            fnew = fitness(Xnew)

            # greedy selection
            if fnew < population[i].fitness:
                population[i].position = Xnew
                population[i].fitness = fnew

        population = sorted(population, key=lambda temp: temp.fitness)
        alpha_wolf, beta_wolf, gamma_wolf = copy.copy(population[:3])
        Iter += 1

    return alpha_wolf.position


num_particles = 50
max_iter = 100
dim = 1
fitness = fitness_rastrigin


def pwm_optimize(expected_val, err_val, angle):
    """
    Returns the PWM duty cycle adjustment and the corresponding left/right
    motor output needed to reduce the error between expected_val and
    err_val, for a motor with a 12V supply and a 256-step duty cycle.
    """
    best_position = gwo(fitness, max_iter, num_particles, dim, -10.0, 10.0)
    err_reducer = best_position[0]
    diff = expected_val - err_val
    d = ((256 * diff) / 90) + (err_val * err_reducer)

    if angle >= 10:
        right_motor = (d / 256) * 12
        left_motor = 0
    elif angle >= -5:
        right_motor = (d / 256) * 12
        left_motor = (d / 256) * 12
    else:
        right_motor = 0
        left_motor = (d / 256) * 12

    return d, right_motor, left_motor


if __name__ == "__main__":
    print("\nBegin grey wolf optimization on rastrigin function\n")
    print("Goal is to minimize Rastrigin's function in " + str(dim) + " variables")
    print("Setting num_particles = " + str(num_particles))
    print("Setting max_iter = " + str(max_iter))
    print("\nStarting GWO algorithm\n")

    best_position = gwo(fitness, max_iter, num_particles, dim, -255, 255)

    print("\nGWO completed\n")
    print("\nBest solution found:")
    print(["%.6f" % best_position[k] for k in range(dim)])
    err = fitness(best_position)
    print("fitness of best solution = %.6f" % err)
    print("\nEnd GWO for rastrigin\n")

    # example: expected yaw angle of -50 degrees, measured error of -45
    d, right_motor, left_motor = pwm_optimize(-50, -45, -50)
    print(f"\nPWM optimize example -> d={d}, right_motor={right_motor}V, left_motor={left_motor}V")
