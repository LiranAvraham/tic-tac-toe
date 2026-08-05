from folder_of_models.global_vals import board
from folder_of_models.global_vals import users_info


def print_board(board):
    for row in board:
        print("[", end="")
        for col in row:
            if board[col] == 0:
                print("☐", end=" ")
            else:
                print(col, end=" ")
        print("]", end="")
        print()
print_board(board)