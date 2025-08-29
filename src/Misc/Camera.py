import pygame

from src.Misc import Misc
from src.Globals import Settings, Containers


class Camera:
	def __init__(self):
		self.scroll_speed = 1
		self.target = (0, 0)
		self.pos = Settings.SCREEN_CENTER # Camera Center

	def get_map_rect(self):
		factor_x, factor_y = Settings.TILE_WIDTH, Settings.TILE_HEIGHT
		map_view_width = round(Settings.SCREEN_WIDTH / (factor_x * Settings.ZOOM))
		map_view_height = round(Settings.SCREEN_HEIGHT / (factor_y * Settings.ZOOM))

		half_width, half_height = map_view_width // 2, map_view_height // 2

		px, py = self.pos
		cx, cy = px / factor_x, py / factor_y

		left = max(int(cx - half_width), 0)
		right = min(int(cx + half_width), Settings.TILE_MAP_COLS)
		top = max(int(cy - half_height), 0)
		bottom = min(int(cy + half_height), Settings.TILE_MAP_ROWS)

		# edge clamping
		if left == 0: 
			right = map_view_width
		elif right == Settings.TILE_MAP_COLS:
			left = Settings.TILE_MAP_COLS - map_view_width
		if top == 0: 
			bottom = map_view_height
		elif bottom == Settings.TILE_MAP_ROWS:
			top = Settings.TILE_MAP_ROWS - map_view_height

		rect = Containers.CameraRect(top, left, bottom, right)
		rect.world_top_left = pygame.math.Vector2(
		px - Settings.SCREEN_WIDTH / (Settings.ZOOM * 2),
		py - Settings.SCREEN_HEIGHT / (Settings.ZOOM * 2)
		)

		return rect

	def update(self, dt: float):
		self.move_to_target(dt)

	def move_to_target(self, dt: float):
		px, py = self.pos
		self.pos = Misc.tween_movement((px, py), self.target, self.scroll_speed, dt)


