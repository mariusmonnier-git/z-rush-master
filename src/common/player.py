"""
Player module for Z Rush game.

This module contains the Player class representing a game character.
"""

from utils.vector import Vector2D
from common.constants import PLAYER_SPEED, WINDOW_WIDTH, WINDOW_HEIGHT
# Map dimensions (larger than window for scrolling)
MAP_WIDTH = 1920
MAP_HEIGHT = 1280

class Player:
    """
    Represents a player character in the game.
    
    Attributes:
        player_id (str): Unique identifier for the player.
        position (Vector2D): Current position on the map.
        velocity (Vector2D): Current movement direction.
        speed (float): Movement speed in pixels per second.
        size (int): Diameter of the player circle in pixels.
    """

    def __init__(self, player_id: str, x: float = 0, y: float = 0):
        """
        Initialize a Player.

        Args:
            player_id: Unique identifier for the player.
            x: Initial x position. Defaults to 0.
            y: Initial y position. Defaults to 0.
        """
        self.player_id = player_id
        self.position = Vector2D(x, y)
        self.velocity = Vector2D(0, 0)
        self.speed = PLAYER_SPEED
        self.size = 35  # Diameter in pixels

    def set_direction(self, dx: float, dy: float) -> None:
        """
        Set the movement direction.

        Args:
            dx: Direction on x-axis (-1, 0, or 1).
            dy: Direction on y-axis (-1, 0, or 1).
        """
        direction = Vector2D(dx, dy)
        # Normalize to prevent faster diagonal movement
        if direction.length() > 0:
            self.velocity = direction.normalize()
        else:
            self.velocity = Vector2D(0, 0)

    def stop(self) -> None:
        """Stop all movement."""
        self.velocity = Vector2D(0, 0)

    def update(self, delta_time: float) -> None:
        """
        Update the player position based on velocity and time.

        Args:
            delta_time: Time elapsed since last update in seconds.
        """
        if self.velocity.length() > 0:
            # Calculate movement
            movement = self.velocity * (self.speed * delta_time)
            new_position = self.position + movement
            
            # Clamp position to map boundaries
            half_size = self.size / 2
            new_position.x = max(half_size, min(new_position.x, MAP_WIDTH - half_size))
            new_position.y = max(half_size, min(new_position.y, MAP_HEIGHT - half_size))
            
            self.position = new_position

    def get_position(self) -> tuple:
        """
        Get the current position as a tuple.

        Returns:
            Tuple of (x, y) coordinates.
        """
        return self.position.as_int_tuple()
