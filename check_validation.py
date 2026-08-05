def check_valid_input(matrix, pos1, po2):
    if po1 > len(matrix) or po2 > len(matrix):
        return False

    if type(po1) != int or type(po2) != int:
        return False

    for i in range(len(matrix)):
        for j in range(len(matrix[i])):
            if matrix[i][j] != 0:
                return False

    return True


def check_winner(matrix, pos1,pos2):
    secondary_diagonal = []

    # בדיקת מנצח
    for i in range(len(matrix)):
        row = matrix[i]
        secondary_diagonal.append(matrix[i][i])
        # [1, 1, 1, 1] -> True
        # [1, 1, 1 ............................................] -. False
        if all(row):
            return True
        elif all(secondary_diagonal):
            r eturn True

        first_diagonal = []

        for j in range(len(matrix[i])):
               first_diagonal.append(matrix[i][len(matrix[i]) - 1 - j])