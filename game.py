import pygame
import random

window_size = (600,600)
block_size = (50,50)
padding = (50,50)

blocks_x = (window_size[0] - padding[0]) // block_size[0]
blocks_y = (window_size[1] - padding[1]) // block_size[1]

class SnakeGame:
    def __init__(self):
        self.reset()
    
    def reset(self):
        self.snake = [[(blocks_x//2), (blocks_y//2)]]
        self.direction = (0,1)
        self.food = self._random_food()
        self.score = 0
        self.steps = 0
        self.over = False
    
    def _random_food(self):
        free_blocks = [(x,y) for x in range(blocks_x) for y in range(blocks_y) if not (x,y) in self.snake]
        return random.choice(free_blocks) if free_blocks else (-1,-1)
    
    def get_state(self):
        snake = self.snake
        head = self.snake[0]
        direction = self.direction
        food = self.food
        score = self.score
        steps = self.steps

        def is_danger(pos):
            if pos[0] < 0 or pos[0] > blocks_x or pos[1] < 0 or pos[1] > blocks_y or pos in self.snake[:-1]:
                return True
            return False
        
        danger_up = is_danger((head[0], head[1] - 1))
        danger_down = is_danger((head[0], head[1] + 1))
        danger_right = is_danger((head[0] + 1, head[1]))
        danger_left = is_danger((head[0] - 1, head[1]))

        danger_relative_forward = is_danger((head[0] + direction[0], head[1] + self.direction[1]))
        danger_relative_right = is_danger((head[0] - direction[1], head[1] + direction[0]))
        danger_relative_left = is_danger((head[0] + direction[1], head[1] - direction[0]))

        food_relative_x = (head[0] < food[0]) - (head[0] > food[0])
        food_relative_y = (head[1] < food[1]) - (head[1] > food[1])

        return {
            "snake": list(snake),
            "head": head,
            "food": food,
            "direction": direction,
            "danger_up": danger_up,
            "danger_down": danger_down,
            "danger_right": danger_right,
            "danger_left" : danger_left,
            "danger_relative_forward": danger_relative_forward,
            "danger_relative_right": danger_relative_right,
            "danger_relative_left": danger_relative_left,
            "food_relative_x": food_relative_x,
            "food_relative_y": food_relative_y,
            "score": score,
            "steps": steps
        }
    


if __name__ == "__main__":
    game = SnakeGame()
    print(game.get_state())


