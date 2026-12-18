import sys

import pygame

from settings import Settings

from ship import Ship

class AlienInvasion:
    """Overall Class To Manage Game Assets And Behavior"""

    def __init__(self):
        """Initialize The Game, and Create Game Resources"""
        pygame.init()

        """Setting The Frame Rate"""
        self.clock = pygame.time.Clock()
        self.settings = Settings()

        self.screen = pygame.display.set_mode((self.settings.screen_width,self.settings.screen_height))

        
        pygame.display.set_caption("MAVERICK INVASION")

        self.ship = Ship(self)

        # Set The Background Color
        

        

        



    def run_game(self):
        """Start The Main Loop For The Game"""
        while True:
            self._check_events()
            self.ship.update()
            self._update_screen()
            self.clock.tick(60)
            
            # Watch for keyboard and mouse events.
    def _check_events(self):
            """Respond To Key Presses and Mouse events"""
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    sys.exit()
                elif event.type == pygame.KEYDOWN:
                     if event.key == pygame.K_RIGHT:
                          
                          # Move Ship To Right
                          self.ship.moving_right = True
                     elif event.key == pygame.K_LEFT:
                          self.ship.moving_left = True
                elif event.type == pygame.KEYUP:
                     if event.key == pygame.K_RIGHT:
                          self.ship.moving_right = False
                     elif event.key == pygame.K_LEFT:
                          self.ship.moving_left = False
                
    def _update_screen(self):
            """Update Images On The Screen, And Flip To New Screen"""
            #Redraw the screen during each pass through the loop
            self.screen.fill(self.settings.bg_color)
            self.ship.blitme()
            # Make The Most Recently Drawn Screen Visible
            pygame.display.flip()
            

if __name__ == "__main__":
    # Make a game instance and run the game
    ai = AlienInvasion()
    ai.run_game()