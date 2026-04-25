import pygame
import sys

# Constants
WIDTH, HEIGHT = 600, 600
LINE_WIDTH = 8
BOARD_SIZE = 3
SQUARE_SIZE = WIDTH // BOARD_SIZE
CIRCLE_RADIUS = SQUARE_SIZE // 3
CIRCLE_WIDTH = 10
X_WIDTH = 10

# Colors
BG_COLOR = (50, 50, 50)
LINE_COLOR = (255, 255, 255)
CIRCLE_COLOR = (0, 150, 150)
X_COLOR = (200, 0, 0)

# Initialize Pygame
pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Tic Tac Toe")

font = pygame.font.Font(None, 72)
screen.fill(BG_COLOR)

# Game variables
board = [[None] * BOARD_SIZE for _ in range(BOARD_SIZE)]
current_player = "X"
game_over = False

def draw_board():
    """Draw the game grid."""
    for row in range(1, BOARD_SIZE):
        pygame.draw.line(screen, LINE_COLOR, (0, row * SQUARE_SIZE), (WIDTH, row * SQUARE_SIZE), LINE_WIDTH)
    for col in range(1, BOARD_SIZE):
        pygame.draw.line(screen, LINE_COLOR, (col * SQUARE_SIZE, 0), (col * SQUARE_SIZE, HEIGHT), LINE_WIDTH)

def draw_figures():
    """Draw X and O on the board."""
    for row in range(BOARD_SIZE):
        for col in range(BOARD_SIZE):
            if board[row][col] == "X":
                start_pos1 = (col * SQUARE_SIZE + 20, row * SQUARE_SIZE + 20)
                end_pos1 = (col * SQUARE_SIZE + SQUARE_SIZE - 20, row * SQUARE_SIZE + SQUARE_SIZE - 20)
                start_pos2 = (col * SQUARE_SIZE + SQUARE_SIZE - 20, row * SQUARE_SIZE + 20)
                end_pos2 = (col * SQUARE_SIZE + 20, row * SQUARE_SIZE + SQUARE_SIZE - 20)
                pygame.draw.line(screen, X_COLOR, start_pos1, end_pos1, X_WIDTH)
                pygame.draw.line(screen, X_COLOR, start_pos2, end_pos2, X_WIDTH)
            elif board[row][col] == "O":
                center = (col * SQUARE_SIZE + SQUARE_SIZE // 2, row * SQUARE_SIZE + SQUARE_SIZE // 2)
                pygame.draw.circle(screen, CIRCLE_COLOR, center, CIRCLE_RADIUS, CIRCLE_WIDTH)

def check_winner():
    """Check if there is a winner or a draw."""
    global game_over
    # Check rows and columns
    for i in range(BOARD_SIZE):
        if board[i][0] == board[i][1] == board[i][2] and board[i][0] is not None:
            return board[i][0]
        if board[0][i] == board[1][i] == board[2][i] and board[0][i] is not None:
            return board[0][i]

    # Check diagonals
    if board[0][0] == board[1][1] == board[2][2] and board[0][0] is not None:
        return board[0][0]
    if board[0][2] == board[1][1] == board[2][0] and board[0][2] is not None:
        return board[0][2]

    # Check for draw
    if all(board[row][col] is not None for row in range(BOARD_SIZE) for col in range(BOARD_SIZE)):
        return "Draw"

    return None

def display_message(message):
    """Display a message in the center of the screen."""
    text = font.render(message, True, LINE_COLOR)
    screen.blit(text, ((WIDTH - text.get_width()) // 2, (HEIGHT - text.get_height()) // 2))
    pygame.display.update()
    pygame.time.delay(2000)
    reset_game()

def reset_game():
    """Reset the game to its initial state."""
    global board, current_player, game_over
    board = [[None] * BOARD_SIZE for _ in range(BOARD_SIZE)]
    current_player = "X"
    game_over = False
    screen.fill(BG_COLOR)
    draw_board()

# Main game loop
draw_board()
while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        if event.type == pygame.MOUSEBUTTONDOWN and not game_over:
            mouseX, mouseY = event.pos
            row, col = mouseY // SQUARE_SIZE, mouseX // SQUARE_SIZE

            if board[row][col] is None:
                board[row][col] = current_player
                draw_figures()

                winner = check_winner()
                if winner:
                    if winner == "Draw":
                        display_message("It's a Draw!")
                    else:
                        display_message(f"{winner} Wins!")
                    game_over = True
                else:
                    current_player = "O" if current_player == "X" else "X"

    pygame.display.update()