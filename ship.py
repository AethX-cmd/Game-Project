from pathlib import Path

import pygame

class Ship:
    """A Class To Manage The Ship"""
    def __init__(self,ai_game):
        """Initialize Ship And Set It starting position"""
        self.screen = ai_game.screen
        self.settings = ai_game.settings
        self.screen_rect= ai_game.screen.get_rect()


        # Load The Ship Image And Get It Rect
        image_path = Path(__file__).resolve().parent / "Image1" / "shipy.bmp"
        self.image = pygame.image.load(str(image_path))
        self.rect = self.image.get_rect()

        # Set Each New Ship At The Bottom Center Of The Screen

        self.rect.midbottom = self.screen_rect.midbottom

        # Store A Float for the ship's Exact Horizontal Position
        self.x = float(self.rect.x)

        # Movement Flaf; start with a ship that's not moving
        self.moving_right = False
        self.moving_left = False

    def update(self):
        """Update Ship Position Based On Movement Flag."""
        # Update the ship's X value not the rect
        if self.moving_right and self.rect.right < self.screen_rect.right:
            self.x = min(
                self.x + self.settings.ship_speed,
                self.screen_rect.right - self.rect.width,
            )
        if self.moving_left and self.rect.left > 0:
            self.x = max(self.x - self.settings.ship_speed, 0)
        # Update rect object from self.x
        self.rect.x = self.x

    def blitme(self):
        """Draw The Ship At It's Current Position"""
        self.screen.blit(self.image,self.rect)
