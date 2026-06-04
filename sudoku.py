import random
import os

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def print_board(board):
    print("\n    1 2 3   4 5 6   7 8 9")
    print("  " + "-" * 25)
    for i in range(9):
        if i == 3 or i == 6:
            print("  " + "-" * 25)
        row_display = f"{i+1} |"
        for j in range(9):
            if j == 3 or j == 6:
                row_display += "|"
            val = board[i][j]
            row_display += f" {val if val != 0 else '.'}"
        row_display += " |"
        print(row_display)
    print("  " + "-" * 25)

def is_valid_move(board, row, col, num):
    for j in range(9):
        if board[row][j] == num:
            return False
    for i in range(9):
        if board[i][col] == num:
            return False
    box_row, box_col = (row // 3) * 3, (col // 3) * 3
    for i in range(box_row, box_row + 3):
        for j in range(box_col, box_col + 3):
            if board[i][j] == num:
                return False
    return True

def solve_board(board):
    for i in range(9):
        for j in range(9):
            if board[i][j] == 0:
                for num in range(1, 10):
                    if is_valid_move(board, i, j, num):
                        board[i][j] = num
                        if solve_board(board):
                            return True
                        board[i][j] = 0
                return False
    return True

def generate_full_board():
    board = [[0]*9 for _ in range(9)]
    for i in range(0, 9, 3):
        nums = list(range(1, 10))
        random.shuffle(nums)
        for r in range(3):
            for c in range(3):
                board[i+r][i+c] = nums[r*3 + c]
    solve_board(board)
    return board

def remove_cells(board, difficulty):
    full_board = [row[:] for row in board]
    if difficulty == 1:
        cells_to_remove = 40
    elif difficulty == 2:
        cells_to_remove = 55
    else:
        cells_to_remove = 65
    
    positions = [(i, j) for i in range(9) for j in range(9)]
    random.shuffle(positions)
    for i, j in positions[:cells_to_remove]:
        board[i][j] = 0
    return full_board

def play():
    while True:
        clear_screen()
        print("=" * 40)
        print("           СУДОКУ")
        print("=" * 40)
        print("\nВыберите сложность:")
        print("1 - Лёгкий")
        print("2 - Средний")
        print("3 - Сложный")
        print("0 - Выход")
        
        try:
            diff = int(input("\nВаш выбор: "))
            if diff == 0:
                print("До свидания!")
                break
            if diff not in [1, 2, 3]:
                print("Выберите 1, 2 или 3")
                input("Нажмите Enter...")
                continue
        except:
            print("Некорректный ввод")
            input("Нажмите Enter...")
            continue
        
        full_solution = generate_full_board()
        game_board = [row[:] for row in full_solution]
        solution = [row[:] for row in full_solution]
        remove_cells(game_board, diff)
        original = [row[:] for row in game_board]
        
        while True:
            clear_screen()
            print_board(game_board)
            print("\nКоманды: цифра (1-9), 0 - стереть, q - новая игра, s - сдаться")
            move = input("Введите строку, столбец и цифру (например: 1 2 5): ").strip()
            
            if move.lower() == 'q':
                break
            if move.lower() == 's':
                clear_screen()
                print_board(solution)
                print("\nВот правильное решение.")
                input("Нажмите Enter для нового раунда...")
                break
            
            try:
                parts = move.split()
                if len(parts) != 3:
                    print("Нужно три числа: строка столбец цифра")
                    input("Enter...")
                    continue
                row, col, num = int(parts[0])-1, int(parts[1])-1, int(parts[2])
                if row < 0 or row > 8 or col < 0 or col > 8 or num < 0 or num > 9:
                    print("Числа от 1 до 9 (для цифры 0 = стереть)")
                    input("Enter...")
                    continue
                
                if original[row][col] != 0:
                    print("Нельзя менять исходные цифры!")
                    input("Enter...")
                    continue
                
                if num == 0:
                    game_board[row][col] = 0
                else:
                    if not is_valid_move(game_board, row, col, num):
                        print("Недопустимый ход! Цифра уже есть в строке/столбце/квадрате")
                        input("Enter...")
                        continue
                    game_board[row][col] = num
                
                # проверка победы
                win = True
                for i in range(9):
                    for j in range(9):
                        if game_board[i][j] == 0:
                            win = False
                if win:
                    clear_screen()
                    print_board(game_board)
                    print("\n🎉 ПОЗДРАВЛЯЕМ! ВЫ РЕШИЛИ СУДОКУ! 🎉")
                    input("Нажмите Enter для продолжения...")
                    break
                    
            except:
                print("Ошибка ввода. Используйте: строка столбец цифра")
                input("Enter...")

if __name__ == "__main__":
    play()