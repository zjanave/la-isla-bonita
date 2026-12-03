import pygame
from tiles import TileType
from objects import ObjectType, Object
from animal import Animal
from textures import TextureManager
from player import Player


class World:
    def __init__(self, tile_size):        
        self.tile_size = tile_size
        # the numbers correspond to TileType values
        self.tile_map = [
            [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
            [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
            [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
            [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
            [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 3, 1, 1, 1, 5, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
            [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 3, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 5, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
            [0, 0, 0, 0, 0, 3, 1, 1, 1, 1, 1, 1, 1, 1, 6, 6, 6, 1, 1, 1, 1, 1, 1, 1, 1, 1, 5, 0, 0, 0, 0, 0],
            [0, 0, 0, 3, 1, 1, 1, 1, 1, 1, 6, 6, 6, 6, 6, 6, 6, 6, 6, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 5, 0, 0],
            [0, 0, 0, 1, 1, 1, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 1, 1, 1, 1, 1, 0, 0],
            [0, 0, 0, 1, 1, 1, 1, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 1, 1, 1, 1, 1, 1, 1, 0, 0],
            [0, 0, 0, 1, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 1, 1, 1, 1, 1, 1, 1, 4, 0, 0],
            [0, 0, 3, 1, 1, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 1, 1, 1, 1, 4, 0, 0, 0, 0],
            [0, 0, 1, 1, 1, 1, 1, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 1, 1, 1, 4, 0, 0, 0, 0, 0, 0],
            [0, 0, 1, 1, 1, 1, 1, 1, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 1, 1, 1, 1, 0, 0, 0, 0, 0, 0, 0],
            [0, 0, 1, 1, 1, 1, 1, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 1, 1, 1, 0, 0, 0, 0, 0, 0, 0],
            [0, 0, 2, 1, 1, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 1, 1, 1, 1, 1, 5, 0, 0, 0, 0, 0, 0],
            [0, 0, 0, 1, 1, 1, 1, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 1, 1, 1, 1, 1, 1, 1, 0, 0, 0, 0, 0, 0],
            [0, 0, 3, 1, 1, 1, 1, 1, 1, 6, 6, 6, 6, 6, 6, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 4, 0, 0, 0, 0, 0, 0],
            [0, 0, 1, 1, 1, 1, 1, 1, 1, 1, 6, 6, 6, 6, 1, 1, 1, 1, 1, 1, 1, 1, 4, 0, 0, 0, 0, 0, 0, 0, 0, 0],
            [0, 0, 2, 1, 1, 1, 1, 1, 1, 1, 1, 6, 6, 1, 1, 1, 4, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
            [0, 0, 0, 0, 0, 0, 2, 1, 1, 1, 1, 1, 1, 1, 4, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
            [0, 0, 0, 0, 0, 0, 0, 0, 2, 1, 1, 1, 4, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
            [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
            [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
]
        #极
        self.objects = [
            Object(ObjectType.STONE_0, 270, 270),
            Object(ObjectType.TREE_0, 250, 350),
            Object(ObjectType.TREE_0, 290, 240),
            Object(ObjectType.STONE_0, 310, 290),
            Object(ObjectType.TREE_0, 320, 255),
            Object(ObjectType.TREE_0, 390, 235),
            Object(ObjectType.TREE_0, 580, 365),
            Object(ObjectType.TREE_0, 600, 425),
            Object(ObjectType.TREE_0, 565, 400),
            #Object(ObjectType.CARTOON_BERG, 310, 207),
            #Object(ObjectType.CARTOON_BERG, 200, 207),
        ]
        
        self.texture_manager = TextureManager(self.tile_size)
        
        self.player = Player(250, 300, 100, 100, self.tile_map, self.tile_size)

        self.animals = [
            Animal(64, 64, 0.8, self.tile_map, self.tile_size),
            Animal(64, 64, 0.8, self.tile_map, self.tile_size),
            Animal(64, 64, 1, self.tile_map, self.tile_size),
            Animal(64, 64, 1, self.tile_map, self.tile_size),
            Animal(64, 64, 1.2, self.tile_map, self.tile_size),
            Animal(64, 64, 1.2, self.tile_map, self.tile_size),
        ]
        
    def update(self, dt, player_going_up, player_going_down, player_going_right, player_going_left):
        self.player.update(dt, player_going_up, player_going_down, player_going_right, player_going_left)
        for animal in self.animals:
            animal.update(dt, self.tile_map, self.tile_size)
    
    def draw(self, screen):
        row_cnt = len(self.tile_map)
        col_cnt = len(self.tile_map[0])
        for row_idx in range(row_cnt):
            for col_idx in range(col_cnt):
                tile_x = col_idx * self.tile_size
                tile_y = row_idx * self.tile_size
                tile_type = self.tile_map[row_idx][col_idx]
                tile_texture = self.texture_manager.get_tile_texture(tile_type)
                screen.blit(tile_texture, (tile_x, tile_y))
                
        for obj in self.objects:
            texture = self.texture_manager.get_object_texture(obj.obj_type)
            screen.blit(texture, (obj.x, obj.y))
            
        player_texture = self.texture_manager.player_texture
        #pygame.draw.rect(screen, (0, 0, 0), (self.player.x, self.player.y, self.player.width, self.player.height))
        screen.blit(player_texture, (self.player.x, self.player.y))
        
        for animal in self.animals:
            texture = self.texture_manager.animal_texture
            animal_x, animal_y = animal.location
            screen.blit(texture, (animal_x, animal_y))                         

                         