# Run Command: py -3.12 board.py

import arcade

# Set Rows and Columns for board
ROW_COUNT = 3
COLUMN_COUNT = 3

# Set the Width and Height of each square
WIDTH = 150
HEIGHT = 150

# Set margins
MARGINS = 5

# Math to figure out board dimensions
BOARD_WIDTH = (WIDTH + MARGINS) * COLUMN_COUNT + MARGINS #470
BOARD_HEIGHT = (HEIGHT + MARGINS) * ROW_COUNT + MARGINS #470

# Set height and width for the window
WINDOW_WIDTH = 800
WINDOW_HEIGHT = 600

# O = 1
# X = 2

class GameView(arcade.View):

    def __init__(self):
        super().__init__()
        # create a current player variable
        self.current_player = 1 # O always starts

        # create a variable that stores if the game is over and a variable that stores the winner
        self.game_over = False # Game over always starts as false
        self.winner = None # winner always starts as none

        self.winning_line = ""

        #Score variables
        self.x_score = 0
        self.o_score = 0
        self.tie_score = 0

        #Load in-game sounds
        self.place_piece_sound = arcade.load_sound("sounds/click4.ogg")
        self.win_sound = arcade.load_sound("sounds/win.mp3")

        #Load custom fonts
        arcade.load_font("fonts/Qilka-Bold copy.otf")

        #Board is not full initially
        self.board_full = False

        # Create a two-dimensional array, this is the board in memory
        # looks like this:
        # [
        #       [0, 0, 0],
        #       [0, 0, 0],
        #       [0, 0, 0]
        # ]
        self.grid = []
        for row in range(ROW_COUNT):
            self.grid.append([])
            for column in range(COLUMN_COUNT):
                self.grid[row].append(0)

    # Function for anything that happens when the mouse is clicked
    def on_mouse_press(self, x, y, button, modifiers):
        # play click sound when a piece is placed
        arcade.play_sound(self.place_piece_sound)

        # Change the x/y coordinates to grid coordinates
        # calculate for offset
        board_x = x - 165
        board_y = y - 25
        board_column = int(board_x // (WIDTH + MARGINS))
        board_row = int(board_y // (HEIGHT + MARGINS))

        # Make sure we are on the board
        if board_row < ROW_COUNT and board_column < COLUMN_COUNT:
            #prevent further moves after the game is over
            if not self.game_over:
                # Update board variable in memory
                if self.grid[board_row][board_column] == 0:
                    self.grid[board_row][board_column] = self.current_player #switch 0 to either 1 or 2 in memory

                    # win detection (Checks if all three squares in a row or column have the same value in memory and if the squares are not empty)
                    # for Right Column
                    if self.grid[0][2] == self.grid[1][2] and self.grid[1][2] == self.grid[2][2] and self.grid[0][2] != 0:
                        self.winning_line = "right column"
                        #Play a win sound effect
                        arcade.play_sound(self.win_sound)
                        self.game_over = True
                        self.winner = self.current_player
                        #update score
                        if self.winner == 1:
                             self.o_score += 1
                        else:
                             self.x_score += 1

                    #For Middle Column
                    if self.grid[0][1] == self.grid[1][1] and self.grid[1][1] == self.grid[2][1] and self.grid[0][1] != 0:
                        self.winning_line = "middle column"
                        #Play a win sound effect
                        arcade.play_sound(self.win_sound)
                        self.game_over = True
                        self.winner = self.current_player
                        #update score
                        if self.winner == 1:
                            self.o_score += 1
                        else:
                            self.x_score += 1

                    #For Left Column
                    if self.grid[0][0] == self.grid[1][0] and self.grid[1][0] == self.grid[2][0] and self.grid[0][0] != 0:
                        self.winning_line = "left column"
                        #Play a win sound effect
                        arcade.play_sound(self.win_sound)
                        self.game_over = True
                        self.winner = self.current_player
                        #update score
                        if self.winner == 1:
                           self.o_score += 1
                        else:
                            self.x_score += 1

                    #For Top Row
                    if self.grid[0][0] == self.grid[0][1] and self.grid[0][1] == self.grid[0][2] and self.grid[0][0] != 0:
                        self.winning_line = "top row"
                        #Play a win sound effect
                        arcade.play_sound(self.win_sound)
                        self.game_over = True
                        self.winner = self.current_player
                        #update score
                        if self.winner == 1:
                            self.o_score += 1
                        else:
                            self.x_score += 1

                    #For Middle Row
                    if self.grid[1][0] == self.grid[1][1] and self.grid[1][1] == self.grid[1][2] and self.grid[1][0] != 0:
                        self.winning_line = "middle row"
                        #Play a win sound effect
                        arcade.play_sound(self.win_sound)
                        self.game_over = True
                        self.winner = self.current_player
                        #update score
                        if self.winner == 1:
                            self.o_score += 1
                        else:
                            self.x_score += 1

                    #For Bottom Row
                    if self.grid[2][0] == self.grid[2][1] and self.grid[2][1] == self.grid[2][2] and self.grid[2][0] != 0:
                        self.winning_line = "bottom row"
                        #Play a win sound effect
                        arcade.play_sound(self.win_sound)
                        self.game_over = True
                        self.winner = self.current_player
                        #update score
                        if self.winner == 1:
                            self.o_score += 1
                        else:
                            self.x_score += 1

                    #For Top Left to Bottom Right Diagonal
                    if self.grid[0][0] == self.grid[1][1] and self.grid[1][1] == self.grid[2][2] and self.grid[0][0] != 0:
                        self.winning_line = "diagonal 1"
                        #Play a win sound effect
                        arcade.play_sound(self.win_sound)
                        self.game_over = True
                        self.winner = self.current_player
                        #update score
                        if self.winner == 1:
                            self.o_score += 1
                        else:
                            self.x_score += 1

                    #For Bottom Left to Top Right Diagonal
                    if self.grid[2][0] == self.grid[1][1] and self.grid[1][1] == self.grid[0][2] and self.grid[2][0] != 0:
                        self.winning_line = "diagonal 2"
                        #Play a win sound effect
                        arcade.play_sound(self.win_sound)
                        self.game_over = True
                        self.winner = self.current_player
                        #update score
                        if self.winner == 1:
                            self.o_score += 1
                        else:
                            self.x_score += 1

                    # code that switches player's turns
                    if self.current_player == 1:
                        self.current_player = 2
                    else:
                        self.current_player = 1

            #Tie Detection ( Loops thorough all squares on the board checking if any have a zero in memory,
            # if a square has a zero then the board is not full)
            self.board_full = True  #assume board is full initially        
            for row in range(ROW_COUNT):
                    for column in range(COLUMN_COUNT):
                        if self.grid[row][column] == 0:
                            self.board_full = False

            #Add to the tie score if there is no winner and the board is full
            if self.winner == None and self.board_full:
                 self.tie_score += 1
                 
    #Restart the game when 'R' key is pressed (Redraw a clean board, set current player back to 'O', set game over to false, have no winner, and the board is not full)
    def on_key_press(self, symbol, modifiers):
            if symbol == arcade.key.R:
                    # Redraw the fresh grid in memory
                    self.grid = []
                    for row in range(ROW_COUNT):
                        self.grid.append([])
                        for column in range(COLUMN_COUNT):
                            self.grid[row].append(0)
                    self.current_player = 1
                    self.game_over = False
                    self.winner = None
                    self.board_full = False
                    self.winning_line = ""

        
    #Function that draws the title, current player display, grid board, pieces, and message boxes to the screen
    def on_draw(self):

        #Variables for Game Over message box
        message_x = WINDOW_WIDTH / 2
        message_y = WINDOW_HEIGHT / 2
        message_width = 300
        message_height = 150

        # Clear the screen
        self.clear()

        #Display O or X instead of 1 or 2
        if self.current_player == 1:
                current_player_display = "O"
        else: 
                current_player_display = "X"

        if self.winner == 1:
                winner_display = "O"
        else: 
                winner_display = "X"

        # Draw game title
        arcade.draw_text("Tic-Tac-Toe", 260, 540, arcade.color.WHITE, 40, font_name="Qilka")

        #Draw Turn Display
        arcade.draw_text(f"Current Turn: {current_player_display}", 300, 505, arcade.color.WHITE, 20, font_name="Qilka")

        #Draw Score tracking Displays
        arcade.draw_text(f"X Wins: {self.x_score}", 25, 505, arcade.color.WHITE, 20, font_name="Qilka")
        arcade.draw_text(f"O Wins: {self.o_score}", 25, 475, arcade.color.WHITE, 20, font_name="Qilka")
        arcade.draw_text(f"Ties: {self.tie_score}", 25, 445, arcade.color.WHITE, 20, font_name="Qilka")


        # Draw the grid
        for row in range(ROW_COUNT):
            for column in range(COLUMN_COUNT):

                #Initial x and y coords for the grid
                x = (MARGINS + WIDTH) * column + MARGINS + WIDTH // 2
                y = (MARGINS + HEIGHT) * row + MARGINS + HEIGHT // 2

                # Draw the boxes
                arcade.draw_rect_filled(arcade.rect.XYWH(x + 165, y + 25, WIDTH, HEIGHT), arcade.color.WHITE)

                # figure out what symbol to draw
                # if the grid has a 1 (O) in memory then draw an O
                #if the grid has a 2 (X) in memory, then draw an X
                if self.grid[row][column] == 1:
                    arcade.draw_circle_outline(x + 165, y + 25, 50, arcade.color.GREEN, 6)
                if self.grid[row][column] == 2:
                    arcade.draw_line((x + 165) - 50, (y + 25) + 50, (x + 165) + 50, (y + 25) - 50, arcade.color.RED, 6)
                    arcade.draw_line((x + 165) + 50, (y + 25) + 50, (x + 165) - 50, (y + 25) - 50, arcade.color.RED, 6)

        #Draw a line to show the winning line
        if self.winning_line == "right column":
             arcade.draw_line(x + 165, y + 25, (x + 165), (y + 25) / 4, arcade.color.GOLD, 12)

        if self.winning_line == "middle column":
                     arcade.draw_line(400, y + 25, 400, (y + 25) / 4, arcade.color.GOLD, 12)

        if self.winning_line == "left column":
                     arcade.draw_line(245, y + 25, 245, (y + 25) / 4, arcade.color.GOLD, 12)

        if self.winning_line == "top row":
                     arcade.draw_line(240, 100, 550, 100, arcade.color.GOLD, 12)

        if self.winning_line == "middle row":
                     arcade.draw_line(240, 255, 550, 255, arcade.color.GOLD, 12)

        if self.winning_line == "bottom row":
                     arcade.draw_line(240, 410, 550, 410, arcade.color.GOLD, 12)

        if self.winning_line == "diagonal 1":
                     arcade.draw_line(x + 165, y + 25, 245, (y + 25) / 4, arcade.color.GOLD, 12)

        if self.winning_line == "diagonal 2":
                     arcade.draw_line(245, y + 25, x + 165, (y + 25) / 4,arcade.color.GOLD, 12)

        #Draw a message box for when someone wins (checks if the game over variable is True or False at this point)
        if self.game_over:
                arcade.draw_rect_filled(arcade.rect.XYWH(message_x, message_y, message_width, message_height), arcade.color.WHITE)
                arcade.draw_rect_outline(arcade.rect.XYWH(message_x, message_y, message_width, message_height), arcade.color.CATALINA_BLUE, 5)
                arcade.draw_text(f"Player {winner_display} Wins", message_x - 140, message_y, arcade.color.BLACK, 30, font_name="Qilka")
                arcade.draw_text(f"Press 'R' to Try Again", message_x - 140, message_y - 50, arcade.color.BLACK, 20, font_name="Qilka")

        #Draw a message box for when there is a tie (checks if winner = None and if the board is full.)
        if self.winner == None and self.board_full:
            arcade.draw_rect_filled(arcade.rect.XYWH(message_x, message_y, message_width, message_height), arcade.color.WHITE)
            arcade.draw_rect_outline(arcade.rect.XYWH(message_x, message_y, message_width, message_height), arcade.color.CATALINA_BLUE, 5)
            arcade.draw_text(f"It's a Tie! :0", message_x - 130, message_y, arcade.color.BLACK, 35, font_name="Qilka")
            arcade.draw_text(f"Press 'R' to Try Again", message_x - 140, message_y - 50, arcade.color.BLACK, 20, font_name="Qilka")

                
                

        


# main function that creates the window,
# sets the background color of the window,
# sets up the game view, shows it on the screen and starts the game loop
def main():
    """ Main function """
    # Create a window class. This is what actually shows up on screen
    window = arcade.Window(WINDOW_WIDTH, WINDOW_HEIGHT, "Tic-Tac-Toe")

    #set the background color of the window
    window.background_color = arcade.color.CATALINA_BLUE

    # Create and setup the GameView
    game = GameView()

    # Show GameView on screen
    window.show_view(game)

    # Start the arcade game loop
    arcade.run()


if __name__ == "__main__":
    main()