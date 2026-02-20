import pygame
import sys
import random

# --- CONFIGURATION ---
pygame.init()
pygame.font.init()

WIDTH, HEIGHT = 540, 650
WIN = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Sudoku Master")

# --- CLEAN COLOR PALETTE (Minimalist) ---
BG_COLOR = (250, 250, 250)      # Pure White-ish Gray
GRID_COLOR = (0, 0, 0)          # Black Lines
ACCENT_COLOR = (240, 240, 240)  # Very Light Gray for blocks
SELECTED_COLOR = (173, 216, 230)# Light Blue Highlight
TEXT_COLOR = (50, 50, 50)       # Dark Grey Text
USER_TEXT_COLOR = (0, 120, 215) # Professional Blue for input
ERROR_COLOR = (220, 50, 50)     # Red for errors

# Button Colors (Flat Design)
BTN_EASY = (76, 175, 80)        # Material Green
BTN_MED = (255, 152, 0)         # Material Orange
BTN_HARD = (244, 67, 54)        # Material Red
BTN_TEXT_COLOR = (255, 255, 255)# White Text on Buttons

# Fonts
FONT = pygame.font.SysFont("arial", 40, bold=True)
MENU_FONT = pygame.font.SysFont("arial", 30, bold=True)
INST_FONT = pygame.font.SysFont("arial", 20)
TITLE_FONT = pygame.font.SysFont("arial", 50, bold=True)

