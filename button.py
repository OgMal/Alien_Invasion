import pygame


class Button:
    def __init__(self, ai_game, msg):
        self.screen = ai_game.screen
        self.screen_rect = self.screen.get_rect()

        # Set the dimensions and properties of the play button
        self.width, self.height = 200, 50
        self.button_color = (255, 255, 0)
        self.text_color = (255,255,255)
        self.font = pygame.font.SysFont('Arial', 20)

        # build the buttons rect object and center it
        self.rect = pygame.Rect(0, 0, self.width, self.height)
        self.rect.center = self.screen_rect.center

        # the button message needs to be prepped once
        self._prep_msg(msg)

