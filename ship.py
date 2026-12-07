import pygame

class Ship:  # A Class to store all the ship resources
    def __init__(self, ai_game):
        self.screen = ai_game.screen
        self.screen_rect = ai_game.screen.get_rect()
        self.settings = ai_game.settings

        # Load the ship image
        self.image = pygame.image.load('Blue.png')
        self.rect = self.image.get_rect()

        # Start each ship run at the mid-bottom
        self.rect.midbottom = self.screen_rect.midbottom
        self.x = float(self.rect.x) # To correct the speed change to a decimal

        # Movement flags
        self.moving_right = False
        self.moving_left = False
        self.moving_up = False
        self.moving_down = False



    def update(self): # Updates the ship's position based of the movement flag
        if self.moving_right and self.rect.right < self.screen_rect.right:
            self.x += self.settings.ship_speed
        if self.moving_left and self.rect.left > 0:
            self.x -= self.settings.ship_speed



        self.rect.x = self.x




    def blitme(self):
        self.screen.blit(self.image, self.rect) # drawing the ship at rh

    def center_ship(self, self1):
        pass