# --- SUDOKU GENERATOR (Logic Same) ---
def generate_sudoku_board(difficulty):
    base = 3
    side = base * base
    def pattern(r, c): return (base * (r % base) + r // base + c) % side
    def shuffle(s): return random.sample(s, len(s))
    rBase = range(base)
    rows = [g * base + r for g in shuffle(list(rBase)) for r in shuffle(list(rBase))]
    cols = [g * base + c for g in shuffle(list(rBase)) for c in shuffle(list(rBase))]
    nums = shuffle(list(range(1, base * base + 1)))
    board = [[nums[pattern(r, c)] for c in cols] for r in rows]
    squares = side * side
    empties = 0
    if difficulty == "EASY": empties = 30
    elif difficulty == "MEDIUM": empties = 40
    elif difficulty == "HARD": empties = 52
    for p in random.sample(range(squares), empties):
        board[p // side][p % side] = 0
    return board

# --- DRAWING FUNCTIONS ---

def draw_grid_background():
    WIN.fill(BG_COLOR)
    gap = 540 // 9
    for row in range(9):
        for col in range(9):
            if ((row // 3) + (col // 3)) % 2 == 1:
                pygame.draw.rect(WIN, ACCENT_COLOR, (col * gap, row * gap, gap, gap))

def draw_grid_lines():
    gap = 540 // 9
    for i in range(10):
        thick = 3 if i % 3 == 0 else 1
        pygame.draw.line(WIN, GRID_COLOR, (0, i * gap), (540, i * gap), thick)
        pygame.draw.line(WIN, GRID_COLOR, (i * gap, 0), (i * gap, 540), thick)

def draw_numbers(board, original_board):
    gap = 540 // 9
    for i in range(9):
        for j in range(9):
            if board[i][j] != 0:
                if original_board[i][j] != 0:
                    color = TEXT_COLOR
                else:
                    color = USER_TEXT_COLOR
                
                text = FONT.render(str(board[i][j]), 1, color)
                x = j * gap + (gap / 2 - text.get_width() / 2)
                y = i * gap + (gap / 2 - text.get_height() / 2)
                WIN.blit(text, (x, y))

def draw_highlight(pos):
    if pos:
        gap = 540 // 9
        x, y = pos
        pygame.draw.rect(WIN, SELECTED_COLOR, (x * gap, y * gap, gap, gap))
        pygame.draw.rect(WIN, (0,0,0), (x * gap, y * gap, gap, gap), 2)

# --- CLEANER MENU BUTTONS ---
def draw_button(text, color, y_pos, key_hint):
    btn_width = 220
    btn_height = 55
    x_pos = (WIDTH - btn_width) // 2
    
    # Simple Flat Button (No heavy shadow)
    pygame.draw.rect(WIN, color, (x_pos, y_pos, btn_width, btn_height), border_radius=10)
    pygame.draw.rect(WIN, (0,0,0), (x_pos, y_pos, btn_width, btn_height), 2, border_radius=10) # Thin border
    
    # Text inside button
    text_surf = MENU_FONT.render(text, 1, BTN_TEXT_COLOR)
    WIN.blit(text_surf, (WIDTH/2 - text_surf.get_width()/2, y_pos + 10))
    
    # Key hint outside button (e.g., "Press E")
    hint_surf = INST_FONT.render(f"Press '{key_hint}'", 1, (100, 100, 100))
    WIN.blit(hint_surf, (WIDTH/2 + 130, y_pos + 15))

def draw_menu():
    WIN.fill(BG_COLOR)
    
    # Title
    title = TITLE_FONT.render("Sudoku", 1, (0, 0, 0))
    sub_title = INST_FONT.render("Select Difficulty", 1, (100, 100, 100))
    
    WIN.blit(title, (WIDTH/2 - title.get_width()/2, 80))
    WIN.blit(sub_title, (WIDTH/2 - sub_title.get_width()/2, 140))
    
    # Clean Buttons
    draw_button("Easy", BTN_EASY, 220, "E")
    draw_button("Medium", BTN_MED, 310, "M")
    draw_button("Hard", BTN_HARD, 400, "H")
    
    pygame.display.update()

# --- MAIN LOOP ---
def main():
    run = True
    game_state = "MENU"
    board = []
    original_board = []
    selected = None

    while run:
        if game_state == "MENU":
            draw_menu()
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    run = False
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_e:
                        board = generate_sudoku_board("EASY")
                        original_board = [row[:] for row in board]
                        game_state = "PLAYING"
                    if event.key == pygame.K_m:
                        board = generate_sudoku_board("MEDIUM")
                        original_board = [row[:] for row in board]
                        game_state = "PLAYING"
                    if event.key == pygame.K_h:
                        board = generate_sudoku_board("HARD")
                        original_board = [row[:] for row in board]
                        game_state = "PLAYING"

        elif game_state == "PLAYING":
            draw_grid_background()
            draw_highlight(selected)
            draw_grid_lines()
            draw_numbers(board, original_board)
            
            # Bottom bar
            pygame.draw.rect(WIN, (240, 240, 240), (0, 545, WIDTH, HEIGHT-545))
            pygame.draw.line(WIN, (0,0,0), (0, 545), (540, 545), 2)
            
            inst_text = INST_FONT.render("DEL to Clear | ESC for Menu", 1, (50, 50, 50))
            WIN.blit(inst_text, (WIDTH/2 - inst_text.get_width()/2, 575))
            
            pygame.display.update()

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    run = False
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_ESCAPE:
                        game_state = "MENU"
                        selected = None
                if event.type == pygame.MOUSEBUTTONDOWN:
                    pos = pygame.mouse.get_pos()
                    if pos[1] < 540:
                        gap = 540 // 9
                        x, y = pos[0] // gap, pos[1] // gap
                        selected = (int(x), int(y))
                if event.type == pygame.KEYDOWN and selected:
                    row, col = selected[1], selected[0]
                    if original_board[row][col] == 0:
                        key_mapping = {
                            pygame.K_1: 1, pygame.K_2: 2, pygame.K_3: 3,
                            pygame.K_4: 4, pygame.K_5: 5, pygame.K_6: 6,
                            pygame.K_7: 7, pygame.K_8: 8, pygame.K_9: 9
                        }
                        if event.key in key_mapping:
                            board[row][col] = key_mapping[event.key]
                        if event.key == pygame.K_DELETE or event.key == pygame.K_BACKSPACE:
                            board[row][col] = 0

    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    main()