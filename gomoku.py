"""Gomoku starter code
You should complete every incomplete function,
and add more functions and variables as needed.

Note that incomplete functions have 'pass' as the first statement:
pass is a Python keyword; it is a statement that does nothing.
This is a placeholder that you should remove once you modify the function.

Author(s): Michael Guerzhoy with tests contributed by Siavash Kazemian.  Last modified: Nov. 1, 2023
"""
# Comment Test
def is_empty(board):
    for i in range(len(board)):
        for j in range(len(board)):
            if board[i][j] != " ":
                return False
    return True
    # iterates through all the board location and if it is not empty returns False
    pass


def is_sq_in_board(board, y, x):
    yvalid = None
    xvalid = None
    if y > 0 and y <= (len(board[0])):
        yvalid = True
    return False
    if x > 0 and x <= (len(board[0])):
        xvalid = True
    return False
    if yvalid and xvalid:
        return True

#### if it moves to the right and starts at y = 0 and x = 2, etc, this might not work because y end is 0 but it can still be open ****CHECK****
#### same thing for the bottom, check
#### it might be fixed with the length * d_x and length * d_y
# Please ccheck this Clem, but I think its fixed
def is_bounded(board, y_end, x_end, length, d_y, d_x):
    # I don't think we need to check to whether the given length is valid 
    # (i.e. within the index of the board) however caan add that later if necessary - easy fix
    if x_end == len(board) - 1 or y_end == len(board) - 1:
        if length == len(board):
            return "CLOSED"
        elif board[y_end - (length * d_y)][x_end - (length * d_x)] == " ":
            return "SEMIOPEN"
        else:
            return "CLOSED"
    # ^ if at right or bottom of borad, then checks if other end of sequnce if opend or closed
    elif x_end - length == -1 or y_end - length == -1:
        if length == len(board):
            return "CLOSED"
        elif board[y_end + d_y][x_end + d_x] == " ":
            return "SEMIOPEN"
        else:
            return "CLOSED"
    # ^ if at left or top of board, then checks if other end if open or closed
    elif board[y_end + d_y][x_end + d_x] != " ":
        if board[y_end - (length * d_y)][x_end - (length * d_x)] == " ":
            return "SEMIOPEN"
        else:
            return "CLOSED"
    elif board[y_end - (length * d_y)][x_end - (length * d_x)] != " ":
        if board[y_end + d_y][x_end + d_x] == " ":
            return "SEMIOPEN"
        else:
            return "CLOSED"
    else:
        return "OPEN"

    # has been tested but could test more thoroughly
    pass

def detect_row(board, col, y_start, x_start, length, d_y, d_x):
    open_seq_count, semi_open_seq_count = 0, 0
    open_seq_num, semi_open_seq_num = 0, 0

    for i in range(len(board)):
        if y_start + ((i + length) * d_y) <= len(board) and x_start + ((i + length) * d_x) <= len(board):
        # ^ makes sure there are no indexing issues
            if is_sequence_complete(board, col, y_start + i * d_y, x_start + i * d_x, length, d_y, d_x):
                if is_bounded(board, y_start + (( i + length- 1) * d_y), x_start + ((i + length - 1) * d_x), length, d_y, d_x) == "OPEN":
                    open_seq_num += 1
                elif is_bounded(board, y_start + (( i + length - 1) * d_y), x_start + ((i + length - 1) * d_x), length, d_y, d_x) == "SEMIOPEN":
                    semi_open_seq_num += 1

    open_seq_count, semi_open_seq_count = open_seq_num, semi_open_seq_num

    return open_seq_count, semi_open_seq_count

