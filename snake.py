# Snake class
import pygame
import math
import sys
import snake_ai
from collections import deque

# deque for snake body
# initialize with 3 segments

class snake:
    def __init__(self):
        # initialize with 3 segments
        # start at center of grid
        start_x = snake_ai.GRID_COLS // 2
        start_y = snake_ai.GRID_ROWS // 2

        self.body = deque([
            (start_x, start_y),
            (start_x - 1, start_y),
            (start_x - 2, start_y),
        ])
        self.direction = snake_ai.RIGHT
        self.grow_pending = 0

    def get_head(self):
        return self.body[0]
    
    def get_body(self):
        return self.body

    def set_direction(self, direction):
        # given the direction, make the change of the head
        if not direction:
            # prevent invalid movement
            return
        dx, dy = direction
        cur_direction_x, cur_direction_y = self.direction
        # 180 degree turn
        if (dx, dy) == (-cur_direction_x, -cur_direction_y):
            return
        
        self.direction = (dx, dy)
        
    
    def move(self):
        # update the head
        head_x, head_y = self.body[0]
        dx, dy = self.direction
        new_head = (head_x + dx, head_y + dy)
        self.body.appendleft(new_head)
        if self.grow_pending > 0:
            self.grow_pending -= 1
        else:
            self.body.pop()

    def grow(self):
        self.grow_pending += 1

    def check_collision(self):
        head_x, head_y = self.body[0]
        if head_x < 0 or head_x >= snake_ai.GRID_COLS or head_y < 0 or head_y >= snake_ai.GRID_ROWS:
            return True
        # Check self collision - head collides with body
        head = self.body[0]
        for i in range(1, len(self.body)):
            if self.body[i] == head:
                return True
        return False
    
    def occupied(self, pos):
        return pos in self.body
    
    def draw(self, surface):
        for i, (x, y) in enumerate(self.body):
            rect = pygame.Rect(x * snake_ai.CELL_SIZE, y * snake_ai.CELL_SIZE, snake_ai.CELL_SIZE, snake_ai.CELL_SIZE)
            if i == 0:
                pygame.draw.rect(surface, snake_ai.HEAD_COLOR, rect)
            else:
                pygame.draw.rect(surface, snake_ai.SNAKE_COLOR, rect)

    
