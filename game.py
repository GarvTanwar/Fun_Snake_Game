import pygame
import sys
from snake import Snake
from board import Board
from constants import (
    WINDOW_WIDTH, WINDOW_HEIGHT, GRID_SIZE,
    BLACK, WHITE, RED, GREEN, DARK_GREEN, GRAY,
    SNAKE_HEAD_COLOR, SNAKE_BODY_COLOR, FOOD_COLOR,
    BACKGROUND_COLOR, GRID_LINE_COLOR,
    UP, DOWN, LEFT, RIGHT,
    INITIAL_SPEED, SPEED_INCREMENT, MAX_SPEED,
    GRID_WIDTH, GRID_HEIGHT
)


class SnakeGame:
    """
    Main game class that handles game loop, rendering, and input.

    DSA Concepts Applied:
    - Event-driven programming
    - State management
    - Frame-based game loop timing
    """

    def __init__(self):
        """Initialize the game."""
        # Initialize Pygame
        pygame.init()

        # Set up display
        self.screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
        pygame.display.set_caption('Snake Game - DSA Practice')

        # Clock for controlling frame rate
        self.clock = pygame.time.Clock()

        # Font for displaying score
        self.font = pygame.font.Font(None, 36)
        self.large_font = pygame.font.Font(None, 72)

        # Game state
        self.running = True
        self.game_over = False
        self.paused = False
        self.show_rules = False  # Toggle for rules screen

        # Game speed (FPS)
        self.speed = INITIAL_SPEED

        # Initialize game objects
        self.snake = Snake(GRID_WIDTH // 2, GRID_HEIGHT // 2)
        self.board = Board()

        # Generate initial food
        self.board.generate_food(self.snake.get_body_set())

    def handle_input(self):
        """
        Handle keyboard input and game events.

        DSA: Event queue processing
        """
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False

            if event.type == pygame.KEYDOWN:
                # Toggle rules screen with R key (works anytime)
                if event.key == pygame.K_r:
                    self.show_rules = not self.show_rules
                elif event.key == pygame.K_ESCAPE:
                    self.running = False
                elif self.game_over:
                    # Restart game on any key press after game over
                    if event.key == pygame.K_SPACE:
                        self.reset_game()
                elif not self.show_rules:
                    # Direction controls (only when not showing rules)
                    if event.key == pygame.K_UP or event.key == pygame.K_w:
                        self.snake.change_direction(UP)
                    elif event.key == pygame.K_DOWN or event.key == pygame.K_s:
                        self.snake.change_direction(DOWN)
                    elif event.key == pygame.K_LEFT or event.key == pygame.K_a:
                        self.snake.change_direction(LEFT)
                    elif event.key == pygame.K_RIGHT or event.key == pygame.K_d:
                        self.snake.change_direction(RIGHT)
                    elif event.key == pygame.K_SPACE:
                        self.paused = not self.paused

    def update(self):
        """
        Update game state.

        This is where the main game logic happens:
        1. Move snake
        2. Check collisions
        3. Handle food eating
        4. Update score and speed
        """
        if self.game_over or self.paused or self.show_rules:
            return

        # Move snake
        new_head = self.snake.move()

        # Check wall collision
        if self.snake.check_wall_collision():
            self.game_over = True
            return

        # Check self collision
        if self.snake.check_self_collision():
            self.game_over = True
            return

        # Check food collision
        if self.board.check_food_collision(new_head):
            # Snake eats food
            self.snake.grow()

            # Generate new food
            self.board.generate_food(self.snake.get_body_set())

            # Increase speed (up to max)
            if self.speed < MAX_SPEED:
                self.speed += SPEED_INCREMENT

            # Check win condition (entire grid filled)
            if self.board.get_food_position() is None:
                self.game_over = True  # You won!

    def draw_header(self):
        """Draw header section with score, length, speed, and rules button."""
        # Draw header background
        header_height = 80
        pygame.draw.rect(self.screen, (30, 30, 30), (0, 0, WINDOW_WIDTH, header_height))
        pygame.draw.line(self.screen, GRAY, (0, header_height), (WINDOW_WIDTH, header_height), 2)

        # Score
        score_text = self.font.render(f'Score: {self.board.get_score()}', True, WHITE)
        self.screen.blit(score_text, (20, 15))

        # Length
        length_text = self.font.render(f'Length: {self.snake.get_length()}', True, WHITE)
        self.screen.blit(length_text, (20, 45))

        # Speed
        speed_text = self.font.render(f'Speed: {self.speed:.1f}', True, WHITE)
        self.screen.blit(speed_text, (WINDOW_WIDTH - 180, 15))

        # Rules button hint
        rules_text = self.font.render('Press R for Rules', True, GREEN)
        self.screen.blit(rules_text, (WINDOW_WIDTH - 230, 45))

    def draw_rules_screen(self):
        """Draw rules and goals screen as overlay."""
        # Semi-transparent overlay
        overlay = pygame.Surface((WINDOW_WIDTH, WINDOW_HEIGHT))
        overlay.set_alpha(230)
        overlay.fill((20, 20, 20))
        self.screen.blit(overlay, (0, 0))

        # Title
        title_font = pygame.font.Font(None, 60)
        title = title_font.render('SNAKE GAME', True, GREEN)
        title_rect = title.get_rect(center=(WINDOW_WIDTH // 2, 80))
        self.screen.blit(title, title_rect)

        # Goal section
        y_offset = 150
        goal_font = pygame.font.Font(None, 40)
        goal_title = goal_font.render('GOAL:', True, WHITE)
        self.screen.blit(goal_title, (100, y_offset))

        y_offset += 50
        small_font = pygame.font.Font(None, 28)
        goals = [
            "Eat the red food to grow your snake and increase your score",
            "Try to fill the entire grid with your snake to WIN!",
        ]
        for goal in goals:
            goal_text = small_font.render(goal, True, GRAY)
            self.screen.blit(goal_text, (120, y_offset))
            y_offset += 35

        # Rules section
        y_offset += 30
        rules_title = goal_font.render('RULES:', True, WHITE)
        self.screen.blit(rules_title, (100, y_offset))

        y_offset += 50
        rules = [
            "Use Arrow Keys or WASD to move the snake",
            "The snake will die if it hits the wall",
            "The snake will die if it runs into itself",
            "Speed increases gradually as you eat more food",
            "Press SPACE to pause/resume the game",
        ]
        for rule in rules:
            rule_text = small_font.render(rule, True, GRAY)
            self.screen.blit(rule_text, (120, y_offset))
            y_offset += 35

        # Close instruction
        y_offset += 30
        close_text = goal_font.render('Press R to close', True, RED)
        close_rect = close_text.get_rect(center=(WINDOW_WIDTH // 2, y_offset))
        self.screen.blit(close_text, close_rect)

    def draw(self):
        """
        Render the game state.

        Draws:
        - Background and grid
        - Snake (head and body with different colors)
        - Food
        - Score and header
        - Game over / pause messages
        - Rules screen (when toggled)
        """
        # Clear screen
        self.screen.fill(BACKGROUND_COLOR)

        # Draw grid (offset by header height)
        header_height = 80
        for x in range(0, WINDOW_WIDTH, GRID_SIZE):
            pygame.draw.line(self.screen, GRID_LINE_COLOR, (x, header_height), (x, WINDOW_HEIGHT))
        for y in range(header_height, WINDOW_HEIGHT, GRID_SIZE):
            pygame.draw.line(self.screen, GRID_LINE_COLOR, (0, y), (WINDOW_WIDTH, y))

        # Draw snake body (offset by header)
        for i, (x, y) in enumerate(self.snake.body):
            rect = pygame.Rect(x * GRID_SIZE, y * GRID_SIZE + header_height, GRID_SIZE, GRID_SIZE)
            if i == 0:
                # Head - different color
                pygame.draw.rect(self.screen, SNAKE_HEAD_COLOR, rect)
            else:
                # Body
                pygame.draw.rect(self.screen, SNAKE_BODY_COLOR, rect)
            # Draw border for better visibility
            pygame.draw.rect(self.screen, BLACK, rect, 1)

        # Draw food (offset by header)
        if self.board.get_food_position():
            food_x, food_y = self.board.get_food_position()
            food_rect = pygame.Rect(food_x * GRID_SIZE, food_y * GRID_SIZE + header_height,
                                   GRID_SIZE, GRID_SIZE)
            pygame.draw.rect(self.screen, FOOD_COLOR, food_rect)
            pygame.draw.rect(self.screen, BLACK, food_rect, 1)

        # Draw header
        self.draw_header()

        # Draw pause message
        if self.paused:
            pause_text = self.large_font.render('PAUSED', True, WHITE)
            text_rect = pause_text.get_rect(center=(WINDOW_WIDTH // 2, WINDOW_HEIGHT // 2))
            self.screen.blit(pause_text, text_rect)

            instruction_text = self.font.render('Press SPACE to continue', True, WHITE)
            inst_rect = instruction_text.get_rect(center=(WINDOW_WIDTH // 2, WINDOW_HEIGHT // 2 + 50))
            self.screen.blit(instruction_text, inst_rect)

        # Draw game over message
        if self.game_over:
            # Check if won or lost
            if self.board.get_food_position() is None and self.snake.get_length() == GRID_WIDTH * GRID_HEIGHT:
                game_over_text = self.large_font.render('YOU WON!', True, GREEN)
            else:
                game_over_text = self.large_font.render('GAME OVER', True, RED)

            text_rect = game_over_text.get_rect(center=(WINDOW_WIDTH // 2, WINDOW_HEIGHT // 2 - 50))
            self.screen.blit(game_over_text, text_rect)

            score_text = self.font.render(f'Final Score: {self.board.get_score()}', True, WHITE)
            score_rect = score_text.get_rect(center=(WINDOW_WIDTH // 2, WINDOW_HEIGHT // 2 + 20))
            self.screen.blit(score_text, score_rect)

            restart_text = self.font.render('Press SPACE to restart or ESC to quit', True, WHITE)
            restart_rect = restart_text.get_rect(center=(WINDOW_WIDTH // 2, WINDOW_HEIGHT // 2 + 70))
            self.screen.blit(restart_text, restart_rect)

        # Draw rules screen on top if toggled
        if self.show_rules:
            self.draw_rules_screen()

        # Update display
        pygame.display.flip()

    def reset_game(self):
        """Reset game to initial state."""
        self.game_over = False
        self.paused = False
        self.speed = INITIAL_SPEED
        self.snake = Snake(GRID_WIDTH // 2, GRID_HEIGHT // 2)
        self.board.reset()
        self.board.generate_food(self.snake.get_body_set())

    def run(self):
        """
        Main game loop.

        DSA: Frame-based game loop with fixed time step
        """
        print("Snake Game Started!")
        print("Controls:")
        print("  Arrow Keys or WASD - Move")
        print("  SPACE - Pause/Resume")
        print("  ESC - Quit")
        print("\nGoal: Eat food to grow and increase your score!")
        print("Avoid hitting walls and yourself!\n")

        while self.running:
            # Handle input
            self.handle_input()

            # Update game state
            self.update()

            # Render
            self.draw()

            # Control frame rate
            self.clock.tick(self.speed)

        # Quit
        pygame.quit()
        sys.exit()


def main():
    """Entry point for the game."""
    game = SnakeGame()
    game.run()


if __name__ == '__main__':
    main()
