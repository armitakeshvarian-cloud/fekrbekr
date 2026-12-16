"""armita keshvarian, 404131123,connect4"""


ROWS = 6 # تعداد سطرها
COLS = 7 # تعداد ستون‌ها


def create_board():
    # ساخت صفحه‌ی خالی (لیست دوبعدی 6 در 7)
    board = []
    for i in range(ROWS):
        row = []
        for j in range(COLS):
            row.append(" ")
        board.append(row)
    return board


def print_board(board):
    # چاپ شماره‌ی ستون‌ها و صفحه
    print()
    print(" 0 1 2 3 4 5 6")
    for row in board:
        line = "|"
        for cell in row:
            line = line + " " + cell + " |"
        print(line)
    print("+---+---+---+---+---+---+---+")
    print()


def get_column(board, name):
    # گرفتن شماره‌ی ستون تا زمانی که ورودی درست باشد
    while True:
        text = input(name + ", enter a column number (0-6): ")

        # اگر عدد نباشد برنامه متوقف نمی‌شود
        try:
            col = int(text)
        except ValueError:
            print("Invalid input! Please enter a number.")
            continue

        # بررسی بازه
        if col < 0 or col > 6:
            print("The number must be between 0 and 6.")
            continue

        # اگر بالاترین خانه پر باشد یعنی ستون پر است
        if board[0][col] != " ":
            print("This column is full. Choose another column.")
            continue

        return col


def drop_piece(board, col, piece):
    # از پایین به بالا می‌رویم و مهره را در اولین خانه‌ی خالی می‌گذاریم
    for row in range(5, -1, -1):
        if board[row][col] == " ":
            board[row][col] = piece
            return


def check_win(board, piece):
    # بررسی افقی
    for r in range(6):
        for c in range(4):
            if (board[r][c] == piece and board[r][c + 1] == piece and
                    board[r][c + 2] == piece and board[r][c + 3] == piece):
                return True

    # بررسی عمودی
    for r in range(3):
        for c in range(7):
            if (board[r][c] == piece and board[r + 1][c] == piece and
                    board[r + 2][c] == piece and board[r + 3][c] == piece):
                return True

    # بررسی مورب (از بالا چپ به پایین راست)
    for r in range(3):
        for c in range(4):
            if (board[r][c] == piece and board[r + 1][c + 1] == piece and
                    board[r + 2][c + 2] == piece and board[r + 3][c + 3] == piece):
                return True

    # بررسی مورب (از پایین چپ به بالا راست)
    for r in range(3, 6):
        for c in range(4):
            if (board[r][c] == piece and board[r - 1][c + 1] == piece and
                    board[r - 2][c + 2] == piece and board[r - 3][c + 3] == piece):
                return True

    return False


def is_full(board):
    # اگر ردیف بالا پر باشد کل صفحه پر است
    for c in range(7):
        if board[0][c] == " ":
            return False
    return True


def main():
    # گرفتن نام بازیکنان
    name1 = input("Player 1 name (X): ")
    name2 = input("Player 2 name (O): ")

    board = create_board()
    current_name = name1
    current_piece = "X"

    while True:
        print_board(board)
        print("Turn: " + current_name + " (" + current_piece + ")")

        col = get_column(board, current_name)
        drop_piece(board, col, current_piece)

        # بعد از هر حرکت برد یا مساوی را بررسی می‌کنیم
        if check_win(board, current_piece):
            print_board(board)
            print("Congratulations! " + current_name + " wins!")
            break

        if is_full(board):
            print_board(board)
            print("The board is full. It's a draw!")
            break

        # عوض کردن نوبت
        if current_piece == "X":
            current_name = name2
            current_piece = "O"
        else:
            current_name = name1
            current_piece = "X"


main()