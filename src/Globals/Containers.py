import pygame
from src.Globals import Settings


class CameraRect:
	def __init__(self, top: int, left: int, bottom: int, right: int):
		self.top = top
		self.left = left
		self.bottom = bottom
		self.right = right

		self.width = right - left
		self.height = bottom - top

		self.center = (left + right) / 2, (top + bottom) / 2
		self.world_top_left = pygame.math.Vector2(0, 0)