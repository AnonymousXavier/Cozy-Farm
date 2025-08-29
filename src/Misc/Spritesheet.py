import pygame


class SpriteSheet:
    def __init__(self, image: pygame.Surface, dimension: tuple[int, int]):
        self.image = image
        self.cols, self.rows = dimension

    def get_frames(self):
        frames = []

        w = self.image.get_width() / self.cols
        h = self.image.get_height() / self.rows

        for i in range(self.rows):
            row = []
            for j in range(self.cols):
                x = w * j
                y = h * i

                frame = pygame.Rect(x, y, w, h)
                row.append(frame)
            frames.append(row)
        
        return frames



    def get_sprites(self, flipped=False):
        sprites = []

        w = self.image.get_width() / self.cols
        h = self.image.get_height() / self.rows

        for i in range(self.rows):
            row = []
            for j in range(self.cols):
                x = w * j
                y = h * i

                sprite = pygame.Surface((w, h), pygame.SRCALPHA)
                frame = pygame.Rect(x, y, w, h)
                sprite.blit(self.image, (0,0), frame)
                if flipped:
                    row.append(pygame.transform.flip(sprite, True, False))
                else:
                    row.append(sprite)
            sprites.append(row)
        
        return sprites
    
    