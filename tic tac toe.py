board = [" " for _ in range(9)]

def display_board():
    print(f"{board[0]} | {board[1]} | {board[2]}")
    print("--+---+--")
    print(f"{board[3]} | {board[4]} | {board[5]}")
    print("--+---+--")
    print(f"{board[6]} | {board[7]} | {board[8]}")

def player_move(p):
    while True:
        move = input(f"Player {p}, enter a position (1-9): ")
        if move.isdigit():
            move = int(move) - 1
            if 0 <= move <= 8:
                if board[move] == " ":
                    board[move] = p
                    break
                else:
                    print("Position already taken. Try again.")
            else:
                print("Invalid position. Choose 1-9.")
        else:
            print("Please enter a number.")

def check_win(p):
    win_c=[[0,1,2],[3,4,5],[6,7,8],[0,3,6],[1,4,7],[2,5,8],[0,4,8],[2,4,6]]
    for condn in win_c:
        if all(board[i]==p for i in condn):
            return True
    return False

def check_draw():
    return " " not in board
check_draw()
def tic_tac_toe():
    c_p="X"
    while True:
        display_board()
        player_move(c_p)
        if check_win(c_p):
            display_board()
            print(f"Player{c_p} wins!")
            break 
        if check_draw():
            display_board()
            print("its a draw!")
            break
        if c_p=="X":
            c_p="O"
        else:
            c_p="X"
tic_tac_toe()
            
