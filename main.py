import pygame
import sys
from src.Globals import Settings, Cache
from src.Core.World import World

pygame.init()

class Main:
	def __init__(self) -> None:
		pygame.mouse.set_visible(False)
		self.window = pygame.display.set_mode(Settings.SCREEN_SIZE, pygame.RESIZABLE)
		self.world = World()
		self.clock = pygame.Clock()
		self.font = pygame.font.SysFont(Settings.FONT.HUD[0], Settings.FONT.HUD[1])

		self.mouse_sprite = Cache.Sprites.MOUSE_CURSOR
		self.mouse_rect = self.mouse_sprite.get_rect()

	def draw_mouse(self):
		self.window.blit(self.mouse_sprite, self.mouse_rect)

	def process_input(self):
		for event in pygame.event.get():
			if event.type == pygame.QUIT:
				sys.exit()

			if event.type == pygame.WINDOWRESIZED:
				self.handle_window_resizing(event)
				level = self.world.level
				self.world = World()
				self.world.level = level

			if event.type == pygame.MOUSEMOTION:
				self.mouse_rect.center = event.pos

			self.world.process_input(event)

	def handle_window_resizing(self, event: pygame.Event):
		Settings.SCREEN_WIDTH = event.x
		Settings.SCREEN_HEIGHT = event.y
		Settings.maintain_aspect_ratio()
		Settings.update_constants()

		self.window = pygame.display.set_mode(Settings.SCREEN_SIZE, pygame.RESIZABLE)

	def draw(self):
		self.world.draw()
		self.draw_mouse()
		self.draw_fps()
		pygame.display.update()

	def update(self):
		self.process_input()
		dt = self.clock.tick(Settings.FPS) / 1000
		self.world.update(dt)

	def draw_fps(self):
		text_surface = self.font.render(str(round(self.clock.get_fps())), True, "black")
		self.window.blit(text_surface, text_surface.get_rect(bottomleft=(0, Settings.SCREEN_HEIGHT)))


	def run(self):
		while True:
			self.update()
			self.draw()

Main().run()