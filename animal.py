import pygame
import random
from enum import Enum


class Direction(Enum):
    LEFT = 0
    RIGHT = 1

class Animal:
    speed = 40
    size = 20
    
    def __init__(self, x, y):
        self.location = (x, y)
        self.target = None
        self.direction = Direction.LEFT
        
    def move(self):
        vecLocation = pygame.Vector2(self.location)
        vecLocation = vecLocation.move_towards(self.target, self.speed)
        self.location = tuple(vecLocation)
        
    def update(self, delta_time, tile_map, tile_size):
        if self.target is None:
            rand_x = random.randrange(len(tile_map[0]) * tile_size)
            rand_y = random.randrange(len(tile_map) * tile_size)
            self.target = rand_x, rand_y
        self.move()
        if self.location == self.target:
            self.target = None
        
        
        

