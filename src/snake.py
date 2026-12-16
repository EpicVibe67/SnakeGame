import pygame
from config import CELL_SIZE

class Snake:
    def __init__(self):
        # Начальная позиция змейки из 3-х сегментов (голова в точке 100, 100)
        self.body = [[100 - CELL_SIZE, 100],
            [100 - CELL_SIZE, 100],
            [100 - (2 * CELL_SIZE), 100]
        ]
        # Начальный вектор движения: направо
        self.direction = [CELL_SIZE, 0]

    def change_direction(self, new_dir):
        if new_dir[0] * -1 != self.direction[0] or new_dir[1] * -1 != self.direction[1]:
            self.direction = new_dir

    def move(self, grow=False):
        new_head = [self.body[0][0] + self.direction[0], self.body[0][1] + self.direction[1]]
        self.body.insert(0, new_head)
        if not grow:
            self.body.pop()

    def check_collision(self, width, height):
        head = self.body[0]
        if head[0] < 0 or head[0] >= width or head[1] < 0 or head[1] >= height:
            return True
        if head in self.body[1:]:
            return True
        return False

    def draw(self, screen):
        for segment in self.body:
            pygame.draw.rect(
                screen, 
                (0, 255, 0), 
                pygame.Rect(segment[0], segment[1], CELL_SIZE, CELL_SIZE)
            )