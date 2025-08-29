import pygame
from src.Core.Level import Level
from src.Globals import Settings

class World:
	def __init__(self):
		self.surface = pygame.display.get_surface()
		self.level = Level()

		self.update_setting_tiled_data()

	def update_setting_tiled_data(self):
		Settings.TILE_MAP_COLS = self.level.tiled_manager.tile_map_cols
		Settings.TILE_MAP_ROWS = self.level.tiled_manager.tile_map_rows

	def draw(self):
		self.surface.fill((100, 0, 0))
		self.level.draw(self.surface)

	def update(self, dt: float):
		self.level.update(dt)

	def process_input(self, event: pygame.Event):
		self.level.process_input(event)