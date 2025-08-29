import pygame

from src.Core.Plant import Plant
from src.Core.Patch import Patch
from src.Globals import Settings, Enums, Cache


class Farm:
	def __init__(self, top_left: tuple[int, int], grid_width: int, grid_height: int):
		self.world_top_left = top_left
		self.width = grid_width
		self.height = grid_height
		self.locked = True

		self.grid: list[list[Patch]] = self.create_grid()

		self.surface = pygame.Surface((1, 1))
		
		self.player_close = False

	def plant_on_patch(self, seed_id: Enums.CROPS, player_cursor_pos_rect: pygame.Rect):
		selected_patch = self.get_selected_patch(player_cursor_pos_rect)
		if not self.locked and not selected_patch.plant:
			selected_patch.plant = Plant(seed_id)

	def get_selected_patch(self, player_cursor_pos_rect: pygame.Rect):
		for row in self.grid:
			for patch in row:
				if patch.get_rect().colliderect(player_cursor_pos_rect):
					return patch

	def draw(self, surface: pygame.Surface):
		self.update_surface()
		if self.locked:
			# Make the tileset Darker
			dark_surface = pygame.Surface(self.surface.size, pygame.SRCALPHA)
			dark_surface.fill((200,200,200))
			self.surface.blit(dark_surface, (0,0), special_flags=pygame.BLEND_MULT)

		surface.blit(self.surface, self.world_top_left)

	def create_grid(self):
		grid: list[list[Patch]] = []
		tx, ty = self.world_top_left

		for map_y in range(self.height):
			row = []
			for map_x in range(self.width):

				patch = Patch((map_x, map_y))
				patch.farm_pos = self.world_top_left
				row.append(patch)
			grid.append(row)
		return grid

	def update_surface(self):
		tile_width, tile_height = Settings.TILE_WIDTH, Settings.TILE_HEIGHT
		patch_sheet = Cache.Sprites.DIRT_PATCH
		self.surface = pygame.Surface((tile_width * self.width, tile_height * self.height), pygame.SRCALPHA)
		
		for map_y in range(self.height):
			for map_x in range(self.width):
				sx, sy = self.get_sprite_patch_index((map_x, map_y))
				sprite = patch_sheet[sy][sx]

				x, y = map_x * tile_width, map_y * tile_height

				self.surface.blit(sprite, (x, y))

		self.draw_patches()

	def draw_patches(self):
		for row in self.grid:
			for patch in row:
				patch.update()
				patch.draw(self.surface)

	def get_sprite_patch_index(self, coord: tuple[int, int]):
		px, py = coord
		sx, sy = 0, 0

		if px == 0:
			sx = 0
		elif px < self.width - 1:
			sx = 1
		else:
			sx = 2

		if py == 0:
			sy = 0
		elif py < self.height - 1:
			sy = 1
		else:
			sy = 2

		return sx, sy