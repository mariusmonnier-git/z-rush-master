"""
Input handler module for Z Rush game.

This module handles keyboard input for player movement.
"""

import pygame


class InputHandler:
    """
    Handles keyboard input for player movement.
    
    Supports both ZQSD (French keyboard) and arrow keys.
    """

    def __init__(self):
        """Initialize the input handler."""
        pass

    def get_direction(self) -> tuple:
        """
        Get the current movement direction based on pressed keys.

        Returns:
            Tuple of (dx, dy) where each value is -1, 0, or 1.
        """
        keys = pygame.key.get_pressed()
        
        dx = 0
        dy = 0
        
        # Horizontal movement (Q/D or Left/Right arrows)
        if keys[pygame.K_q] or keys[pygame.K_LEFT]:
            dx = -1
        elif keys[pygame.K_d] or keys[pygame.K_RIGHT]:
            dx = 1
        
        # Vertical movement (Z/S or Up/Down arrows)
        if keys[pygame.K_z] or keys[pygame.K_UP]:
            dy = -1
        elif keys[pygame.K_s] or keys[pygame.K_DOWN]:
            dy = 1
        
        return (dx, dy)

    def is_moving(self) -> bool:
        """
        Check if any movement key is pressed.

        Returns:
            True if a movement key is pressed, False otherwise.
        """
        dx, dy = self.get_direction()
        return dx != 0 or dy != 0
