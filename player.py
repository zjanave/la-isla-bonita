import pygame

class Player:
    def __init__(self, x, y, width, height, world_tile_map, world_tile_size):
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.tile_map = world_tile_map
        self.tile_size = world_tile_size
        
    def is_water_at(self, coord_x, coord_y):
        spalte_idx = int(coord_x // self.tile_size)
        zeile_idx = int(coord_y // self.tile_size)
        if self.tile_map[zeile_idx][spalte_idx] == 1 or self.tile_map[zeile_idx][spalte_idx] == 6:
            return False
        return True
    
        
    def update(self, dt, going_up, going_down, going_left, going_right):
        if going_up and not self.is_water_at(self.x, self.y - 5):
            self.y -= 5
        if going_down and not self.is_water_at(self.x, self.y + 5):
            self.y += 5
        if going_left and not self.is_water_at(self.x + 5, self.y):
            self.x += 5
        if going_right and not self.is_water_at(self.x - 5, self.y):
            self.x -= 5
        