def detect_rows(board, col, length):
    ####CHANGE ME
    open_seq_count, semi_open_seq_count = 0, 0
        open_seq_num = 0
    semi_open_seq_num = 0

    for y_start in range(len(board)):
        for x_start in range(len(board)):
            # below is left to right case
            if is_sequence_complete(board, col, y_start, x_start, length, 0, 1):
                if x_start == 0: # if starts at left side of board
                    if x_start + length < len(board): # makes sure doesn't go from one side to other side of board
                        if board[y_start][x_start + length] == " ":
                            semi_open_seq_num += 1

                elif x_start + length == len(board): # if ends at right side of boad
                    if x_start - 1 >= 0:  # ensures its within correct index
                        if board[y_start][x_start - 1] == " ":
                            semi_open_seq_num += 1

                elif board[y_start][x_start - 1] != " ":   # if left side is closed
                    if x_start + length < len(board): # makes sure doesn't go from one side to other side of board
                        if board[y_start][x_start + length] == " ":
                            semi_open_seq_num += 1

                elif board[y_start][x_start + length] != " ":   # if right side is closed
                    if x_start - 1 >= 0:  # ensures its within correct index
                        if board[y_start][x_start - 1] == " ":
                            semi_open_seq_num += 1

                else:   # if all of this is not true then it should be open
                    open_seq_num += 1

    for y_start in range(len(board)):
        for x_start in range(len(board)):
            # below is top to bottom case
            if is_sequence_complete(board, col, y_start, x_start, length, 1, 0):
                if y_start == 0: # if starts at left side of board
                    if y_start + length < len(board): # makes sure doesn't go from one side to other side of board
                        if board[y_start + length][x_start] == " ":
                            semi_open_seq_num += 1

                elif y_start + length == len(board): # if ends at right side of boad
                    if y_start - 1 >= 0:  # ensures its within correct index
                        if board[y_start - 1][x_start] == " ":
                            semi_open_seq_num += 1

                elif board[y_start - 1][x_start] != " ":   # if left side is closed
                    if y_start + length < len(board): # makes sure doesn't go from one side to other side of board
                        if board[y_start + length][x_start] == " ":
                            semi_open_seq_num += 1

                elif board[y_start + length][x_start] != " ":   # if right side is closed
                    if y_start - 1 >= 0:  # ensures its within correct index
                        if board[y_start - 1][x_start] == " ":
                            semi_open_seq_num += 1

                else:   # if all of this is not true then it should be open
                    open_seq_num += 1

    for y_start in range(len(board)):
        for x_start in range(len(board)):
            # below is top left to bottom right (diagonal) case
            if is_sequence_complete(board, col, y_start, x_start, length, 1, 1):
                if y_start == 0 or x_start == 0: # if starts at left side or top of board
                    if y_start + length < len(board) and x_start + length < len(board): # makes sure doesn't go from one side to other side of board
                        if board[y_start + length][x_start + length] == " ":
                            semi_open_seq_num += 1

                elif y_start + length == len(board) or x_start + length == len(board): # if ends at right or bottom of board
                    if y_start - 1 >= 0 and x_start - 1 >= 0:  # ensures its within correct index
                        if board[y_start - 1][x_start - 1] == " ":
                            semi_open_seq_num += 1

                elif board[y_start - 1][x_start - 1] != " ":   # if top left side is closed
                    if y_start + length < len(board) and x_start + length < len(board): # makes sure doesn't go from one side to other side of board
                        if board[y_start + length][x_start + length] == " ":
                            semi_open_seq_num += 1

                elif board[y_start + length][x_start + length] != " ":   # if bottom right side is closed
                    if y_start - 1 >= 0 and x_start - 1 >= 0:  # ensures its within correct index
                        if board[y_start - 1][x_start - 1] == " ":
                            semi_open_seq_num += 1

                else:   # if all of this is not true then it should be open
                    open_seq_num += 1

    for y_start in range(len(board)):
        for x_start in range(len(board)):
            # below is top right to bottom left (diagonal) case
            if is_sequence_complete(board, col, y_start, x_start, length, 1, -1):
                if y_start == 0 or x_start == len(board) - 1: # if starts at right side or top of board
                    if y_start + length < len(board) and x_start - length < len(board): # makes sure doesn't go from one side to other side of board
                        if board[y_start + length][x_start - length] == " ":
                            semi_open_seq_num += 1

                elif y_start + length == len(board) or x_start - length == -1: # if ends at left or bottom of board
                    if y_start - 1 >= 0 and x_start + 1 < len(board):  # ensures its within correct index
                    # CHECK THIS ^^^^ (I'm pretty sure this works though)
                        if board[y_start - 1][x_start + 1] == " ":
                            semi_open_seq_num += 1

                elif board[y_start - 1][x_start + 1] != " ":   # if top right side is closed
                    if y_start + length < len(board) and x_start - length >= 0: # makes sure doesn't go from one side to other side of board
                        if board[y_start + length][x_start - length] == " ":
                            semi_open_seq_num += 1

                elif board[y_start + length][x_start - length] != " ":   # if bottom left side is closed
                    if y_start - 1 >= 0 and x_start + 1 < len(board):  # ensures its within correct index
                        if board[y_start - 1][x_start + 1] == " ":
                            semi_open_seq_num += 1

                else:   # if all of this is not true then it should be open 
                    open_seq_num += 1

    open_seq_count, semi_open_seq_count = open_seq_num, semi_open_seq_num

    return open_seq_count, semi_open_seq_count

