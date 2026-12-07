import pygame

from ship import Ship


# Separate settings file for all functionality related to settings of a game
class Settings:

    def __init__(self):

        self.bg_color = (230,230,230)
        self.screen_height = 800
        self.screen_width = 1200
        self.ship_speed = 0.5
        self.ship_limit = 3


        # Bullet settings
        self.bullet_speed = 0.5
        self.bullet_width = 3
        self.bullet_height = 15
        self.bullet_color = (255,0,0)
        self.bullets_allowed = 3

        # Alien fleet settings
        self.alien_speed = .25
        self.fleet_drop_speed = 4.0
        self.fleet_direction = 1 # Fleet direction of 1 means they would go right, -1 would be left
