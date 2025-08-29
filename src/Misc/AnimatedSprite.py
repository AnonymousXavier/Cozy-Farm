
from src.Misc import Misc
import pygame

class AnimatedSprite:
	def __init__(self, sprite_frames: list[pygame.Surface], fps: int):
		self.sprite_frames = sprite_frames
		self.fps = fps
		self.frame = 0

	def update(self, dt):
		inc = dt * self.fps

		self.frame += inc
		self.frame = Misc.clip(self.frame, 0, len(self.sprite_frames))

	def get_image(self):
		try:
			return self.sprite_frames[int(self.frame)]
		except IndexError:
			self.frame = 0

		return self.sprite_frames[int(self.frame)]