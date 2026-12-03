import pygame
import random
from enum import Enum
from tiles import TileType


class Direction(Enum):
    LEFT = 0
    RIGHT = 1

class Animal:
    def __init__(self, width, height, speed, tile_map, tile_size):
        self.target = None
        self.direction = Direction.LEFT
        self.width = width
        self.height = height
        self.speed = speed
        self.location = self.generate_random_location(tile_map, tile_size)
        
    def update(self, delta_time, tile_map, tile_size):
        if self.target is None:
            self.target = self.generate_random_location(tile_map, tile_size)
        self.move_to_target()
        if self.location == self.target:
            self.target = None
            
    def generate_random_location(self, tile_map, tile_size):
        rand_x = random.randrange(len(tile_map[0]) * tile_size)
        rand_y = random.randrange(len(tile_map) * tile_size)
        while not self.is_target_allowed(rand_x, rand_y, tile_map, tile_size):
            rand_x = random.randrange(len(tile_map[0]) * tile_size)
            rand_y = random.randrange(len(tile_map) * tile_size)
        return rand_x, rand_y
        
    def move_to_target(self):
        vecLocation = pygame.Vector2(self.location)
        vecLocation = vecLocation.move_towards(self.target, self.speed)
        self.location = tuple(vecLocation)
        
    def is_target_allowed(self, x, y, tile_map, tile_size):
        x_min, x_max = x, x + self.width
        y_min, y_max = y, y + self.height   
        points = [(x_min, y_min), (x_min, y_max), (x_max, y_min), (x_max, y_max)]
        for point in points:
            point_x, point_y = point
            if not self.is_point_in_good_tile(point_x, point_y, tile_map, tile_size):
                return False
        return True

    def is_point_in_good_tile(self, x, y, tile_map, tile_size):
        row_idx = int(y // tile_size)
        col_idx = int(x // tile_size)
        tile = tile_map[row_idx][col_idx]
        return tile == TileType.SAND or tile == TileType.GRASS
        

