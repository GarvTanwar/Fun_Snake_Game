# Game Constants

# Window dimensions
WINDOW_WIDTH = 800
WINDOW_HEIGHT = 600
GRID_SIZE = 20  # Size of each grid cell in pixels
HEADER_HEIGHT = 80  # Header height for score display

# Calculate grid dimensions (accounting for header)
GRID_WIDTH = WINDOW_WIDTH // GRID_SIZE
GRID_HEIGHT = (WINDOW_HEIGHT - HEADER_HEIGHT) // GRID_SIZE

# Colors (RGB)
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
RED = (255, 0, 0)
GREEN = (0, 255, 0)
BLUE = (0, 0, 255)
DARK_GREEN = (0, 155, 0)
GRAY = (128, 128, 128)

# Snake colors
SNAKE_HEAD_COLOR = GREEN
SNAKE_BODY_COLOR = DARK_GREEN
FOOD_COLOR = RED
BACKGROUND_COLOR = BLACK
GRID_LINE_COLOR = GRAY

# Directions - using tuples for easy coordinate addition
UP = (0, -1)
DOWN = (0, 1)
LEFT = (-1, 0)
RIGHT = (1, 0)

# Game settings
INITIAL_SPEED = 5  # Frames per second (slower start)
SPEED_INCREMENT = 0.5  # Speed increase per food eaten (gradual)
MAX_SPEED = 15  # Maximum speed

# Snake settings
INITIAL_SNAKE_LENGTH = 1