def search_max(board):
    #Logic: itererate through entire board,
    #       check whether square is empty
    #       simulate placing a black piece there and chack the score(),
    #       save the result in a list that is the size of the entire board (i.e. the board's length squared)
    #       Once it has ran through entire board, seaches the saved list for the max value,
    #       returns the (y, x) value of that location in the list
    scores_at_each_location = []
    for i in range(len(board)**2):
        scores_at_each_location.append(-1000000)

    for i in range(len(board)):
        for j in range(len(board)):
            if board[i][j] == " ":
                board[i][j] = "b"
                the_score_here = score(board)
                scores_at_each_location[i * len(board) + j] = the_score_here
                board[i][j] = " "

    max_val = max(scores_at_each_location)
    ind = scores_at_each_location.index(max_val)
    move_y = ind // len(board)
    move_x = ind % len(board)

    return move_y, move_x

    max_val = max(scores_at_each_location)
    ind = scores_at_each_location.index(max_val)
    move_y = ind // len(board)
    move_x = ind % len(board)

    return move_y, move_x

def score(board):
    MAX_SCORE = 100000

    open_b = {}
    semi_open_b = {}
    open_w = {}
    semi_open_w = {}

    for i in range(2, 6):
        open_b[i], semi_open_b[i] = detect_rows(board, "b", i)
        open_w[i], semi_open_w[i] = detect_rows(board, "w", i)


    if open_b[5] >= 1 or semi_open_b[5] >= 1:
        return MAX_SCORE

    elif open_w[5] >= 1 or semi_open_w[5] >= 1:
        return -MAX_SCORE

    return (-10000 * (open_w[4] + semi_open_w[4])+
            500  * open_b[4]                     +
            50   * semi_open_b[4]                +
            -100  * open_w[3]                    +
            -30   * semi_open_w[3]               +
            50   * open_b[3]                     +
            10   * semi_open_b[3]                +
            open_b[2] + semi_open_b[2] - open_w[2] - semi_open_w[2])


def is_sequence_complete(board, col, y_start, x_start, length, d_y, d_x):
    # check if sequence length is alloweed in board
    if (length * d_x) + x_start <= len(board) and (length * d_y) + y_start <= len(board):
        pass
    else:
        return False

    # left to right
    if d_y == 0 and d_x == 1:
        # check if there is a stone of color col before or after the sequence
        if x_start > 0:
            if board[y_start][x_start - 1] == col:
                return False

        if x_start + length < len(board):
            if board[y_start][x_start + length] == col: #### CHECK THIS!!!!!!!!####
                return False

    # top to bottom
    elif d_y == 1 and d_x == 0:
        # check if there is a stone of color col before or after the sequence
        if y_start > 0:
            if board[y_start - 1][x_start] == col:
                return False

        if y_start + length < len(board):
            if board[y_start + length][x_start] == col:
                return False

    # top left to bottom right
    elif d_y == 1 and d_x == 1:
        # check if there is a stone of color col before or after the sequence
        if y_start > 0 and x_start > 0:
            if board[y_start - 1][x_start - 1] == col:
                return False

        if y_start + length < len(board) and x_start + length < len(board):
            if board[y_start + length][x_start + length] == col:
                return False

    # top right to bottom left
    elif d_y == 1 and d_x == -1:
        # check if there is a stone of color col before or after the sequence
        if y_start > 0 and x_start + 1 < len(board):
            if board[y_start - 1][x_start + 1] == col:
                return False

        if y_start + length < len(board) and x_start - length >= 0:
            if board[y_start + length][x_start - length] == col:
                return False

    # check if the stones follow the sequence
    for i in range(length):
        if board[y_start][x_start] == col:
            y_start += d_y
            x_start += d_x
        else:
            return False
    return True

