import tkinter as tk
from tkinter import messagebox
import sys

class TicTacToe:
    def __init__(self, root):
        self.root = root
        self.root.title("Крестики-нолики")
        self.root.resizable(False, False)
        
        # Текущий игрок (X или O)
        self.current_player = "X"
        
        # Состояние игрового поля (9 ячеек)
        self.board = [""] * 9
        
        # Флаг окончания игры
        self.game_over = False
        
        # Создаем GUI
        self.create_widgets()
        
    def create_widgets(self):
        # Заголовок
        self.title_label = tk.Label(
            self.root, 
            text="Ход игрока: X", 
            font=("Arial", 16, "bold"),
            pady=10
        )
        self.title_label.pack()
        
        # Фрейм для игрового поля
        self.board_frame = tk.Frame(self.root)
        self.board_frame.pack(padx=20, pady=10)
        
        # Кнопки игрового поля 3x3
        self.buttons = []
        for i in range(3):
            row_buttons = []
            for j in range(3):
                button = tk.Button(
                    self.board_frame,
                    text="",
                    font=("Arial", 24, "bold"),
                    width=5,
                    height=2,
                    command=lambda idx=i*3+j: self.on_click(idx)
                )
                button.grid(row=i, column=j, padx=5, pady=5)
                row_buttons.append(button)
            self.buttons.append(row_buttons)
        
        # Кнопка перезапуска
        self.restart_button = tk.Button(
            self.root,
            text="Новая игра",
            font=("Arial", 12),
            command=self.restart_game
        )
        self.restart_button.pack(pady=10)
        
    def on_click(self, index):
        """Обработка клика по ячейке"""
        # Если игра окончена или ячейка занята - ничего не делаем
        if self.game_over or self.board[index] != "":
            return
        
        # Заполняем ячейку текущим игроком
        self.board[index] = self.current_player
        self.buttons[index // 3][index % 3].config(text=self.current_player)
        
        # Проверяем победу
        if self.check_winner():
            self.game_over = True
            messagebox.showinfo("Игра окончена", f"Победил игрок {self.current_player}!")
            return
        
        # Проверяем ничью
        if all(cell != "" for cell in self.board):
            self.game_over = True
            messagebox.showinfo("Игра окончена", "Ничья!")
            return
        
        # Меняем игрока
        self.current_player = "O" if self.current_player == "X" else "X"
        self.title_label.config(text=f"Ход игрока: {self.current_player}")
        
    def check_winner(self):
        """Проверка победных комбинаций"""
        # Победные комбинации (индексы ячеек)
        win_combinations = [
            [0, 1, 2],  # Горизонтали
            [3, 4, 5],
            [6, 7, 8],
            [0, 3, 6],  # Вертикали
            [1, 4, 7],
            [2, 5, 8],
            [0, 4, 8],  # Диагонали
            [2, 4, 6]
        ]
        
        for combo in win_combinations:
            if (self.board[combo[0]] == self.board[combo[1]] == self.board[combo[2]] 
                and self.board[combo[0]] != ""):
                return True
        
        return False
    
    def restart_game(self):
        """Перезапуск игры"""
        self.current_player = "X"
        self.board = [""] * 9
        self.game_over = False
        self.title_label.config(text=f"Ход игрока: {self.current_player}")
        
        for i in range(3):
            for j in range(3):
                self.buttons[i][j].config(text="")


def main():
    root = tk.Tk()
    game = TicTacToe(root)
    root.mainloop()


if __name__ == "__main__":
    main()
