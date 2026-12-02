import random
import pygame
from config import MIN_NUMBER, MAX_NUMBER, MAX_ATTEMPTS, SCREEN_WIDTH, SCREEN_HEIGHT, CELL_SIZE, SNAKE_SPEED, BLACK
from massages import *

class GuessNumberGame:
    def __init__(self):
        self.secret_number = 0
        self.attempts = 0
        
                # Создание окна фиксированного размера
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption("Snake Game")
        
                # Таймер для ограничения частоты кадров
        self.clock = pygame.time.Clock()
        
                # Флаг работы игрового цикла
        self.running = False
    
    def generate_number(self):
#        "Генерация случайного числа"
        self.secret_number = random.randint(MIN_NUMBER, MAX_NUMBER)
    
    def check_guess(self, guess):
#        "Проверка числа пользователя"
        self.attempts += 1
        if guess < self.secret_number:
            return TOO_LOW
        elif guess > self.secret_number:
            return TOO_HIGH
        else:
            return WIN
    
    def start(self):
#        "Основной игровой цикл"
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
        self.running = True
        
        while self.running:
                    # Обработка событий очереди Pygame
            for event in pygame.event.get():
                        # Закрытие окна по кнопке "X"
             if event.type == pygame.QUIT:
                self.running = False
        
                    # Очистка экрана чёрным цветом
                self.screen.fill(BLACK)
        
                    # Обновление экрана
                pygame.display.flip()
        
                    # Задержка до следующего кадра
                self.clock.tick(SNAKE_SPEED)
        
                # Завершение работы Pygame
            
        pygame.init()
        clock = pygame.time.Clock()
        screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption('Snake Game')
 # Вычисляем максимальное количество ячеек по горизонтали и вертикали
        max_cols = (SCREEN_WIDTH - CELL_SIZE) // CELL_SIZE
        max_rows = (SCREEN_HEIGHT - CELL_SIZE) // CELL_SIZE
 # Генерируем случайный индекс ячейки и переводим в пиксели
        food_x = random.randint(0, max_cols) * CELL_SIZE
        food_y = random.randint(0, max_rows) * CELL_SIZE
        food_x.draw(screen)
        food_y.draw(screen)
        return (food_x, food_y)
    pygame.quit()
