import pygame
pygame.init()

from service.game_manager import GameManager
from service import GameVars
from game_scene import GameScene
from menu_scene import MenuScene
from settings_scene import SettingsScene

GameVars.scenes = [MenuScene, GameScene, SettingsScene]
GameManager.init_game()

while GameManager.running:
    delta_time = GameManager.clock.tick(GameVars.FPS) / 1000

    GameManager.update(delta_time)
    GameManager.render()
    pygame.display.flip()

pygame.quit()
