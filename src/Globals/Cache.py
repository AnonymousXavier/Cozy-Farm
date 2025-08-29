import pygame
from src.Globals import Enums
from src.Misc.Spritesheet import SpriteSheet
from src.Globals.Enums import MAP_LAYERS, MOVE_DIRECTION, PLAYER_STATES

Layer_Names = {
	MAP_LAYERS.WALLS: "Wall",
	MAP_LAYERS.GROUND: "Ground",
	MAP_LAYERS.DECORATIONS: "Decoration",
	MAP_LAYERS.FLOOR: "Floor"
}

class Sprites:
	MOUSE_CURSOR = pygame.image.load("assets/Sprites/UI/Mouse Cursor.png")
	TILE_CURSOR = pygame.image.load("assets/Sprites/UI/Tile Cursor.png")

	DIRT_PATCH = SpriteSheet(pygame.image.load("assets/Sprites/Dirt_Patch.png"), (3, 3)).get_sprites()

	class CROPS:
		CROPS_SHEET = SpriteSheet(pygame.image.load("assets/Sprites/Crops.png"), (6, 2)).get_sprites()

		SEEDS = {
			Enums.CROPS.CORN: CROPS_SHEET[0][0],
			Enums.CROPS.ONION: CROPS_SHEET[1][0],
		}

		ICONS = {
			Enums.CROPS.CORN: CROPS_SHEET[0][5],
			Enums.CROPS.ONION: CROPS_SHEET[1][5],
		}

		GROWTH_STAGES = {
			Enums.CROPS.CORN: [sprite for i, sprite in enumerate(CROPS_SHEET[0]) if i != 0 and i != 5],
			Enums.CROPS.ONION: [sprite for i, sprite in enumerate(CROPS_SHEET[1]) if i != 0 and i != 5]
		}

	class Player:
		IDLE_SHEET = pygame.image.load("assets/Sprites/Player/Idle.png")
		WALK_SHEET = pygame.image.load("assets/Sprites/Player/Walk.png")
		DIG_SHEET = pygame.image.load("assets/Sprites/Player/Dig.png")

		IDLE_SPRITE_SHEET = SpriteSheet(IDLE_SHEET, (2, 4)).get_sprites()
		WALK_SPRITE_SHEET = SpriteSheet(WALK_SHEET, (2, 4)).get_sprites()
		DIG_SPRITE_SHEET = SpriteSheet(DIG_SHEET, (2, 1)).get_sprites()
		
		IDLE = {
			MOVE_DIRECTION.BACKWARD: IDLE_SPRITE_SHEET[0],
			MOVE_DIRECTION.FORWARD: IDLE_SPRITE_SHEET[1],
			MOVE_DIRECTION.LEFT: IDLE_SPRITE_SHEET[2],
			MOVE_DIRECTION.RIGHT: IDLE_SPRITE_SHEET[3]
		}

		WALK = {
			MOVE_DIRECTION.BACKWARD: WALK_SPRITE_SHEET[0],
			MOVE_DIRECTION.FORWARD: WALK_SPRITE_SHEET[1],
			MOVE_DIRECTION.LEFT: WALK_SPRITE_SHEET[2],
			MOVE_DIRECTION.RIGHT: WALK_SPRITE_SHEET[3]
		}

		DIG = {
			MOVE_DIRECTION.LEFT: DIG_SPRITE_SHEET[0],
			MOVE_DIRECTION.RIGHT: SpriteSheet(DIG_SHEET, (2, 1)).get_sprites(flipped=True)
		}

		ALL_SPRITE_SHEETS = {
			PLAYER_STATES.IDLE: IDLE,
			PLAYER_STATES.WALK: WALK
		}
