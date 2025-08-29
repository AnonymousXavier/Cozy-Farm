import pygame

from src.Core.Plant import Plant
from src.Globals import Settings


class Patch:
	def __init__(self, pos: tuple[int, int]):
		self.pos = pos # The position on the farm
		self.plant: Plant | None = None
		self.tilled = False
		self.farm_pos = (0, 0)

		self.surface = pygame.Surface((Settings.TILE_WIDTH, Settings.TILE_HEIGHT), pygame.SRCALPHA)

	def draw(self, surface: pygame.Surface):
		self.surface = pygame.Surface((Settings.TILE_WIDTH, Settings.TILE_HEIGHT), pygame.SRCALPHA)

		x, y = self.pos
		
		if self.plant:
			self.surface.blit(self.plant.get_sprite())
			
		surface.blit(self.surface, (x * Settings.TILE_WIDTH, y * Settings.TILE_HEIGHT))

	def get_rect(self):
		tx, ty = self.farm_pos
		cx, cy = self.pos
		x, y = tx + cx * Settings.TILE_WIDTH, ty + cy * Settings.TILE_HEIGHT

		return pygame.Rect(x, y, Settings.TILE_WIDTH, Settings.TILE_HEIGHT)


	def update(self):
		if self.plant:
				self.plant.grow()
