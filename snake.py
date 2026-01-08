from collections import deque
from constants import UP, DOWN, LEFT, RIGHT, INITIAL_SNAKE_LENGTH, GRID_WIDTH, GRID_HEIGHT


class Snake:
    """
    Snake class using deque for O(1) head insertion and tail removal.

    DSA Concepts:
    - Deque: Efficient double-ended queue operations
    - Set: O(1) collision detection for body segments
    """

    def __init__(self, start_x, start_y):
        """
        Initialize snake at starting position.

        Args:
            start_x: Starting x coordinate
            start_y: Starting y coordinate
        """
        # Use deque for O(1) append and pop operations
        self.body = deque()

        # Initialize snake with starting length (moving right)
        for i in range(INITIAL_SNAKE_LENGTH):
            self.body.append((start_x - i, start_y))

        # Current direction (None means snake hasn't started moving yet)
        self.direction = None

        # Next direction (buffered to handle quick key presses)
        self.next_direction = None

        # Track if snake is growing (when it eats food)
        self.growing = False

    def get_head(self):
        """Get the head position of the snake."""
        return self.body[0]

    def get_body_set(self):
        """
        Return body as a set for O(1) collision checking.

        DSA: Converting deque to set for fast membership testing.
        """
        return set(self.body)

    def change_direction(self, new_direction):
        """
        Change snake direction with validation to prevent 180-degree turns.

        Args:
            new_direction: Tuple representing new direction (dx, dy)
        """
        # If snake hasn't started moving yet, allow any direction
        if self.direction is None:
            self.next_direction = new_direction
            return

        # Prevent moving in opposite direction (180-degree turn)
        # This is an important game rule and prevents instant self-collision
        opposite_directions = {
            UP: DOWN,
            DOWN: UP,
            LEFT: RIGHT,
            RIGHT: LEFT
        }

        if new_direction != opposite_directions.get(self.direction):
            self.next_direction = new_direction

    def move(self):
        """
        Move the snake one step in current direction.

        DSA Operations:
        - O(1) appendleft to add new head
        - O(1) pop to remove tail (if not growing)

        Returns:
            tuple: New head position
        """
        # Update direction (from buffered input)
        self.direction = self.next_direction

        # Don't move if no direction is set yet
        if self.direction is None:
            return self.get_head()

        # Calculate new head position
        head_x, head_y = self.get_head()
        dx, dy = self.direction
        new_head = (head_x + dx, head_y + dy)

        # Add new head to front of deque - O(1)
        self.body.appendleft(new_head)

        # Remove tail if not growing - O(1)
        if not self.growing:
            self.body.pop()
        else:
            # Reset growing flag after one growth step
            self.growing = False

        return new_head

    def grow(self):
        """
        Mark snake to grow on next move.
        When growing=True, tail isn't removed on next move.
        """
        self.growing = True

    def check_wall_collision(self):
        """
        Check if snake head collided with wall.

        Returns:
            bool: True if collision detected
        """
        head_x, head_y = self.get_head()
        return (head_x < 0 or head_x >= GRID_WIDTH or
                head_y < 0 or head_y >= GRID_HEIGHT)

    def check_self_collision(self):
        """
        Check if snake head collided with its own body.

        DSA: Using set membership test for O(1) collision check.
        We exclude the head itself from the check.

        Returns:
            bool: True if self-collision detected
        """
        head = self.get_head()
        # Check if head position exists in body (excluding head itself)
        # Convert to list and check from index 1 onwards
        body_without_head = list(self.body)[1:]
        return head in body_without_head

    def get_length(self):
        """Get current length of snake."""
        return len(self.body)
