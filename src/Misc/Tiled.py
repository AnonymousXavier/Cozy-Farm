import pygame
import pytmx

from src.Core.Farm import Farm
from src.Misc import Misc
from src.Globals import Cache, Enums, Containers, Settings

class Tiled_Map:
	def __init__(self, path: str) -> None:
		self.tmx_data = self.load(path)
		
		self.tile_width = self.tmx_data.tilewidth
		self.tile_height = self.tmx_data.tileheight
		self.tile_map_rows = self.tmx_data.height
		self.tile_map_cols = self.tmx_data.width

		self.camera_render: pygame.Surface = pygame.Surface((0, 0))

		self.player_draw_pos = (0, 0)
		self.farms = []
		self.map_dict: dict = self.extract_map()

		self.add_patches_layer_to_map()
		self.update_objects()

	def load(self, path: str):
		return pytmx.load_pygame(path)

	def extract_map(self):
		map_dict = {}
		for layer in self.tmx_data.layers:
			if isinstance(layer, pytmx.TiledImageLayer): 
				continue

			elif isinstance(layer, pytmx.TiledObjectGroup): 
				continue

			else:
				layer_names = list(Cache.Layer_Names.keys())
				layer_name_index = list(Cache.Layer_Names.values()).index(layer.name)
				layer_id =  layer_names[layer_name_index]

				layer_map: list = []

				for x, y, grid_id in layer:
					while len(layer_map) <= y:
						layer_map.append([])
					while len(layer_map[y]) <= x:
						layer_map[y].append([])

					tile = self.tmx_data.get_tile_image_by_gid(grid_id)
					layer_map[y][x] = tile

				map_dict[layer_id] = layer_map
		
		return map_dict

	def add_patches_layer_to_map(self):
		patches = []
		for ground_row in self.map_dict[Enums.MAP_LAYERS.GROUND]:
			row = []
			for _ in ground_row:
				row.append(None)
			patches.append(row)

		self.map_dict[Enums.MAP_LAYERS.TILLED] = patches

	def update_objects(self):
		for obj in self.tmx_data.objects:
			if obj.name:
				if obj.name == "Player":
					self.player_spawn_pos = (obj.x, obj.y)
				if "farm" in obj.name.lower():
					for i in range(obj.sections):
						for j in range(obj.sections):
							y = obj.y + i * Settings.TILE_HEIGHT * obj.section_size
							x = obj.x + j * Settings.TILE_WIDTH * obj.section_size

							farm = Farm((x, y), obj.section_size, obj.section_size)
							self.farms.append(farm)
