from os import stat
from typing import Set
import pygame

from src.Misc import Misc
from src.Globals import Cache, Enums, Settings
from src.Misc.AnimatedSprite import AnimatedSprite

class Player:
	def __init__(self, pos: tuple[float, float]):
		self.world_pos = pos
		self.rect = pygame.Rect(0, 0, Settings.TILE_WIDTH, Settings.TILE_HEIGHT)
		self.sprite = AnimatedSprite(Cache.Sprites.Player.IDLE[Enums.MOVE_DIRECTION.FORWARD], 4)
		self.state = Enums.PLAYER_STATES.IDLE

		self.speed = 64
		self.equipment = Enums.PLAYER_EQUIPMENTS.NONE

		self.look_direction = Enums.MOVE_DIRECTION.BACKWARD
		self.move_direction = (0, 0)

	def get_grid_rect(self):
		px, py = self.rect.topleft
		gx, gy = int(px / Settings.TILE_WIDTH), int(py / Settings.TILE_HEIGHT)

		rect = pygame.Rect(gx * Settings.TILE_WIDTH, gy * Settings.TILE_HEIGHT, Settings.TILE_WIDTH, Settings.TILE_HEIGHT)
		return rect

	def get_sprite(self):
		return self.sprite.get_image()

	def get_general_look_direction_rect(self):
		w, h = Settings.TILE_WIDTH, Settings.TILE_HEIGHT
		wx, wy = self.world_pos
		px, py = Misc.convert_to_map_coords((wx, wy))
		dx, dy = self.look_direction

		return pygame.Rect((px + dx) *  Settings.TILE_WIDTH,(py + dy) *  Settings.TILE_HEIGHT, w, h)

	def get_dig_look_direction_rect(self):
		w, h = Settings.TILE_WIDTH, Settings.TILE_HEIGHT
		wx, wy = self.world_pos
		px, py = Misc.convert_to_map_coords((wx, wy))
		dx, _ = self.look_direction

		return pygame.Rect((px + dx) *  Settings.TILE_WIDTH,(py) *  Settings.TILE_HEIGHT, w, h)

	def update(self, dt: float, walls_map: list[list]):
		self.rect.topleft = self.world_pos

		self.handle_sprite_changes()
		self.sprite.update(dt)
		self.process_input()
		self.handle_states()

		if self.can_move(walls_map):
			self.move(dt)

	def handle_sprite_changes(self):
		if self.state in (Enums.PLAYER_STATES.WALK, Enums.PLAYER_STATES.IDLE):
			self.sprite.sprite_frames = Cache.Sprites.Player.ALL_SPRITE_SHEETS[self.state][self.look_direction]
		elif self.state == Enums.PLAYER_STATES.WORK:
			if self.equipment == Enums.PLAYER_EQUIPMENTS.DIGGER:
				pass

	def process_input(self):
		dx, dy = 0, 0
		keys_pressed = pygame.key.get_pressed()

		forward_pressed = True in [keys_pressed[key] for key in Settings.Controls.UP]
		backward_pressed = True in [keys_pressed[key] for key in Settings.Controls.DOWN]
		right_pressed = True in [keys_pressed[key] for key in Settings.Controls.RIGHT]
		left_pressed = True in [keys_pressed[key] for key in Settings.Controls.LEFT]

		if forward_pressed:
			dy = -1
		elif backward_pressed:
			dy = 1
		elif left_pressed:
			dx = -1
		elif right_pressed:
			dx = 1
		else:
			dx = 0
			dy = 0

		self.move_direction = dx, dy

		if dx != 0 or dy != 0:
			self.look_direction = (dx, dy)
		
	def handle_states(self):
		dx, dy = self.move_direction

		if dx == 0 and dy == 0:
			self.state = Enums.PLAYER_STATES.IDLE
		else:
			self.state = Enums.PLAYER_STATES.WALK

	def get_target_grid_position(self):
		px, py = self.world_pos
		dx, dy = self.move_direction
		gx, gy = round(px / Settings.TILE_WIDTH ), round(py / Settings.TILE_HEIGHT) # Grid Coords
		tx, ty = (gx + dx) , (gy + dy) 

		return tx, ty

	def can_move(self, walls_map: list[list]):
		tx, ty = self.get_target_grid_position()
		return walls_map[ty][tx] is None

	def move(self, dt: float):
		px, py = self.world_pos
		tx, ty = self.get_target_grid_position()

		self.world_pos = Misc.tween_movement((px, py), (tx * Settings.TILE_WIDTH, ty * Settings.TILE_HEIGHT), self.speed, dt, min_distance_mul=0.1, max_distance_mul=1.0)				