from enum import Enum


class MAP_LAYERS(Enum):
	# In Order to be drawn
	GROUND = 0
	DECORATIONS = 1
	WALLS = 2
	TILLED = 3
	FLOOR = 4

class CROPS(Enum):
	CORN = 0
	ONION = 1

class MOVE_DIRECTION:
	FORWARD = (0, -1)
	BACKWARD = (0, 1)
	LEFT = (-1, 0)
	RIGHT = (1, 0)
	ALL = (LEFT, RIGHT, FORWARD, BACKWARD)

class PLAYER_STATES:
	IDLE = 0
	WALK = 1
	WORK = 2

class PLAYER_EQUIPMENTS:
	NONE = 0
	WATER_CAN = 0
	DIGGER = 1