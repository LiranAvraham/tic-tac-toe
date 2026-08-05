from folder_of_models.global_vals import board
from folder_of_models.global_vals import users_info

# board = [
#     [0, 0, 0],
#     [0, 0, 0],
#     [0, 0, 0],
# ]
#                       users_info(player num: 'X/O')
def place_on_board(pos_y, pos_x, player_num):
    board[pos_y][pos_x] = users_info[player_num]

# note: when checking board places check if its equal to X and O

