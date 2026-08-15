#!/usr/bin/env python3
from random import randrange


def create_board():
    return [[str(3 * r + c + 1) for c in range(3)] for r in range(3)]


def print_board(board):
    border = "+-------+-------+-------+"
    for row in board:
        print(border)
        print("|       |       |       |")
        print("|   {}   |   {}   |   {}   |".format(row[0], row[1], row[2]))
        print("|       |       |       |")
    print(border)


def pos_to_rc(pos):
    pos = int(pos)
    r = (pos - 1) // 3
    c = (pos - 1) % 3
    return r, c


def is_free(board, pos):
    r, c = pos_to_rc(pos)
    return board[r][c] not in ("X", "O")


def check_winner(board, mark):
    # linhas
    for r in range(3):
        if all(board[r][c] == mark for c in range(3)):
            return True
    # colunas
    for c in range(3):
        if all(board[r][c] == mark for r in range(3)):
            return True
    # diagonais
    if all(board[i][i] == mark for i in range(3)):
        return True
    if all(board[i][2 - i] == mark for i in range(3)):
        return True
    return False


def is_full(board):
    for r in range(3):
        for c in range(3):
            if board[r][c] not in ("X", "O"):
                return False
    return True


def get_user_move(board):
    while True:
        try:
            mv = input("Digite seu movimento: ").strip()
            pos = int(mv)
            if pos < 1 or pos > 9:
                print("Número inválido. Escolha entre 1 e 9.")
                continue
            if not is_free(board, pos):
                print("Campo já ocupado. Escolha outro.")
                continue
            return pos
        except ValueError:
            print("Entrada inválida. Digite um número entre 1 e 9.")


def get_computer_move(board):
    # escolhe aleatoriamente entre os campos livres
    free = [int(board[r][c]) for r in range(3) for c in range(3) if board[r][c] not in ("X", "O")]
    if not free:
        return None
    idx = randrange(len(free))
    return free[idx]


def play_game():
    board = create_board()
    # computador joga primeiro e sempre coloca X no centro
    board[1][1] = "X"

    while True:
        print_board(board)

        # usuário joga
        pos = get_user_move(board)
        r, c = pos_to_rc(pos)
        board[r][c] = "O"

        if check_winner(board, "O"):
            print_board(board)
            print("Você ganhou!")
            break
        if is_full(board):
            print_board(board)
            print("Empate!")
            break

        # computador responde
        comp_pos = get_computer_move(board)
        if comp_pos is None:
            print_board(board)
            print("Empate!")
            break
        rr, cc = pos_to_rc(comp_pos)
        board[rr][cc] = "X"

        if check_winner(board, "X"):
            print_board(board)
            print("Computador ganhou!")
            break
        if is_full(board):
            print_board(board)
            print("Empate!")
            break


if __name__ == "__main__":
    play_game()
