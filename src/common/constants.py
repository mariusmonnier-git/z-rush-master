"""
Constants module for Z Rush game.

This module contains all global constants used throughout the game,
including window configuration, game settings, and color definitions.
"""

# ------------------------------------------------------------------------------
# Window Configuration
# ------------------------------------------------------------------------------

WINDOW_WIDTH = 960
WINDOW_HEIGHT = 640
WINDOW_TITLE = "Z Rush"
FPS = 60

# ------------------------------------------------------------------------------
# Game Settings
# ------------------------------------------------------------------------------

MAX_PLAYERS = 10
MIN_PLAYERS = 6

# Phase durations in seconds
NIGHT_DURATION = 45
DAY_DURATION = 60

# Player movement speed (pixels per second)
PLAYER_SPEED = 225

# ------------------------------------------------------------------------------
# Network Configuration
# ------------------------------------------------------------------------------

SERVER_HOST = "127.0.0.1"
SERVER_PORT = 5555
BUFFER_SIZE = 4096

# ------------------------------------------------------------------------------
# Colors (RGB format)
# ------------------------------------------------------------------------------

COLOR_BLACK = (0, 0, 0)
COLOR_WHITE = (255, 255, 255)
COLOR_NIGHT_OVERLAY = (26, 26, 62)
COLOR_DAY_OVERLAY = (255, 200, 100)

# Role colors
COLOR_ZOMBIE = (34, 197, 94)
COLOR_VILLAGER = (59, 130, 246)
COLOR_SHERIFF = (234, 179, 8)

# ------------------------------------------------------------------------------
# Asset Paths
# ------------------------------------------------------------------------------

ASSETS_DIR = "assets"
MAP_FILE = "map.png"