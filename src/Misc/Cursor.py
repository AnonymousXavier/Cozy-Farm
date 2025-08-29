import pygame
from src.Entities.Player import Player
from src.Globals import Cache, Enums


class Cursor:
	def __init__(self, player: Player) -> None:
		self.player = player
		self.image = Cache.Sprites.TILE_CURSOR
		self.rect = self.image.get_rect()

	def draw(self, surface: pygame.Surface):
		surface.blit(self.image, self.get_selected_tile_rect())

	def get_selected_tile_rect(self):
		match self.player.equipment:
			case Enums.PLAYER_EQUIPMENTS.NONE:
				return self.player.get_general_look_direction_rect()
			case Enums.PLAYER_EQUIPMENTS.DIGGER:
				return self.player.get_dig_look_direction_rect()
		return self.player.get_general_look_direction_rect()