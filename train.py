from model import make_random_network
from game import SnakeGame
import random
import multiprocessing

population_size = 100
generations = 50
elite = 0.1
max_steps = 300
mut_rate = 0.05
mut_str = 0.2

game_state_keys = [
    "danger_relative_forward", "danger_relative_right", "danger_relative_left",
    "food_forward", "food_right",
    "space_forward", "space_right", "space_left",
    "length",
]

def state_vector(state):
    return [float(state[k]) for k in game_state_keys]

def eval_network(network, seed=None, render=False):
    saved_state = random.getstate()  
    try:
        if seed is not None:
            random.seed(seed)
        game = SnakeGame()
        if render:
            game.render(10)

        steps = 0
        while not game.over and steps < max_steps:
            game.step(network.predict(state_vector(game.get_state())))
            steps += 1
            if render:
                game.draw()
        
        return 3 + game.score*10 - steps/100
    finally:
        random.setstate(saved_state)

def eval_worker(args):
    index, network, seed = args
    return index, eval_network(network, seed) 

def evolve(population_size = population_size, generations = generations, mut_rate = mut_rate, mut_str = mut_str, elite = elite):

    context = multiprocessing.get_context()
    with context.Pool(processes=multiprocessing.cpu_count()) as pool:

        pop = [make_random_network([9,16,3]) for _ in range(population_size)]

        best_ever_score = -99999.9
        best_ever_net = None

        for gen in range(1, generations + 1):
            seed = random.randint(0,100000000)
            results = pool.map(eval_worker, [(index, network, seed) for index, network in enumerate(pop)])
            results.sort(key=lambda t:t[0])
            scores = [s for _,s in results]

            ranked = sorted(zip(pop, scores), key=lambda n:n[1], reverse=True)

            pop = [p for p,_ in ranked]
            scores = [s for _,s in ranked]

            gen_best = scores[0]
            gen_avg = sum(scores) / len(scores)

            print(f"gen {gen:3d} | best {gen_best:6.2f} | avg {gen_avg:6.2f} "
                    f"| all-time {best_ever_score:6.2f}")

            if gen_best > best_ever_score:
                best_ever_score = gen_best
                best_ever_net = pop[0].deep_copy()

                _save_net(best_ever_net, "best.txt")
            
            next_pop = []

            for i in range(max(1, int(population_size*elite))):
                next_pop.append(pop[i].deep_copy())
            
            top_half = pop[: max(2, population_size // 2)]
            while len(next_pop) < population_size:
                child = random.choice(top_half).deep_copy()
                child.mutate(rate=mut_rate, strength=mut_str)
                next_pop.append(child)

            pop = next_pop
    
    eval_network(best_ever_net, render=True)
    
    return best_ever_net




def _save_net(net, path):
    with open(path, "w") as f:
        for li, layer in enumerate(net.layers):
            f.write(f"# layer {li}\n")
            for ni, neuron in enumerate(layer.neurons):
                w = " ".join(f"{x:.6f}" for x in neuron.weights)
                f.write(f"neuron {ni}: bias={neuron.bias:.6f} "
                        f"act={neuron.activation} weights=[{w}]\n")
            

if __name__ == "__main__":
    while True:
        try:
            p = input("enter the population size (default: 100): ")
            if p:
                p = int(p)
                break
            else:
                p = population_size
                break
        except Exception:
            print("invalid number")

    while True:
        try:
            g = input("enter the number of generations (default: 50): ")
            if g:
                g = int(g)
                break
            else:
                g = generations
                break
        except Exception:
            print("invalid number")

    while True:
        try:
            mr = input(f"enter the mutation rate 0-1 (default: {mut_rate}): ")
            if mr:
                mr = float(mr)
                break
            else:
                mr = mut_rate
                break
        except Exception:
            print("invalid number")

    while True:
        try:
            ms = input(f"enter the mutation strength (default: {mut_str}): ")
            if ms:
                ms = float(ms)
                break
            else:
                ms = mut_str
                break
        except Exception:
            print("invalid number")

    while True:
        try:
            e = input(f"enter the elite fraction 0-1 (default: {elite}): ")
            if e:
                e = float(e)
                break
            else:
                e = elite
                break
        except Exception:
            print("invalid number")

    best = evolve(population_size=p, generations=g, mut_rate=mr, mut_str=ms, elite=e)