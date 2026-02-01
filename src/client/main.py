"""
Main entry point for Z Rush game client.

This module initializes pygame, creates the game window,
and runs the main game loop.
"""

import sys
import pygame

# Add parent directory to path for imports
sys.path.insert(0, '..')

from common.constants import (
    WINDOW_WIDTH,
    WINDOW_HEIGHT,
    WINDOW_TITLE,
    FPS
)
from client.renderer import Renderer
from client.input_handler import InputHandler
from common.player import Player


class GameWindow:
    """
    Main game window class.
    
    Manages the pygame initialization, main loop, and cleanup.
    
    Attributes:
        screen (pygame.Surface): The main display surface.
        clock (pygame.Clock): Clock for controlling frame rate.
        renderer (Renderer): The rendering handler.
        running (bool): Flag indicating if the game is running.
    """

    def __init__(self):
        """Initialize the game window and all subsystems."""
        self._init_pygame()
        self.screen = self._create_window()
        self.clock = pygame.time.Clock()
        self.renderer = Renderer(self.screen)
        self.input_handler = InputHandler()
        
        # Create player at center of screen
        self.player = Player(
            player_id="player1",
            x=WINDOW_WIDTH // 2,
            y=WINDOW_HEIGHT // 2
        )
        
        self.running = True

    def _init_pygame(self) -> None:
        """Initialize pygame and its subsystems."""
        pygame.init()
        pygame.mixer.init()

    def _create_window(self) -> pygame.Surface:
        """
        Create and configure the game window.

        Returns:
            The created pygame display surface.
        """
        screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
        pygame.display.set_caption(WINDOW_TITLE)
        return screen

    def _handle_events(self) -> None:
        """Process all pending pygame events."""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
            elif event.type == pygame.KEYDOWN:
                self._handle_keydown(event.key)

    def _handle_keydown(self, key: int) -> None:
        """
        Handle keyboard key press events.

        Args:
            key: The pygame key code of the pressed key.
        """
        if key == pygame.K_ESCAPE:
            self.running = False

    def _update(self) -> None:
        """Update game state. Called once per frame."""
        # Get delta time in seconds
        delta_time = self.clock.get_time() / 1000.0
        
        # Get input direction and update player
        dx, dy = self.input_handler.get_direction()
        self.player.set_direction(dx, dy)
        self.player.update(delta_time)

    def _render(self) -> None:
        """Render the current frame."""
        self.renderer.clear_screen()
        # Render map centered on player, get camera offset
        camera_offset = self.renderer.render_map_with_camera(self.player.get_position())
        # Render player adjusted for camera
        self.renderer.render_player_with_camera(self.player, camera_offset)
        self.renderer.update_display()

    def run(self) -> None:
        """
        Run the main game loop.
        
        This method blocks until the game is closed.
        """
        while self.running:
            self._handle_events()
            self._update()
            self._render()
            self.clock.tick(FPS)

        self._cleanup()

    def _cleanup(self) -> None:
        """Clean up resources and quit pygame."""
        pygame.quit()
        sys.exit()


def main():
    """Entry point function."""
    game = GameWindow()
    game.run()


if __name__ == "__main__":
    main()