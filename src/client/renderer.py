"""
Renderer module for Z Rush game.

This module handles all graphical rendering operations including
map display, overlays, and screen updates.
"""

import os
import pygame

from common.constants import (
    WINDOW_WIDTH,
    WINDOW_HEIGHT,
    ASSETS_DIR,
    MAP_FILE,
    COLOR_BLACK,
    COLOR_NIGHT_OVERLAY,
    COLOR_VILLAGER
)
from common.player import MAP_WIDTH, MAP_HEIGHT


class Renderer:
    """
    Handles all rendering operations for the game client.
    
    Attributes:
        screen (pygame.Surface): The main display surface.
        map_surface (pygame.Surface): The loaded map image.
        night_overlay (pygame.Surface): Semi-transparent overlay for night phase.
    """

    def __init__(self, screen: pygame.Surface):
        """
        Initialize the renderer.

        Args:
            screen: The pygame display surface to render on.
        """
        self.screen = screen
        self.map_surface = None
        self.night_overlay = None
        self.player_sprite = None
        
        self._load_assets()
        self._create_overlays()

    def _load_assets(self) -> None:
        """Load all graphical assets required for rendering."""
        map_path = os.path.join(ASSETS_DIR, MAP_FILE)
        villager_path = os.path.join(ASSETS_DIR, "villager.png")
        
        try:
            self.map_surface = pygame.image.load(map_path).convert()
            self.map_surface = pygame.transform.scale(
                self.map_surface, 
                (MAP_WIDTH, MAP_HEIGHT)
            )
        except pygame.error as e:
            raise FileNotFoundError(
                f"Unable to load map asset: {map_path}"
            ) from e

        # Load player sprite
        try:
            self.player_sprite = pygame.image.load(villager_path).convert_alpha()
            # Scale sprite to player size (144x144 pixels)
            self.player_sprite = pygame.transform.scale(self.player_sprite, (144, 144))
        except pygame.error as e:
            print(f"Warning: Unable to load villager sprite: {villager_path}")
            self.player_sprite = None

    def _create_overlays(self) -> None:
        """Create overlay surfaces for day/night cycle effects."""
        self.night_overlay = pygame.Surface(
            (WINDOW_WIDTH, WINDOW_HEIGHT),
            pygame.SRCALPHA
        )
        self.night_overlay.fill((*COLOR_NIGHT_OVERLAY, 128))

    def render_map(self) -> None:
        """Render the game map to the screen."""
        self.screen.blit(self.map_surface, (0, 0))

    def render_map_with_camera(self, player_pos: tuple) -> tuple:
        """
        Render the map centered on player position.
        
        Args:
            player_pos: Tuple of (x, y) player position on the map.
            
        Returns:
            Tuple of (offset_x, offset_y) camera offset.
        """
        # Calculate camera offset to center player
        offset_x = player_pos[0] - (WINDOW_WIDTH // 2)
        offset_y = player_pos[1] - (WINDOW_HEIGHT // 2)
        
        # Clamp offset to stay within map bounds
        offset_x = max(0, min(offset_x, MAP_WIDTH - WINDOW_WIDTH))
        offset_y = max(0, min(offset_y, MAP_HEIGHT - WINDOW_HEIGHT))
        
        # Draw map with offset
        self.screen.blit(self.map_surface, (-offset_x, -offset_y))
        
        return (offset_x, offset_y)

    def render_night_overlay(self, alpha: int = 128) -> None:
        """
        Render the night overlay with specified transparency.

        Args:
            alpha: Transparency value (0-255). Default is 128.
        """
        self.night_overlay.set_alpha(alpha)
        self.screen.blit(self.night_overlay, (0, 0))

    def clear_screen(self) -> None:
        """Clear the screen with black color."""
        self.screen.fill(COLOR_BLACK)

    def render_player(self, player) -> None:
        """
        Render a player on the screen.

        Args:
            player: The Player object to render.
        """
        position = player.get_position()
        
        if self.player_sprite:
            # Center the sprite on the player position
            sprite_rect = self.player_sprite.get_rect(center=position)
            self.screen.blit(self.player_sprite, sprite_rect)
        else:
            # Fallback to circle if sprite not loaded
            radius = player.size // 2
            pygame.draw.circle(self.screen, COLOR_VILLAGER, position, radius)
            pygame.draw.circle(self.screen, COLOR_BLACK, position, radius, 2)

    def render_player_with_camera(self, player, camera_offset: tuple) -> None:
        """
        Render a player on screen adjusted for camera offset.

        Args:
            player: The Player object to render.
            camera_offset: Tuple of (offset_x, offset_y) from camera.
        """
        # Get player position on map
        map_pos = player.get_position()
        
        # Calculate screen position (map position - camera offset)
        screen_x = map_pos[0] - camera_offset[0]
        screen_y = map_pos[1] - camera_offset[1]
        screen_pos = (screen_x, screen_y)
        
        if self.player_sprite:
            sprite_rect = self.player_sprite.get_rect(center=screen_pos)
            self.screen.blit(self.player_sprite, sprite_rect)
        else:
            radius = player.size // 2
            pygame.draw.circle(self.screen, COLOR_VILLAGER, screen_pos, radius)
            pygame.draw.circle(self.screen, COLOR_BLACK, screen_pos, radius, 2)

    def update_display(self) -> None:
        """Update the full display surface to the screen."""
        pygame.display.flip()