import pygame
from src.Misc.Cursor import Cursor
from src.Misc.Camera import Camera
from src.Entities.Player import Player
from src.Misc.Tiled import Tiled_Map
from src.Globals import Containers, Settings, Enums, Cache
from src.Core.Farm import Farm


class Level:
	def __init__(self):
		self.tiled_manager = Tiled_Map("Tiled_Files/Maps/test.tmx")
		self.camera_render = pygame.Surface(Settings.DEFAULT_SCREEN_SIZE)

		self.player = Player(self.tiled_manager.player_spawn_pos)
		self.camera = Camera()
		self.cursor = Cursor(self.player)

		self.player_is_close_to_a_farm = False
		self.closest_farm: Farm | None = None
		self.unlocked_farms = 1

		self.unlock_farms()

	def draw_map(self, camera_region: Containers.CameraRect):
		self.camera_render = pygame.Surface(Settings.DEFAULT_SCREEN_SIZE)

		tile_width, tile_height = self.tiled_manager.tile_width, self.tiled_manager.tile_height
		map_cols, map_rows = self.tiled_manager.tile_map_cols, self.tiled_manager.tile_map_rows

		# only loop through the tiles inside the camera region
		top = max(0, camera_region.top - 1)
		bottom = min(map_rows, camera_region.bottom + 2)
		left = max(0, camera_region.left - 1)
		right = min(map_cols, camera_region.right + 2)


		map_dict = self.tiled_manager.map_dict
		for layer in Enums.MAP_LAYERS:
			layer_map = map_dict[layer]

			for map_y in range(top, bottom):
				for map_x in range(left, right):
					tile = layer_map[map_y][map_x]

					if tile:
						world_x = map_x * tile_width
						world_y = map_y * tile_height
						self.camera_render.blit(tile, (world_x, world_y))

	def unlock_farms(self):
		for i, farm in enumerate(self.tiled_manager.farms):
			if i >= self.unlocked_farms:
				break
			farm.locked = False


	def draw(self, surface: pygame.Surface):
		camera_rect = self.camera.get_map_rect()

		self.draw_map(camera_rect)
		for farm in self.tiled_manager.farms:
			farm.draw(self.camera_render)

		if self.player_is_close_to_a_farm:
			self.cursor.draw(self.camera_render)

		self.camera_render.blit(self.player.get_sprite(), self.player.rect)

		self.draw_level(surface, camera_rect)

	def update(self, dt: float):
		self.camera.target = self.player.world_pos
		self.player.update(dt, self.tiled_manager.map_dict[Enums.MAP_LAYERS.WALLS])
		self.camera.update(dt)
		self.update_farm_closeness_state()

	def update_farm_closeness_state(self):
		player_look_direction_rect = self.cursor.get_selected_tile_rect()
		player_close = False
		self.closest_farm = None

		for i, farm in enumerate(self.tiled_manager.farms):
			if i >= self.unlocked_farms:
				break
			fx, fy = farm.world_top_left
			farm_rect = pygame.Rect(fx, fy, Settings.TILE_WIDTH * farm.width, Settings.TILE_WIDTH * farm.height)

			farm.player_close = farm_rect.colliderect(player_look_direction_rect)
			if not player_close and farm.player_close:
				player_close = farm.player_close
				self.closest_farm = farm

		self.player_is_close_to_a_farm = player_close

	def draw_level(self, surface: pygame.Surface, camera_rect: Containers.CameraRect):
		# scale buffer
		transformed_surface = pygame.transform.scale_by(self.camera_render, Settings.ZOOM)

		# calculate world size
		map_world_size = pygame.math.Vector2(
	    	Settings.TILE_WIDTH * Settings.TILE_MAP_COLS,
	    	Settings.TILE_HEIGHT * Settings.TILE_MAP_ROWS
		) * Settings.ZOOM

		render_position = -camera_rect.world_top_left * Settings.ZOOM

		# clamp so we don’t go past edges
		max_x, max_y = 0, 0
		min_x = -(map_world_size.x - Settings.SCREEN_SIZE[0])
		min_y = -(map_world_size.y - Settings.SCREEN_SIZE[1])

		render_position.x = max(min_x, min(max_x, render_position.x))
		render_position.y = max(min_y, min(max_y, render_position.y))

		surface.blit(transformed_surface, render_position)

	def process_input(self, event: pygame.Event):
		if event.type == pygame.KEYDOWN and event.key == Settings.Controls.INTERACT:
			if self.closest_farm:
				self.closest_farm.plant_on_patch(Enums.CROPS.CORN, self.cursor.get_selected_tile_rect())