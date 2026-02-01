"""
Vector2D module for Z Rush game.

This module provides a 2D vector class for position and movement calculations.
"""

import math


class Vector2D:
    """
    A 2D vector class for position and movement calculations.
    
    Attributes:
        x (float): The x coordinate.
        y (float): The y coordinate.
    """

    def __init__(self, x: float = 0, y: float = 0):
        """
        Initialize a Vector2D.

        Args:
            x: The x coordinate. Defaults to 0.
            y: The y coordinate. Defaults to 0.
        """
        self.x = x
        self.y = y

    def __add__(self, other: 'Vector2D') -> 'Vector2D':
        """Add two vectors."""
        return Vector2D(self.x + other.x, self.y + other.y)

    def __sub__(self, other: 'Vector2D') -> 'Vector2D':
        """Subtract two vectors."""
        return Vector2D(self.x - other.x, self.y - other.y)

    def __mul__(self, scalar: float) -> 'Vector2D':
        """Multiply vector by a scalar."""
        return Vector2D(self.x * scalar, self.y * scalar)

    def __repr__(self) -> str:
        """String representation of the vector."""
        return f"Vector2D({self.x}, {self.y})"

    def copy(self) -> 'Vector2D':
        """Return a copy of this vector."""
        return Vector2D(self.x, self.y)

    def length(self) -> float:
        """Calculate the length (magnitude) of the vector."""
        return math.sqrt(self.x ** 2 + self.y ** 2)

    def normalize(self) -> 'Vector2D':
        """
        Return a normalized (unit length) version of this vector.
        
        Returns:
            A new Vector2D with length 1, or zero vector if length is 0.
        """
        length = self.length()
        if length == 0:
            return Vector2D(0, 0)
        return Vector2D(self.x / length, self.y / length)

    def distance_to(self, other: 'Vector2D') -> float:
        """
        Calculate the distance to another vector.

        Args:
            other: The other vector.

        Returns:
            The distance between the two vectors.
        """
        return (self - other).length()

    def as_tuple(self) -> tuple:
        """Return the vector as a tuple (x, y)."""
        return (self.x, self.y)

    def as_int_tuple(self) -> tuple:
        """Return the vector as an integer tuple (int(x), int(y))."""
        return (int(self.x), int(self.y))
