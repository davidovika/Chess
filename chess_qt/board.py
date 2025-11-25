import sys
import sqlite3

from PyQt6.QtGui import QPixmap, QIcon
from PyQt6.QtWidgets import QApplication, QWidget, QGridLayout, QLabel, QHBoxLayout, QListWidget, QPushButton, \
    QVBoxLayout, QMessageBox, QInputDialog


class Chess(QWidget):
    def __init__(self):
        super().__init__()
        self.initUI()
        self.shax = 0
        self.moves = [] #список возможных ходов
        self.current_player = '1' #поочередные ходы игроков
        self.select = None
        self.boards()
        self.count_w = 0
        self.count_b = 0
        self.white_player_name = 'с белыми фигурами'
        self.black_player_name = 'с черными фигурами'

    def initUI(self):
        self.setGeometry(100, 100, 400, 400)
        self.setWindowTitle('Шахматы')

        self.layout_main = QHBoxLayout()
        self.setLayout(self.layout_main)

        self.layout_board = QGridLayout()
        self.layout2 = QVBoxLayout()
        self.layout_whose_move = QHBoxLayout()

        self.whose_move = QLabel('Ход белых')
        self.layout_whose_move.addStretch()
        self.layout_whose_move.addWidget(self.whose_move)
        self.layout_whose_move.addStretch()

        self.layout2.addLayout(self.layout_whose_move)
        self.layout2.addLayout(self.layout_board)
        self.button = QPushButton('Как начать играть в шахматы')
        self.button_data_base = QPushButton("Результаты прошлых игр")
        self.button_data_base.clicked.connect(self.button_data_base_list)
        self.layout2.addWidget(self.button)
        self.layout2.addWidget(self.button_data_base)
        self.button.clicked.connect(self.window_two)

        self.layout_vertical_w = QVBoxLayout()
        self.name_white = QLabel('Ходы белых фигур')
        self.name_player_white = QPushButton('Введите имя')
        self.list_w = QListWidget(self)
        self.layout_vertical_w.addWidget(self.name_player_white)
        self.name_player_white.clicked.connect(self.name_white_who)
        self.layout_vertical_w.addWidget(self.name_white)
        self.layout_vertical_w.addWidget(self.list_w)

        self.layout_vertical_b = QVBoxLayout()
        self.name_black = QLabel('Ходы черных фигур')
        self.name_player_black = QPushButton('Введите имя')
        self.list_b = QListWidget(self)
        self.layout_vertical_b.addWidget(self.name_player_black)
        self.name_player_black.clicked.connect(self.name_black_who)
        self.layout_vertical_b.addWidget(self.name_black)
        self.layout_vertical_b.addWidget(self.list_b)

        self.layout_main.addLayout(self.layout_vertical_w)
        self.layout_main.addLayout(self.layout2)
        self.layout_main.addLayout(self.layout_vertical_b)



    def boards(self):
        self.figure = {
            'horse_w': {'pixmap':QPixmap('horse_w.png'), 'name':'конь'},
            'rook_w': {'pixmap':QPixmap('rook_w.png'), 'name':'ладья'},
            'elephant_w': {'pixmap':QPixmap('elephant_w.png'), 'name':'офицер'},
            'king_w': {'pixmap':QPixmap('king_w.png'), 'name':'король'},
            'queen_w': {'pixmap':QPixmap('queen_w.png'), 'name':'ферзь'},
            'pawn_w': {'pixmap':QPixmap('pawn_w.png'), 'name':'пешка'},
            'horse_b': {'pixmap':QPixmap('horse_b.png'), 'name':'конь'},
            'rook_b': {'pixmap':QPixmap('rook_b.png'), 'name':'ладья'},
            'elephant_b': {'pixmap':QPixmap('elephant_b.png'), 'name':'офицер'},
            'king_b': {'pixmap':QPixmap('king_b.png'), 'name':'король'},
            'queen_b': {'pixmap':QPixmap('queen_b.png'), 'name':'ферзь'},
            'pawn_b': {'pixmap':QPixmap('pawn_b.png'), 'name':'пешка'},
        }
        self.position = [['rook_w', 'horse_w', 'elephant_w', 'king_w', 'queen_w', 'elephant_w', 'horse_w', 'rook_w'],
                    ['pawn_w'] * 8,
                    [None] * 8,
                    [None] * 8,
                    [None] * 8,
                    [None] * 8,
                    ['pawn_b'] * 8,
                    ['rook_b', 'horse_b', 'elephant_b', 'king_b', 'queen_b', 'elephant_b', 'horse_b', 'rook_b']]
        self.buttons = []
        for row in range(8):
            for col in range(8):
                button = QPushButton()
                button.setFixedSize(80, 80)
                self.buttons.append(button)

        for index, button_new in enumerate(self.buttons):
            button_new.clicked.connect(lambda x, ind=index: self.click(ind))
            self.layout_board.addWidget(button_new, 7 - (index // 8), index % 8)

        self.updt()



    def updt(self):
        if self.current_player == '1':
            self.whose_move.setText('Ход белых')
        elif self.current_player == '2':
            self.whose_move.setText('Ход черных')
        for index, button in enumerate(self.buttons):
            row = 7 - (index // 8)
            col = index % 8
            backlight = self.position[row][col]
            button.setIcon(QIcon())

            if backlight:
                picture = self.figure[backlight]['pixmap'].scaled(80, 80)
                button.setIcon(QIcon(picture))
                button.setIconSize(button.size())
            if (row + col) % 2 == 0:
                color = "white"
            else:
                color = "brown"
            button.setStyleSheet(f"background-color: {color};")
            if self.moves and (row, col) in self.moves:# возможные ходы
                button.setStyleSheet(f"background-color: blue;")
            if self.select and self.select == (row, col): # выбранная фигура
                button.setStyleSheet("background-color: green;")

    def click(self, index):
        row = 7 - (index // 8)
        col = index % 8
        pos = self.position[row][col]
        self.position_abc = ['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H']

        if self.select:
            if (row, col) in self.moves:
                from_position = self.select
                to_position = (row, col)
                name_pos = self.figure[self.position[self.select[0]][self.select[1]]]['name']

                col_position = self.position_abc[to_position[1]]
                row_position = 8 - to_position[0]
                if self.current_player == '1':
                    self.count_w += 1
                    self.list_w.addItem(f'{self.count_w}. {name_pos} сделал(а) ход на клетку {col_position}{row_position}')
                    stroke = f'{self.count_w}. {name_pos} сделал(а) ход на клетку {col_position}{row_position}'
                    self.txt_white(stroke)
                    self.data_base_white(stroke)
                elif self.current_player == '2':
                    self.count_b += 1
                    self.list_b.addItem(f'{self.count_b}. {name_pos} сделал(а) ход на клетку {col_position}{row_position}')
                    stroke = f'{self.count_b}. {name_pos} сделал(а) ход на клетку {col_position}{row_position}'
                    self.txt_black(stroke)
                    self.data_base_black(stroke)

                self.move_pice(from_position, to_position)
                self.check_king()
                self.player()
                self.select = None
                self.moves = []
                self.updt()
            else:
                if pos and ((self.current_player == '1' and pos.endswith('_w')) or (self.current_player == '2' and pos.endswith('_b'))):
                    self.select = (row, col)
                    self.moves = self.get_possible_moves(row, col)
                else:
                    self.select = None
                    self.moves = []
                self.updt()
        else:
            if pos and ((self.current_player == '1' and pos.endswith('_w')) or (self.current_player == '2' and pos.endswith('_b'))):
                self.select = (row, col)
                self.moves = self.get_possible_moves(row, col)
                self.updt()


    def get_possible_moves(self, row, col):
        cell = self.position[row][col]
        move = []
        if not cell:
            return move

        elif 'pawn' in cell:
            dir = 1 if cell.endswith('_w') else -1
            s_row = 1 if cell.endswith('_w') else 6
            next_row = dir + row

            if 0 <= next_row < 8 and self.position[next_row][col] is None:
                move.append((next_row, col))
                if row == s_row:
                    n_row_two = row + 2 * dir
                    if 0 <= n_row_two < 8 and self.position[n_row_two][col] is None:
                        move.append((n_row_two, col))
            for dc in [-1, 1]:
                diagonal_r = row + dir
                diagonal_c = col + dc
                if 0 <= diagonal_r < 8 and 0 <= diagonal_c < 8:
                    code = self.position[diagonal_r][diagonal_c]
                    if code and ((self.current_player == '1' and code.endswith('_b')) or (self.current_player == '2' and code.endswith('_w'))):
                        move.append((diagonal_r, diagonal_c))
        elif 'rook' in cell:
            dir = [(-1, 0),
                   (1, 0),
                   (0, 1),
                   (0, -1)]
            for dr, dc in dir:
                next_row = row + dr
                next_col = col + dc
                while 0 <= next_row < 8 and 0 <= next_col < 8:
                    target_pos = self.position[next_row][next_col]
                    if target_pos is None:
                        move.append((next_row, next_col))
                    else:
                        if((self.current_player == '1' and target_pos.endswith('_b')) or (self.current_player == '2' and target_pos.endswith('_w'))):
                            move.append((next_row, next_col))
                        break
                    next_row += dr
                    next_col += dc
        elif 'horse' in cell:
            dir = [(-2, -1),
                   (-2, 1),
                   (-1, -2),
                   (-1, 2),
                   (1, -2),
                   (1, 2),
                   (2, -1),
                   (2, 1)]
            for dr, dc in dir:
                next_row = row + dr
                next_col = col + dc
                if 0 <= next_row < 8 and 0 <= next_col < 8:
                    target_pos = self.position[next_row][next_col]
                    if target_pos is None:
                        move.append((next_row, next_col))
                    else:
                        if ((self.current_player == '1' and target_pos.endswith('_b')) or (self.current_player == '2' and target_pos.endswith('_w'))):
                            move.append((next_row, next_col))
        elif 'elephant' in cell:
            dir = [(-1, -1),
                   (1, -1),
                   (-1, 1),
                   (1, 1)]
            for dr, dc in dir:
                next_row = row + dr
                next_col = col + dc
                while 0 <= next_row < 8 and 0 <= next_col < 8:
                    target_pos = self.position[next_row][next_col]
                    if target_pos is None:
                        move.append((next_row, next_col))
                    else:
                        if ((self.current_player == '1' and target_pos.endswith('_b')) or (
                                self.current_player == '2' and target_pos.endswith('_w'))):
                            move.append((next_row, next_col))
                        break
                    next_row += dr
                    next_col += dc
        elif 'queen' in cell:
            dir = [(-1, -1),
                   (1, -1),
                   (-1, 1),
                   (1, 1),
                   (-1, 0),
                   (1, 0),
                   (0, 1),
                   (0, -1)]
            for dr, dc in dir:
                next_row = row + dr
                next_col = col + dc
                while 0 <= next_row < 8 and 0 <= next_col < 8:
                    target_pos = self.position[next_row][next_col]
                    if target_pos is None:
                        move.append((next_row, next_col))
                    else:
                        if ((self.current_player == '1' and target_pos.endswith('_b')) or (
                                self.current_player == '2' and target_pos.endswith('_w'))):
                            move.append((next_row, next_col))
                        break
                    next_row += dr
                    next_col += dc
        elif 'king' in cell:
            dir = [(-1, -1),
                   (1, -1),
                   (-1, 1),
                   (1, 1),
                   (-1, 0),
                   (1, 0),
                   (0, 1),
                   (0, -1)]
            for dr, dc in dir:
                next_row = row + dr
                next_col = col + dc
                if 0 <= next_row < 8 and 0 <= next_col < 8:
                    target_pos = self.position[next_row][next_col]
                    if target_pos is None:
                        move.append((next_row, next_col))
                    else:
                        if ((self.current_player == '1' and target_pos.endswith('_b')) or (
                                self.current_player == '2' and target_pos.endswith('_w'))):
                            move.append((next_row, next_col))
        return move

    def check_king(self):
        white_king_position = self.find_king('king_w')
        black_king_position = self.find_king('king_b')
        # Проверка угрозы для белого короля
        if white_king_position:
            if self.king_under_attack(white_king_position, 'b'):
                self.shax = 2
                QMessageBox.information(self, "Шах", "Шах белому королю")
                if self.check_king_mate(white_king_position, 'w'):
                    self.data_base(2, f"Игрок {self.black_player_name} выйграл(а)")
                    answer = QMessageBox.question(self, "Мат", "Мат белому королю. Победил игрок с черными фигурами, начинаем новую игру?",
                                                  QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No)
                    if answer == QMessageBox.StandardButton.Yes:
                        self.new_game()
                    else:
                        self.close()
                    return

        #Проверка угрозы черному королю
        if black_king_position:
            if self.king_under_attack(black_king_position, 'w'):
                self.shax = 1
                QMessageBox.information(self, "Шах", "Шах черному королю")
                if self.check_king_mate(black_king_position, 'b'):
                    self.data_base(1, f"Игрок {self.white_player_name} выйграл(а)")
                    answer = QMessageBox.question(self, "Мат", "Мат черному королю. Победил игрок с белыми фигурами, начинаем новую игру?",
                                                  QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No)
                    if answer == QMessageBox.StandardButton.Yes:
                        self.new_game()
                    else:
                        self.close()
                    return


    def check_king_mate(self, king_position, king_figure):
        row, col = king_position
        king_moves = self.get_possible_moves(row, col)

        original_position = [row[:] for row in self.position]

        for move in king_moves:
            new_row, new_col = move
            current_king = self.position[row][col]
            current_figure = self.position[new_row][new_col]

            self.position[new_row][new_col] = current_king
            self.position[row][col] = None

            attack = self.king_under_attack((new_row, new_col), 'b' if king_figure == 'w' else 'w')
            self.position = [row[:] for row in original_position]

            if not attack:
                return False

        return True



    def find_king(self, king_name):
        for row in range(8):
            for col in range(8):
                if self.position[row][col] == king_name:
                    return (row, col)
        return None

    def king_under_attack(self, king_position, attacker):
        for row in range(8):
            for col in range(8):
                cell = self.position[row][col]
                if cell and cell.endswith('_' + attacker):
                    moves = self.get_possible_moves(row, col)
                    if king_position in moves:
                        return True
        return False



    def move_pice(self, from_position, to_position):
        from_row, from_col = from_position
        to_row, to_col = to_position
        self.position[to_row][to_col] = self.position[from_row][from_col]
        self.position[from_row][from_col] = None


    def player(self):
        if self.current_player == '1':
            self.current_player = '2'
        else:
            self.current_player = '1'

    def name_white_who(self):
        name, ok_pressed = QInputDialog.getText(self, "Введите имя",
                                                "Как тебя зовут?")
        if ok_pressed:
            self.name_player_white.setText(name)
            self.white_player_name = name


    def name_black_who(self):
        name, ok_pressed = QInputDialog.getText(self, "Введите имя",
                                                "Как тебя зовут?")
        if ok_pressed:
            self.name_player_black.setText(name)
            self.black_player_name = name

    def txt_white(self, stroke):
        with open("white_player.txt", 'w', encoding='utf-8') as file:
            file.write(stroke)

    def txt_black(self, stroke):
        with open("black_player.txt", 'w', encoding='utf-8') as file:
            file.write(stroke)

    def data_base(self, count_mat, stroke):
            db = sqlite3.connect("moves.sqlite")
            cursor = db.cursor()
            cursor.execute('''CREATE TABLE IF NOT EXISTS games 
                            (id INTEGER PRIMARY KEY AUTOINCREMENT, 
                            title INTEGER, 
                            who_win TEXT)''')
            cursor.execute('''INSERT INTO games(title, who_win) VALUES(?,?)''', (count_mat, stroke))
            db.commit()
            db.close()

    def data_base_white(self, stroke):
            db = sqlite3.connect("moves.sqlite")
            cursor = db.cursor()
            cursor.execute('''CREATE TABLE IF NOT EXISTS white_moves 
                            (id INTEGER PRIMARY KEY AUTOINCREMENT, 
                            white_figure_move TEXT)''')
            cursor.execute('''INSERT INTO white_moves(white_figure_move) VALUES(?)''', (stroke,))
            db.commit()
            db.close()

    def data_base_black(self, stroke):
            db = sqlite3.connect("moves.sqlite")
            cursor = db.cursor()
            cursor.execute('''CREATE TABLE IF NOT EXISTS black_moves 
                            (id INTEGER PRIMARY KEY AUTOINCREMENT, 
                            black_figure_move TEXT)''')
            cursor.execute('''INSERT INTO black_moves(black_figure_move) VALUES(?)''', (stroke,))
            db.commit()
            db.close()

    def button_data_base_list(self):
        self.result_window = QWidget()
        self.result_window.setFixedSize(600, 600)
        self.result_window.setWindowTitle('Результаты игр')

        layout = QVBoxLayout()
        self.result_window.setLayout(layout)

        self.list_result = QListWidget()
        layout.addWidget(self.list_result)

        button = QPushButton("Закрыть результаты")
        button.clicked.connect(self.result_window.close)
        layout.addWidget(button)

        self.result_data_base()

        self.result_window.show()

    def result_data_base(self):
        db = sqlite3.connect("moves.sqlite")
        cursor = db.cursor()
        res = cursor.execute('''SELECT title, who_win FROM games ORDER BY id DESC''').fetchall()
        db.close()
        self.list_result.clear()

        if not res:
            self.list_result.addItem("Пока нет результатов")
            return

        for i, result in enumerate(res, 1):
            title, who_win = result
            if title == 2:
                player_win = 'Черные'
            else:
                player_win = 'Белые'
            word = f"В Игре №{i} победили {player_win}"
            self.list_result.addItem(word)

    def new_game(self):
        self.shax = 0
        self.moves = []  # список возможных ходов
        self.current_player = '1'  # поочередные ходы игроков
        self.select = None
        self.count_w = 0
        self.count_b = 0

        self.list_w.clear()
        self.list_b.clear()

        self.position = [
            ['rook_w', 'horse_w', 'elephant_w', 'king_w', 'queen_w', 'elephant_w', 'horse_w', 'rook_w'],
            ['pawn_w'] * 8,
            [None] * 8,
            [None] * 8,
            [None] * 8,
            [None] * 8,
            ['pawn_b'] * 8,
            ['rook_b', 'horse_b', 'elephant_b', 'king_b', 'queen_b', 'elephant_b', 'horse_b', 'rook_b']
        ]
        self.updt()

    def window_two(self):
        self.window = QWidget()
        self.window.setFixedSize(600, 600)
        self.window.setWindowTitle('Справка для начинающих')
        self.layout_window_two = QHBoxLayout()
        label_png = QLabel(self.window)
        picture = QPixmap('image.png')
        label_png.setPixmap(picture)
        # изображение на весь виджет
        label_png.setScaledContents(True)
        label_png.resize(600, 600)
        self.window.show()


if __name__ == '__main__':
    app = QApplication(sys.argv)
    ex = Chess()
    ex.show()
    sys.exit(app.exec())