def print_board(board):
    print("\n")
    for row in board:
        print(" | ".join(row))
        print("-" * 5)
    print("\n")

def check_winner(board):
    # Проверка горизонтальных линий
    for row in board:
        if row[0] == row[1] == row[2] != " ":
            return row[0]

    # Проверка вертикальных линий
    for col in range(3):
        if board[0][col] == board[1][col] == board[2][col] != " ":
            return board[0][col]

    # Проверка диагоналей
    if board[0][0] == board[1][1] == board[2][2] != " ":
        return board[0][0]

    if board[0][2] == board[1][1] == board[2][0] != " ":
        return board[0][2]

    # Проверка на ничью
    for row in board:
        if " " in row:
            return None
    return "Ничья"

def is_valid_move(board, row, col):
    """Функция для проверки корректности ввода пользователем."""
    if row < 0 or row >= 3 or col < 0 or col >= 3:
        return False
    if board[row][col] != " ":
        return False
    return True

def main():
    """Главная функция для запуска игры."""
    board = [[" " for _ in range(3)] for _ in range(3)]
    current_player = "X"

    while True:
        print_board(board)
        print(f"Игрок {current_player}, введите координаты (строка и столбец от 0 до 2): ")

        try:
            row, col = map(int, input("Введите строку и столбец через пробел: ").split())
        except ValueError:
            print("Некорректный ввод! Пожалуйста, введите два числа.")
            continue

        if is_valid_move(board, row, col):
            board[row][col] = current_player
            winner = check_winner(board)
            if winner:
                print_board(board)
                if winner == "Ничья":
                    print("Игра завершилась ничьей!")
                else:
                    print(f"Игрок {winner} выиграл!")
                break
            current_player = "O" if current_player == "X" else "X"
        else:
            print("Некорректный ход! Попробуйте снова.")

if __name__ == "__main__":
    main()