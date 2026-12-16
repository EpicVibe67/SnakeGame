import random
import pygame
import sys
from config import *
from massages import *
from snake import Snake

class GuessNumberGame:
    def __init__(self):
        pygame.init()  
        self.secret_number = 0
        self.attempts = 0
        
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption("Snake Game")
        self.snake = Snake()
        self.score = 0
        self.font = pygame.font.SysFont("Arial", 24)
        
        self.clock = pygame.time.Clock()
        self.running = False
        
        self.food_pos = self.generate_random_food_position()
        print(f"Координаты заспавненной еды: {self.food_pos}")

    def generate_number(self):
        self.secret_number = random.randint(MIN_NUMBER, MAX_NUMBER)

    def check_guess(self, guess):
        self.attempts += 1
        if guess < self.secret_number:
            return TOO_LOW
        elif guess > self.secret_number:
            return TOO_HIGH
        else:
            return WIN

    def start(self):
        self.generate_number()
        print(WELCOME)
        
        while self.attempts < MAX_ATTEMPTS:
            try:
                user_input = int(input(INPUT_PROMPT))
            except ValueError:
                print(INVALID_INPUT)
                continue
            
            result = self.check_guess(user_input)
            print(result)
            
            if result == WIN:
                return

    def generate_random_food_position(self):
        max_cols = (SCREEN_WIDTH - CELL_SIZE) // CELL_SIZE
        max_rows = (SCREEN_HEIGHT - CELL_SIZE) // CELL_SIZE
        
        food_x = random.randint(0, max_cols) * CELL_SIZE
        food_y = random.randint(0, max_rows) * CELL_SIZE
        return (food_x, food_y)

    def run_pygame_loop(self):
        self.running = True
        
        while self.running:
            # 1. Обработка событий (нажатий клавиш)
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.running = False
                elif event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_SPACE:
                        self.food_pos = self.generate_random_food_position()
                    elif event.key in [pygame.K_UP, pygame.K_w]:
                        self.snake.change_direction([0, -CELL_SIZE])
                    elif event.key in [pygame.K_DOWN, pygame.K_s]:
                        self.snake.change_direction([0, CELL_SIZE])
                    elif event.key in [pygame.K_LEFT, pygame.K_a]:
                        self.snake.change_direction([-CELL_SIZE, 0])
                    elif event.key in [pygame.K_RIGHT, pygame.K_d]:
                        self.snake.change_direction([CELL_SIZE, 0])

            # 2. Логика движения и поедания еды
            next_head_x = self.snake.body[0][0] + self.snake.direction[0]
            next_head_y = self.snake.body[0][1] + self.snake.direction[1]
            
            grow_snake = False
            if [next_head_x, next_head_y] == list(self.food_pos):
                grow_snake = True
                self.score += 1
                self.food_pos = self.generate_random_food_position()
                # Проверка, чтобы еда не заспавнилась внутри тела змейки
                while list(self.food_pos) in self.snake.body:
                    self.food_pos = self.generate_random_food_position()
                    
            self.snake.move(grow=grow_snake)

            # 3. Проверка условий проигрыша (коллизии)
            if self.snake.check_collision(SCREEN_WIDTH, SCREEN_HEIGHT):
                print(f"Игра окончена! Вы набрали {self.score} очков.")
                self.running = False

            # 4. Отрисовка графических элементов
            self.screen.fill((0, 0, 0))  # Черный фон

            # Отрисовка еды (Красный квадрат)
            pygame.draw.rect(
                self.screen, 
                (255, 0, 0), 
                pygame.Rect(self.food_pos[0], self.food_pos[1], CELL_SIZE, CELL_SIZE)
            )

            # Отрисовка змейки
            self.snake.draw(self.screen)

            # Отрисовка счета очков
            score_surface = self.font.render(f"Очки: {self.score}", True, (255, 255, 255))
            self.screen.blit(score_surface, (10, 10))
            
            pygame.display.flip()
            self.clock.tick(SNAKE_SPEED)

        pygame.quit()
        sys.exit()