import pygame

from src.Globals import Settings


def get_map_path(map_name: str):
	return "Game/maps/" + map_name

def clip(value: float, minValue: float, maxValue: float):
	if value < minValue:
		return minValue
	if value > maxValue:
		return minValue
	return value

def is_key_pressed(keys: tuple[int, int]):
	for key in keys:
		if key == pygame.key.get_just_pressed():
			return True
	return False

def sign(value: float):
	return -1 if value < 0 else 1

def convert_to_screen_coords(pos: tuple[float, float] , camera_pos: tuple[float, float]):
	px, py = pos
	cx, cy = camera_pos
	ex, ey = Settings.SCREEN_CENTER
	
	return px - cx - ex , py - cy - ey

def convert_to_map_coords(pos: tuple[float, float]):
	px, py = pos
	return int(px / Settings.TILE_WIDTH), int(py / Settings.TILE_HEIGHT)

def tween_movement(pos: tuple[float, float], target: tuple[float, float], speed: float, dt: float, min_distance_mul: float=0.2, max_distance_mul: float = float("inf")):
	px, py = pos
	tx, ty = target

	dx, dy = tx - px, ty - py

	distance_multiplier = min(max(min_distance_mul, pygame.math.Vector2(dx, dy).length()), max_distance_mul)
	increment = dt * speed * distance_multiplier

	px += min(abs(dx), increment) * sign(dx)
	py += min(abs(dy), increment) * sign(dy)

	return px, py