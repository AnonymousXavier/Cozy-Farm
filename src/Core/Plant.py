import pygame
from src.Misc import Misc
from src.Globals import Cache, Settings, Enums


class Plant:
	def __init__(self, id: Enums.CROPS):
		self.frames = Cache.Sprites.CROPS.GROWTH_STAGES[id]
		self.growth_stage = 0.0
		self.growth_speed = 0.01
		self.rect = pygame.Rect(0,0,1,1)

	def get_sprite(self):
		surface = pygame.Surface((Settings.TILE_WIDTH, Settings.TILE_HEIGHT), pygame.SRCALPHA)
		surface.blit(self.frames[int(self.growth_stage)])
		return surface

	def grow(self):
		self.growth_stage += self.growth_speed
		self.growth_stage = Misc.clip(self.growth_stage, 0, len(self.frames))
