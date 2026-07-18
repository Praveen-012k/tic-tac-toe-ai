import random


def play_game():
    ascii_art = """                                                       
  *   )            *   )              *   )           
` )  /( (        ` )  /(    )       ` )  /(       (   
 ( )(_)))\   (    ( )(_))( /(   (    ( )(_))(    ))\  
(_(_())((_)  )\  (_(_()) )(_))  )\  (_(_()) )\  /((_) 
|_   _| (_) ((_) |_   _|((_)_  ((_) |_   _|((_)(_))   
  | |   | |/ _|    | |  / _` |/ _|    | | / _ \/ -_)  
  |_|   |_|\__|    |_|  \__,_|\__|    |_| \___/\___|  

                                                      """

    print(ascii_art)

    board = [" ", " ", " ", " ", " ", " ", " ", " ", " "]
    current_player = "X"

    def board_display(spaces):
        print(f"|--------------|\n|  {spaces[0]} | {spaces[1]} | {spaces[2]}   |\n|--------------|")
        print(f"|  {spaces[3]} | {spaces[4]} | {spaces[5]}   |\n|--------------|")
        print(f"|  {spaces[6]} | {spaces[7]} | {spaces[8]}   |\n|--------------|")

    def switch_player(current_player):
        if current_player == "X":
            return "O"
        else:
            return "X"

    def win_checker(board):
        winning_combinations = [[0, 1, 2], [3, 4, 5], [6, 7, 8], [0, 3, 6], [1, 4, 7], [2, 5, 8], [0, 4, 8], [2, 4, 6]]
        for com in winning_combinations:
            if board[com[0]] == board[com[1]] == board[com[2]] != " ":
                return True
        return False


    while True:
        board_display(board)

        while True:
            random_place = random.randint(0, 8)

            if current_player == "X":
                try:
                    print("You chose ")
                    ask_player = int(input("Choose a square (1-9) ")) - 1
                except ValueError:
                    print("Please enter correct value")
                    continue

                if ask_player > 8 or ask_player < 0:
                    print("Please select Valid input (1-9) ")
                elif board[ask_player] != " ":
                    print("That square is already taken")
                else:
                    break

            else:
                print("AI chose")
                winning_place = None
                opponent = switch_player(current_player)
                for index, value in enumerate(board):
                    if value == " ":
                        board[index] = current_player
                        if win_checker(board):
                            winning_place = index
                            board[winning_place] = " "
                            break
                        elif not win_checker(board):
                            board[index] = " "

                block_place = None
                for index ,value in enumerate(board):
                    if value == " ":
                        board[index] = opponent
                        if win_checker(board):
                            block_place = index
                            board[block_place] = " "
                            break
                        elif not win_checker(board):
                            board[index] = " "

                if winning_place is not None:
                    ask_player = winning_place
                    break

                elif block_place is not  None:
                    ask_player = block_place
                    break

                elif board[random_place] != " ":
                    pass

                elif board[random_place] == " ":
                    ask_player = random_place
                    break

        board[ask_player] = current_player

        if " " not in board and not win_checker(board):
            board_display(board)
            print("Draw")
            break

        elif win_checker(board):
            board_display(board)
            print(f"{current_player} wins")
            break

        current_player = switch_player(current_player)


is_game = True
while is_game:
    play_game()
    while True:
        ask_player_again = input("Play again?(Y or N) ").upper()

        if ask_player_again == "N":
            print("Thank you")
            is_game = False
            break
        elif ask_player_again == "Y":
            break
        else:
            print("please enter Y or N")