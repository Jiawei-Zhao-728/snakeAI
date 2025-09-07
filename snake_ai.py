# Main file - Snake AI game
import sys
import random
import pygame
import snake
from collections import deque
import food
from ai import SnakeAI

# Config
CELL_SIZE = 24
GRID_COLS = 28
GRID_ROWS = 20
WINDOW_WIDTH = GRID_COLS * CELL_SIZE
WINDOW_HEIGHT = GRID_ROWS * CELL_SIZE
FPS = 10

# COLORS
BG_COLOR = (18, 18, 18)
SNAKE_COLOR = (28, 28, 28)
HEAD_COLOR = (0, 240, 160)
FOOD_COLOR = (240, 70, 70)
TEXT_COLOR = (240, 240, 240)
GAME_OVER_COLOR = (255, 0, 0)

# Directions
UP = (0, -1)
DOWN = (0, 1)
LEFT = (-1, 0)
RIGHT = (1, 0)

# Key mappings
KEY_TO_DIR = {
    pygame.K_UP: UP,
    pygame.K_DOWN: DOWN,
    pygame.K_LEFT: LEFT,
    pygame.K_RIGHT: RIGHT,
    pygame.K_w: UP,
    pygame.K_s: DOWN,
    pygame.K_a: LEFT,
    pygame.K_d: RIGHT,
}

class snake_ai:
    def __init__(self):
        pygame.init()

        self.window = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT), pygame.DOUBLEBUF)
        pygame.display.set_caption("Snake AI")

        self.snake = snake.snake()
        self.food = food.food()

        # AI
        self.ai = SnakeAI(GRID_COLS, GRID_ROWS)

        # game state: 
        self.running = True
        self.game_over = False
        self.score = 0 
        self.ai_enabled = True  # 默认启用 AI

        # time:
        self.clock = pygame.time.Clock()
        self.move_timer = 0
        self.move_delay = 1000 // FPS  # milliseconds between moves

        # font:
        self.font = pygame.font.Font(None, 36)
        self.small_font = pygame.font.Font(None, 24)

    def run(self):
        # main game loop
        while self.running:
            self.handle_events()
            self.update()
            self.draw()
            self.clock.tick(60)  # Higher refresh rate for smoother animation

    def handle_events(self):
        # handle inputs and events:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    self.running = False
                elif event.key == pygame.K_SPACE:
                    self.ai_enabled = not self.ai_enabled
                elif event.key == pygame.K_r and self.game_over:
                    self.restart_game()
                
                # manuel control:
                elif event.key in KEY_TO_DIR and not self.game_over:
                    self.snake.set_direction(KEY_TO_DIR[event.key])
    
    def update(self):
        # update game state:
        if not self.game_over:
            # AI control
            if self.ai_enabled:
                try:
                    next_direction = self.ai.get_next_direction(
                        self.snake.get_head(),
                        list(self.snake.get_body()),
                        self.food.get_position()
                    )
                    print(f"AI direction: {next_direction}")
                    self.snake.set_direction(next_direction)
                except Exception as e:
                    print(f"AI error: {e}")
                    # 如果 AI 出错，禁用 AI
                    self.ai_enabled = False
            
            # Smooth movement timing
            self.move_timer += self.clock.get_time()
            if self.move_timer >= self.move_delay:
                self.snake.move()
                self.move_timer = 0

                # check food collision:
                if self.food.check_food_collision(self.snake.get_head()):
                    self.snake.grow()
                    self.food.respawn(self.snake)
                    self.score += 10

                # check game over:
                if self.check_game_over():
                    self.game_over = True
    
    def draw(self):
        # draw game state:
        self.window.fill(BG_COLOR)

        # 对象：
        self.snake.draw(self.window)
        self.food.draw(self.window)
        
        # Add subtle grid lines for better visual reference
        self.draw_grid()

        # UI:
        score_text = self.font.render(f"Score: {self.score}", True, TEXT_COLOR)
        self.window.blit(score_text, (10, 10))
        
        # 游戏结束界面
        if self.game_over:
            self.draw_game_over()

        # update:
        pygame.display.flip()
    
    def draw_game_over(self):
        """绘制游戏结束界面"""
        # 半透明覆盖层
        overlay = pygame.Surface((WINDOW_WIDTH, WINDOW_HEIGHT))
        overlay.set_alpha(128)
        overlay.fill((0, 0, 0))
        self.window.blit(overlay, (0, 0))
        
        # 游戏结束文字
        game_over_text = self.font.render("GAME OVER", True, GAME_OVER_COLOR)
        text_rect = game_over_text.get_rect(center=(WINDOW_WIDTH//2, WINDOW_HEIGHT//2 - 50))
        self.window.blit(game_over_text, text_rect)
        
        # 最终分数
        final_score_text = self.font.render(f"Final Score: {self.score}", True, TEXT_COLOR)
        score_rect = final_score_text.get_rect(center=(WINDOW_WIDTH//2, WINDOW_HEIGHT//2))
        self.window.blit(final_score_text, score_rect)
        
        # 重启提示
        restart_text = self.small_font.render("Press R to restart or ESC to quit", True, TEXT_COLOR)
        restart_rect = restart_text.get_rect(center=(WINDOW_WIDTH//2, WINDOW_HEIGHT//2 + 50))
        self.window.blit(restart_text, restart_rect)
    
    def draw_grid(self):
        """Draw subtle grid lines for better visual reference"""
        grid_color = (30, 30, 30)  # Very dark gray
        
        # Vertical lines
        for x in range(0, WINDOW_WIDTH, CELL_SIZE):
            pygame.draw.line(self.window, grid_color, (x, 0), (x, WINDOW_HEIGHT))
        
        # Horizontal lines
        for y in range(0, WINDOW_HEIGHT, CELL_SIZE):
            pygame.draw.line(self.window, grid_color, (0, y), (WINDOW_WIDTH, y))


    def check_game_over(self):
        # check if game is over:
        return self.snake.check_collision()
    
    def restart_game(self):
        """重启游戏"""
        self.snake = snake.snake()
        self.food = food.food()
        self.game_over = False
        self.score = 0
        self.move_timer = 0  # 重置移动计时器

def main():
    """Main function to run the game"""
    game = snake_ai()
    game.run()
    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    main()