def is_win(board):
    for k in range(2):
        for i in range(len(board)):
            for j in range(len(board)): # runs through entire board
                if k == 0:
                    col = "b"
                else:
                    col = "w"    # makes sure both white and black pieces get checked
                if is_sequence_complete(board, col, i, j, 5, 0, 1) and col == "b":
                    return "Black won"
                elif is_sequence_complete(board, col, i, j, 5, 0, 1) and col == "w":
                    return "White won"
    for k in range(2):
        for i in range(len(board)): # same thing as ^ but running through d_y = 1 and d_x = 0
            for j in range(len(board)):
                if k == 0:
                    col = "b"
                else:
                    col = "w"
                if is_sequence_complete(board, col, i, j, 5, 1, 0) and col == "b":
                    return "Black won"
                elif is_sequence_complete(board, col, i, j, 5, 1, 0) and col == "w":
                    return "White won"
    for k in range(2):
        for i in range(len(board)): # same thing as ^ but running through d_y = 1 and d_x = 1
            for j in range(len(board)):
                if k == 0:
                    col = "b"
                else:
                    col = "w"
                if is_sequence_complete(board, col, i, j, 5, 1, 1) and col == "b":
                    return "Black won"
                elif is_sequence_complete(board, col, i, j, 5, 1, 1) and col == "w":
                    return "White won"
    for k in range(2):
        for i in range(len(board)): # same thing as ^ but running through d_y = 1 and d_x = -1
            for j in range(len(board)):
                if k == 0:
                    col = "b"
                else:
                    col = "w"
                if is_sequence_complete(board, col, i, j, 5, 1, -1) and col == "b":
                    return "Black won"
                elif is_sequence_complete(board, col, i, j, 5, 1, -1) and col == "w":
                    return "White won"

    for i in range(len(board)): # runs through board to check if its full
        for j in range(len(board)):
            if board[i][j] == " ":
                return "Continue playing"

    return "Draw"
    pass


def print_board(board):

    s = "*"
    for i in range(len(board[0])-1):
        s += str(i%10) + "|"
    s += str((len(board[0])-1)%10)
    s += "*\n"

    for i in range(len(board)):
        s += str(i%10)
        for j in range(len(board[0])-1):
            s += str(board[i][j]) + "|"
        s += str(board[i][len(board[0])-1])

        s += "*\n"
    s += (len(board[0])*2 + 1)*"*"

    print(s)


def make_empty_board(sz):
    board = []
    for i in range(sz):
        board.append([" "]*sz)
    return board



def analysis(board):
    for c, full_name in [["b", "Black"], ["w", "White"]]:
        print("%s stones" % (full_name))
        for i in range(2, 6):
            open, semi_open = detect_rows(board, c, i);
            print("Open rows of length %d: %d" % (i, open))
            print("Semi-open rows of length %d: %d" % (i, semi_open))






def play_gomoku(board_size):
    board = make_empty_board(board_size)
    board_height = len(board)
    board_width = len(board[0])

    while True:
        print_board(board)
        if is_empty(board):
            move_y = board_height // 2
            move_x = board_width // 2
        else:
            move_y, move_x = search_max(board)

        print("Computer move: (%d, %d)" % (move_y, move_x))
        board[move_y][move_x] = "b"
        print_board(board)
        analysis(board)

        game_res = is_win(board)
        if game_res in ["White won", "Black won", "Draw"]:
            return game_res





        print("Your move:")
        move_y = int(input("y coord: "))
        move_x = int(input("x coord: "))
        board[move_y][move_x] = "w"
        print_board(board)
        analysis(board)

        game_res = is_win(board)
        if game_res in ["White won", "Black won", "Draw"]:
            return game_res



def put_seq_on_board(board, y, x, d_y, d_x, length, col):
    for i in range(length):
        board[y][x] = col
        y += d_y
        x += d_x


def test_is_empty():
    board  = make_empty_board(8)
    if is_empty(board):
        print("TEST CASE for is_empty PASSED")
    else:
        print("TEST CASE for is_empty FAILED")

def test_is_bounded():
    board = make_empty_board(8)
    x = 5; y = 1; d_x = 0; d_y = 1; length = 3
    put_seq_on_board(board, y, x, d_y, d_x, length, "w")
    print_board(board)

    y_end = 3
    x_end = 5

    if is_bounded(board, y_end, x_end, length, d_y, d_x) == 'OPEN':
        print("TEST CASE for is_bounded PASSED")
    else:
        print("TEST CASE for is_bounded FAILED")


def test_detect_row():
    board = make_empty_board(8)
    x = 5; y = 1; d_x = 0; d_y = 1; length = 3
    put_seq_on_board(board, y, x, d_y, d_x, length, "w")
    print_board(board)
    if detect_row(board, "w", 0,x,length,d_y,d_x) == (1,0):
        print("TEST CASE for detect_row PASSED")
    else:
        print("TEST CASE for detect_row FAILED")

def test_detect_rows():
    board = make_empty_board(8)
    x = 5; y = 1; d_x = 0; d_y = 1; length = 3; col = 'w'
    put_seq_on_board(board, y, x, d_y, d_x, length, "w")
    print_board(board)
    if detect_rows(board, col,length) == (1,0):
        print("TEST CASE for detect_rows PASSED")
    else:
        print("TEST CASE for detect_rows FAILED")

