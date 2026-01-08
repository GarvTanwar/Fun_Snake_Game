import random
from constants import GRID_WIDTH, GRID_HEIGHT


class Board:
    """
    Board class for managing game state, food placement, and collisions.

    DSA Concepts:
    - 2D grid representation (conceptual)
    - Random selection from available positions
    - Set operations for efficient empty cell finding
    """

    def __init__(self):
        """Initialize the game board."""
        self.width = GRID_WIDTH
        self.height = GRID_HEIGHT
        self.food_position = None
        self.score = 0

    def generate_food(self, snake_body_set):
        """
        Generate food at a random empty position.

        DSA Approach:
        1. Generate all possible positions (set of all grid cells)
        2. Subtract snake body positions (set difference)
        3. Random selection from remaining positions

        This is more efficient than repeatedly generating random positions
        until finding an empty one, especially when snake is large.

        Args:
            snake_body_set: Set of positions occupied by snake

        Returns:
            tuple: Food position (x, y) or None if no space available
        """
        # Generate all possible grid positions
        all_positions = {
            (x, y)
            for x in range(self.width)
            for y in range(self.height)
        }

        # Find empty positions using set difference - O(n) where n is grid size
        empty_positions = all_positions - snake_body_set

        if empty_positions:
            # Random selection from empty positions
            self.food_position = random.choice(list(empty_positions))
            return self.food_position
        else:
            # No empty space (game technically won - snake fills entire grid)
            self.food_position = None
            return None

    def check_food_collision(self, head_position):
        """
        Check if snake head is at food position.

        Args:
            head_position: Current head position tuple (x, y)

        Returns:
            bool: True if food eaten
        """
        if self.food_position and head_position == self.food_position:
            self.score += 1
            return True
        return False

    def get_food_position(self):
        """Get current food position."""
        return self.food_position

    def get_score(self):
        """Get current score."""
        return self.score

    def reset(self):
        """Reset board state."""
        self.food_position = None
        self.score = 0
