# Run Command: py -3.12 board.py

import arcade

# Set Rows and Columns
ROW_COUNT = 3
COLUMN_COUNT = 3

# Set the Width and Height of each grid location
WIDTH = 150
HEIGHT = 150

# Set margins
MARGINS = 5

# Math to figure out board dimensions
BOARD_WIDTH = (WIDTH + MARGINS) * COLUMN_COUNT + MARGINS
BOARD_HEIGHT = (HEIGHT + MARGINS) * ROW_COUNT + MARGINS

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

        #create a variable that stores if the game is over and a variable that stores the winner
        self.game_over = False
        self.winner = None

        #Load in-game sounds
        self.place_piece_sound = arcade.load_sound("sounds/click4.ogg")
        self.win_sound = arcade.load_sound("sounds/win.mp3")

        #Load custom fonts
        arcade.load_font("fonts/Qilka-Bold copy.otf")

        #Board is not full initially
        self.board_full = False

        # Create a two-dimensional array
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

    # testing for on_mouse_press() (Checks where the mouse is clicked)
    # (prints the coordinates to the console.)
    def on_mouse_press(self, x, y, button, modifiers):
        #play click sound when a piece is placed
        arcade.play_sound(self.place_piece_sound)

        if (x >= 170 and x <= 316 and y >= 347 and y <= 489):
            print("Clicked at: Top Left")
        elif (x >= 326 and x <= 472 and y >= 346 and y <= 487):
            print("Clicked at: Top Middle")
        elif (x >= 476 and x <= 622 and y >= 346 and y <= 487):
            print("Clicked at: Top Right")
        elif (x >= 170 and x <= 316 and y >= 197 and y <= 339):
            print("Clicked at: Middle Left")
        elif (x >= 326 and x <= 472 and y >= 196 and y <= 337):
            print("Clicked at: Middle Middle")
        elif (x >= 476 and x <= 622 and y >= 196 and y <= 337):
            print("Clicked at: Middle Right")
        elif (x >= 170 and x <= 316 and y >= 39 and y <= 189):
            print("Clicked at: Bottom Left")
        elif (x >= 326 and x <= 472 and y >= 39 and y <= 189):
            print("Clicked at: Bottom Middle")
        elif (x >= 476 and x <= 622 and y >= 39 and y <= 189):
            print("Clicked at: Bottom Right")


        #Change the x/y coordinates to grid coordinates
        # calculate for offset
        board_x = x - 165
        board_y = y - 25
        board_column = int(board_x // (WIDTH + MARGINS))
        board_row = int(board_y // (HEIGHT + MARGINS))
            
        print(f"Clicked at: x = {x}, y = {y}. Grid Coordinates: ({board_column}, {board_row})")

        # Make sure we are on the board
        if board_row < ROW_COUNT and board_column < COLUMN_COUNT:
            print("Before Check")
            #prevent further moves after Game Over
            if not self.game_over:
                print("Inside game over check")
                # Update board variable in memory
                if self.grid[board_row][board_column] == 0:
                    self.grid[board_row][board_column] = self.current_player

                    # win detection (Checks if all three squares in a row or column have the same value in memory and if the squares are not empty)
                    # for Right Column
                    if self.grid[0][2] == self.grid[1][2] and self.grid[1][2] == self.grid[2][2] and self.grid[0][2] != 0:
                        print(self.grid)
                        print(f"{self.current_player} wins!")
                        #Play a win sound effect
                        arcade.play_sound(self.win_sound)
                        self.game_over = True
                        self.winner = self.current_player
                    #For Middle Column
                    if self.grid[0][1] == self.grid[1][1] and self.grid[1][1] == self.grid[2][1] and self.grid[0][1] != 0:
                                    print(self.grid)
                                    print(f"{self.current_player} wins!")
                                    #Play a win sound effect
                                    arcade.play_sound(self.win_sound)
                                    self.game_over = True
                                    self.winner = self.current_player
                    #For Left Column
                    if self.grid[0][0] == self.grid[1][0] and self.grid[1][0] == self.grid[2][0] and self.grid[0][0] != 0:
                                    print(self.grid)
                                    print(f"{self.current_player} wins!")
                                    #Play a win sound effect
                                    arcade.play_sound(self.win_sound)
                                    self.game_over = True
                                    self.winner = self.current_player
                    #For Top Row
                    if self.grid[0][0] == self.grid[0][1] and self.grid[0][1] == self.grid[0][2] and self.grid[0][0] != 0:
                                                    print(self.grid)
                                                    print(f"{self.current_player} wins!")
                                                    #Play a win sound effect
                                                    arcade.play_sound(self.win_sound)
                                                    self.game_over = True
                                                    self.winner = self.current_player
                    #For Middle Row
                    if self.grid[1][0] == self.grid[1][1] and self.grid[1][1] == self.grid[1][2] and self.grid[1][0] != 0:
                                                    print(self.grid)
                                                    print(f"{self.current_player} wins!")
                                                    #Play a win sound effect
                                                    arcade.play_sound(self.win_sound)
                                                    self.game_over = True
                                                    self.winner = self.current_player
                    #For Bottom Row
                    if self.grid[2][0] == self.grid[2][1] and self.grid[2][1] == self.grid[2][2] and self.grid[2][0] != 0:
                                                    print(self.grid)
                                                    print(f"{self.current_player} wins!")
                                                    #Play a win sound effect
                                                    arcade.play_sound(self.win_sound)
                                                    self.game_over = True
                                                    self.winner = self.current_player
                    #For Top Left to Bottom Right Diagonal
                    if self.grid[0][0] == self.grid[1][1] and self.grid[1][1] == self.grid[2][2] and self.grid[0][0] != 0:
                                                                    print(self.grid)
                                                                    print(f"{self.current_player} wins!")
                                                                    #Play a win sound effect
                                                                    arcade.play_sound(self.win_sound)
                                                                    self.game_over = True
                                                                    self.winner = self.current_player
                    #For Bottom Left to Top Right Diagonal
                    if self.grid[2][0] == self.grid[1][1] and self.grid[1][1] == self.grid[0][2] and self.grid[2][0] != 0:
                                                                    print(self.grid)
                                                                    print(f"{self.current_player} wins!")
                                                                    #Play a win sound effect
                                                                    arcade.play_sound(self.win_sound)
                                                                    self.game_over = True
                                                                    self.winner = self.current_player


                    # code that switches player's turns
                    if self.current_player == 1:
                        self.current_player = 2
                    else:
                        self.current_player = 1

            #Tie Detection ( Loops thorough all squares on the board checking if any have a zero in memory, if a square has a zero then the board is not full)
            self.board_full = True  #assume board is full initially
            print(self.board_full)          
            for row in range(ROW_COUNT):
                    for column in range(COLUMN_COUNT):
                        if self.grid[row][column] == 0:
                            self.board_full = False
            print(self.board_full)

        

        print(self.grid)
        print(f"Current Player: {self.current_player}")

    #Restart the game when 'R' is pressed (Clear the grid, set current player back to 'O', set game over to false, have no winner, and the board is not full)
    def on_key_press(self, symbol, modifiers):
            if symbol == arcade.key.R:
                    print("'R' Key is pressed")
                    print(self.grid)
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

        

    def on_draw(self):

        #Variables for Game Over message box
        message_x = WINDOW_WIDTH / 2
        message_y = WINDOW_HEIGHT / 2
        message_width = 300
        message_height = 150

        # Clear the screen
        self.clear()

        #Checks player logic and assignes appropriate variable
        if self.current_player == 1:
                current_player_display = "O"
        else: 
                current_player_display = "X"

        if self.winner == 1:
                winner_display = "O"
        else: 
                winner_display = "X"

        # Draw title
        arcade.draw_text("Tic-Tac-Toe", 290, 550, arcade.color.WHITE, 40, font_name="Qilka")

        #Draw Turn Display
        arcade.draw_text(f"Current Turn: {current_player_display}", 305, 500, arcade.color.WHITE, 25, font_name="Qilka")


        # Draw the grid
        for row in range(ROW_COUNT):
            for column in range(COLUMN_COUNT):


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

        #Draw a message box for when someone wins
        if self.game_over:
                arcade.draw_rect_filled(arcade.rect.XYWH(message_x, message_y, message_width, message_height), arcade.color.WHITE)
                arcade.draw_rect_outline(arcade.rect.XYWH(message_x, message_y, message_width, message_height), arcade.color.CATALINA_BLUE, 5)
                arcade.draw_text(f"Player {winner_display} Wins!", message_x - 130, message_y, arcade.color.BLACK, 35, font_name="Qilka")
                arcade.draw_text(f"Press 'R' to Try Again", message_x - 120, message_y - 50, arcade.color.BLACK, 20, font_name="Qilka")

                # arcade.draw_circle_filled(WINDOW_WIDTH / 2, WINDOW_HEIGHT / 2, 5, arcade.color.RED)

        #Draw a message box for when there is a tie ( checks if winner = None and if the board is full.)
        if self.winner == None and self.board_full:
            arcade.draw_rect_filled(arcade.rect.XYWH(message_x, message_y, message_width, message_height), arcade.color.WHITE)
            arcade.draw_rect_outline(arcade.rect.XYWH(message_x, message_y, message_width, message_height), arcade.color.CATALINA_BLUE, 5)
            arcade.draw_text(f"It's a Tie! :0", message_x - 130, message_y, arcade.color.BLACK, 35, font_name="Qilka")
            arcade.draw_text(f"Press 'R' to Try Again", message_x - 120, message_y - 50, arcade.color.BLACK, 20, font_name="Qilka")
                
                

        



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