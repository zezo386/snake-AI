import pygame
import random

window_size = (600,600)
block_size = (50,50)
padding = (50,50)

blocks_x = (window_size[0] - padding[0]) // block_size[0]
blocks_y = (window_size[1] - padding[1]) // block_size[1]

absolute_directions = [(0, -1), (1, 0), (0, 1), (-1, 0)]

class SnakeGame:
    def __init__(self):
        self.screen = None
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
    
    def step(self, action):
        if self.over:
            raise RuntimeError("the game is finished, reset to play again")
        
        self.steps += 1
        reward = -0.01

        if action not in (0,1,2):
            raise ValueError("action is not a valid input")
        turn = action - 1
        self.direction = absolute_directions[(absolute_directions.index(self.direction) + turn) % 4]

        old_head = self.snake[0]
        new_head = (old_head[0] + self.direction[0], old_head[1] + self.direction[1])

        if new_head[0] < 0 or new_head[0] >= blocks_x or new_head[1] < 0 or new_head[1] >= blocks_y:
            self.over = True
            reward = -10
            return self.get_state(), reward, self.over, {"reason": "walls"}

        if new_head in self.snake[:-1]:
            self.over = True
            reward = -10
            return self.get_state(), reward, self.over, {"reason": "self"}

        self.snake.insert(0, new_head)
        if new_head == self.food:
            self.score += 1
            reward = 10
            self.food = self._random_food()
        else:
            self.snake.pop()
        
        return self.get_state(), reward, self.over, {"reason": None}

    def get_state(self):

        snake = self.snake
        head = self.snake[0]
        direction = self.direction
        food = self.food

        def is_danger(pos):
            if pos[0] < 0 or pos[0] >= blocks_x or pos[1] < 0 or pos[1] >= blocks_y or pos in self.snake[:-1]:
                return True
            return False

        danger_relative_forward = is_danger((head[0] + direction[0], head[1] + direction[1]))
        danger_relative_right   = is_danger((head[0] - direction[1], head[1] + direction[0]))
        danger_relative_left    = is_danger((head[0] + direction[1], head[1] - direction[0]))

        dx, dy = food[0] - head[0], food[1] - head[1]
        food_forward = (dx * direction[0] + dy * direction[1]) / blocks_x
        food_right   = (-dx * direction[1] + dy * direction[0]) / blocks_x

        total = blocks_x * blocks_y
        fwd   = (head[0] + direction[0], head[1] + direction[1])
        right = (head[0] - direction[1], head[1] + direction[0])
        left  = (head[0] + direction[1], head[1] - direction[0])
        space_forward = self._free_space(fwd) / total
        space_right   = self._free_space(right) / total
        space_left    = self._free_space(left) / total
        length        = len(snake) / total

        return {
            "danger_relative_forward": danger_relative_forward,
            "danger_relative_right":   danger_relative_right,
            "danger_relative_left":    danger_relative_left,
            "food_forward":            food_forward,
            "food_right":              food_right,
            "space_forward":           space_forward,
            "space_right":             space_right,
            "space_left":              space_left,
            "length":                  length,
        }
    
    def _free_space(self, start):
        body = set(self.snake[:-1])
        if not (0 <= start[0] < blocks_x and 0 <= start[1] < blocks_y) or start in body:
            return 0
        seen, stack = {start}, [start]
        while stack:
            x, y = stack.pop()
            for dx, dy in absolute_directions:
                n = (x + dx, y + dy)
                if 0 <= n[0] < blocks_x and 0 <= n[1] < blocks_y and n not in body and n not in seen:
                    seen.add(n)
                    stack.append(n)
        return len(seen)

    def render(self, fps=0):
        pygame.init()
        pygame.display.set_caption("Snake Game (AI CONTROLLED)")
        self.screen = pygame.display.set_mode(window_size)
        self.font = pygame.font.SysFont("arial", 18)
        self.fps = fps
        self.clock = pygame.time.Clock() if fps > 0 else None
    
    def draw(self):
        if self.screen is None:
            return
        
        pygame.event.pump()
        
        self.screen.fill((255,255,255))

        pygame.draw.rect(self.screen, (255,0,0), (self.food[0] * block_size[0], self.food[1] * block_size[1], block_size[0], block_size[1]))

        for i, (x,y) in enumerate(self.snake):
            pygame.draw.rect(self.screen, (0,0,255) if i == 1 else (0,255,0) ,
                             (x * block_size[0], y * block_size[1], block_size[0], block_size[1]))
            pygame.draw.rect(self.screen, (0, 0, 0),
                             (x * block_size[0], y * block_size[1], block_size[0], block_size[1]), 1)
        
        if self.font:
            surf = self.font.render(f"Score: {self.score}", True, (0,0,0))
            self.screen.blit(surf, (5, 5))

        pygame.display.flip()
        if self.clock is not None:
            self.clock.tick(self.fps)
    