def test_search_max():
    board = make_empty_board(8)
    x = 5; y = 0; d_x = 0; d_y = 1; length = 4; col = 'w'
    put_seq_on_board(board, y, x, d_y, d_x, length, col)
    x = 6; y = 0; d_x = 0; d_y = 1; length = 4; col = 'b'
    put_seq_on_board(board, y, x, d_y, d_x, length, col)
    print_board(board)
    if search_max(board) == (4,6):
        print("TEST CASE for search_max PASSED")
    else:
        print("TEST CASE for search_max FAILED")

def easy_testset_for_main_functions():
    test_is_empty()
    test_is_bounded()
    test_detect_row()
    test_detect_rows()
    test_search_max()

def some_tests():
    board = make_empty_board(8)

    board[0][5] = "w"
    board[0][6] = "b"
    y = 5; x = 2; d_x = 0; d_y = 1; length = 3
    put_seq_on_board(board, y, x, d_y, d_x, length, "w")
    print_board(board)
    analysis(board)

    # Expected output:
    #       *0|1|2|3|4|5|6|7*
    #       0 | | | | |w|b| *
    #       1 | | | | | | | *
    #       2 | | | | | | | *
    #       3 | | | | | | | *
    #       4 | | | | | | | *
    #       5 | |w| | | | | *
    #       6 | |w| | | | | *
    #       7 | |w| | | | | *
    #       *****************
    #       Black stones:
    #       Open rows of length 2: 0
    #       Semi-open rows of length 2: 0
    #       Open rows of length 3: 0
    #       Semi-open rows of length 3: 0
    #       Open rows of length 4: 0
    #       Semi-open rows of length 4: 0
    #       Open rows of length 5: 0
    #       Semi-open rows of length 5: 0
    #       White stones:
    #       Open rows of length 2: 0
    #       Semi-open rows of length 2: 0
    #       Open rows of length 3: 0
    #       Semi-open rows of length 3: 1
    #       Open rows of length 4: 0
    #       Semi-open rows of length 4: 0
    #       Open rows of length 5: 0
    #       Semi-open rows of length 5: 0

    y = 3; x = 5; d_x = -1; d_y = 1; length = 2

    put_seq_on_board(board, y, x, d_y, d_x, length, "b")
    print_board(board)
    analysis(board)

    # Expected output:
    #        *0|1|2|3|4|5|6|7*
    #        0 | | | | |w|b| *
    #        1 | | | | | | | *
    #        2 | | | | | | | *
    #        3 | | | | |b| | *
    #        4 | | | |b| | | *
    #        5 | |w| | | | | *
    #        6 | |w| | | | | *
    #        7 | |w| | | | | *
    #        *****************
    #
    #         Black stones:
    #         Open rows of length 2: 1
    #         Semi-open rows of length 2: 0
    #         Open rows of length 3: 0
    #         Semi-open rows of length 3: 0
    #         Open rows of length 4: 0
    #         Semi-open rows of length 4: 0
    #         Open rows of length 5: 0
    #         Semi-open rows of length 5: 0
    #         White stones:
    #         Open rows of length 2: 0
    #         Semi-open rows of length 2: 0
    #         Open rows of length 3: 0
    #         Semi-open rows of length 3: 1
    #         Open rows of length 4: 0
    #         Semi-open rows of length 4: 0
    #         Open rows of length 5: 0
    #         Semi-open rows of length 5: 0
    #

    y = 5; x = 3; d_x = -1; d_y = 1; length = 1
    put_seq_on_board(board, y, x, d_y, d_x, length, "b");
    print_board(board);
    analysis(board);

    #        Expected output:
    #           *0|1|2|3|4|5|6|7*
    #           0 | | | | |w|b| *
    #           1 | | | | | | | *
    #           2 | | | | | | | *
    #           3 | | | | |b| | *
    #           4 | | | |b| | | *
    #           5 | |w|b| | | | *
    #           6 | |w| | | | | *
    #           7 | |w| | | | | *
    #           *****************
    #
    #
    #        Black stones:
    #        Open rows of length 2: 0
    #        Semi-open rows of length 2: 0
    #        Open rows of length 3: 0
    #        Semi-open rows of length 3: 1
    #        Open rows of length 4: 0
    #        Semi-open rows of length 4: 0
    #        Open rows of length 5: 0
    #        Semi-open rows of length 5: 0
    #        White stones:
    #        Open rows of length 2: 0
    #        Semi-open rows of length 2: 0
    #        Open rows of length 3: 0
    #        Semi-open rows of length 3: 1
    #        Open rows of length 4: 0
    #        Semi-open rows of length 4: 0
    #        Open rows of length 5: 0
    #        Semi-open rows of length 5: 0




if __name__ == '__main__':
    play_gomoku(8)
