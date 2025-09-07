# Food placement
import random
import pygame
import snake_ai

class food: 
    def __init__(self):
        # original food position
        self.position = self.generate_position()

    def get_position(self):
        return self.position

    def generate_position(self):
        x = random.randint(0, snake_ai.GRID_COLS - 1)
        y = random.randint(0, snake_ai.GRID_ROWS - 1)
        return x, y

    def respawn(self, snake):
        # avoid spawning on snake body
        while True: 
            new_pos = self.generate_position()
            if not snake.occupied(new_pos):
                self.position = new_pos
                break

    def check_food_collision(self, snake_head):
        return self.position == snake_head
    
    def draw(self, surface):
        pygame.draw.rect(surface, snake_ai.FOOD_COLOR, (self.position[0] * snake_ai.CELL_SIZE, self.position[1] * snake_ai.CELL_SIZE, snake_ai.CELL_SIZE, snake_ai.CELL_SIZE))