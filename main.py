
# =====================================================
# REEK MANDAL - TIC TAC TOE CHALLENGE
# Android Edition - Version 3.0
# Created by: REEK MANDAL
# NARULA INSTITUTE OF TECHNOLOGY
# =====================================================

from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.popup import Popup
from kivy.core.window import Window
from kivy.metrics import dp, sp
from kivy.graphics import Color, RoundedRectangle

SIZE = 5
WIN_LENGTH = 4

BG = (0.063, 0.094, 0.153, 1)
CELL = (0.149, 0.204, 0.286, 1)
CYAN = (0.133, 0.827, 0.933, 1)
PURPLE = (0.753, 0.518, 0.988, 1)
GREEN = (0.290, 0.871, 0.502, 1)
GOLD = (0.980, 0.800, 0.082, 1)


class TicTacToeApp(App):

    def build(self):
        Window.clearcolor = BG

        self.board = [""] * 25
        self.current_player = "X"
        self.game_over = False
        self.scores = {"X": 0, "O": 0}
        self.cells = []

        root = BoxLayout(
            orientation="vertical",
            padding=dp(12),
            spacing=dp(8)
        )

        root.add_widget(Label(
            text="TIC TAC TOE",
            font_size=sp(25),
            bold=True,
            color=(1, 1, 1, 1),
            size_hint_y=None,
            height=dp(42)
        ))

        root.add_widget(Label(
            text="DEVELOPED BY REEK MANDAL",
            font_size=sp(17),
            bold=True,
            color=CYAN,
            size_hint_y=None,
            height=dp(32)
        ))

        root.add_widget(Label(
            text="2nd YEAR 3RD SEMESTER PROJECT\nNARULA INSTITUTE OF TECHNOLOGY",
            font_size=sp(11),
            bold=True,
            color=PURPLE,
            halign="center",
            size_hint_y=None,
            height=dp(42)
        ))

        root.add_widget(Label(
            text="5 x 5 BOARD  |  CONNECT 4 TO WIN",
            font_size=sp(14),
            bold=True,
            color=GOLD,
            size_hint_y=None,
            height=dp(30)
        ))

        self.score_label = Label(
            text="PLAYER X: 0       PLAYER O: 0",
            font_size=sp(16),
            bold=True,
            color=(1, 1, 1, 1),
            size_hint_y=None,
            height=dp(45)
        )
        root.add_widget(self.score_label)

        self.status_label = Label(
            text="PLAYER X'S TURN",
            font_size=sp(18),
            bold=True,
            color=CYAN,
            size_hint_y=None,
            height=dp(38)
        )
        root.add_widget(self.status_label)

        self.grid = GridLayout(
            cols=5,
            spacing=dp(5),
            size_hint=(1, 1)
        )

        for index in range(25):
            cell = Button(
                text="",
                font_size=sp(27),
                bold=True,
                background_normal="",
                background_color=CELL,
                color=(1, 1, 1, 1)
            )
            cell.bind(on_press=lambda btn, i=index: self.make_move(i))
            self.cells.append(cell)
            self.grid.add_widget(cell)

        root.add_widget(self.grid)

        restart_button = Button(
            text="RESTART ROUND",
            font_size=sp(15),
            bold=True,
            size_hint_y=None,
            height=dp(48),
            background_normal="",
            background_color=(0.035, 0.569, 0.698, 1)
        )
        restart_button.bind(on_press=self.restart_game)
        root.add_widget(restart_button)

        reset_button = Button(
            text="RESET SCORES",
            font_size=sp(14),
            bold=True,
            size_hint_y=None,
            height=dp(44),
            background_normal="",
            background_color=(0.20, 0.27, 0.36, 1)
        )
        reset_button.bind(on_press=self.confirm_reset)
        root.add_widget(reset_button)

        root.add_widget(Label(
            text="© REEK MANDAL | TIC TAC TOE CHALLENGE",
            font_size=sp(10),
            color=PURPLE,
            size_hint_y=None,
            height=dp(25)
        ))

        return root

    def check_winner(self):
        directions = [
            (0, 1),
            (1, 0),
            (1, 1),
            (1, -1)
        ]

        for row in range(SIZE):
            for col in range(SIZE):
                index = row * SIZE + col
                player = self.board[index]

                if player == "":
                    continue

                for dr, dc in directions:
                    positions = []

                    for step in range(WIN_LENGTH):
                        r = row + dr * step
                        c = col + dc * step

                        if 0 <= r < SIZE and 0 <= c < SIZE:
                            positions.append(r * SIZE + c)

                    if len(positions) == WIN_LENGTH:
                        if all(self.board[p] == player for p in positions):
                            return player, positions

        return None, []

    def update_score(self):
        self.score_label.text = (
            f"PLAYER X: {self.scores['X']}       "
            f"PLAYER O: {self.scores['O']}"
        )

    def make_move(self, index):
        if self.game_over or self.board[index] != "":
            return

        self.board[index] = self.current_player
        cell = self.cells[index]

        cell.text = self.current_player
        cell.color = CYAN if self.current_player == "X" else PURPLE

        winner, positions = self.check_winner()

        if winner:
            self.game_over = True
            self.scores[winner] += 1

            for pos in positions:
                self.cells[pos].background_color = GREEN
                self.cells[pos].color = BG

            self.status_label.text = f"PLAYER {winner} WINS!"
            self.status_label.color = GREEN
            self.update_score()

            self.show_popup(
                "CHAMPION!",
                f"Congratulations Player {winner}!\nYou won the challenge!"
            )
            return

        if "" not in self.board:
            self.game_over = True
            self.status_label.text = "MATCH DRAW!"
            self.status_label.color = GOLD
            self.show_popup("GAME OVER", "The board is full. Match Draw!")
            return

        self.current_player = "O" if self.current_player == "X" else "X"

        self.status_label.text = f"PLAYER {self.current_player}'S TURN"
        self.status_label.color = CYAN if self.current_player == "X" else PURPLE

    def restart_game(self, instance):
        self.board = [""] * 25
        self.current_player = "X"
        self.game_over = False

        for cell in self.cells:
            cell.text = ""
            cell.background_color = CELL
            cell.color = (1, 1, 1, 1)

        self.status_label.text = "PLAYER X'S TURN"
        self.status_label.color = CYAN

    def confirm_reset(self, instance):
        content = BoxLayout(
            orientation="vertical",
            padding=dp(12),
            spacing=dp(10)
        )

        content.add_widget(Label(
            text="Reset all scores and start again?",
            color=(1, 1, 1, 1)
        ))

        buttons = BoxLayout(
            spacing=dp(10),
            size_hint_y=None,
            height=dp(45)
        )

        popup = Popup(
            title="NEW GAME",
            content=content,
            size_hint=(0.85, 0.35)
        )

        yes = Button(text="YES")
        no = Button(text="CANCEL")

        yes.bind(on_press=lambda btn: self.reset_scores(popup))
        no.bind(on_press=popup.dismiss)

        buttons.add_widget(yes)
        buttons.add_widget(no)
        content.add_widget(buttons)

        popup.open()

    def reset_scores(self, popup):
        self.scores = {"X": 0, "O": 0}
        self.update_score()
        self.restart_game(None)
        popup.dismiss()

    def show_popup(self, title, message):
        popup = Popup(
            title=title,
            content=Label(
                text=message,
                color=(1, 1, 1, 1),
                font_size=sp(16)
            ),
            size_hint=(0.8, 0.3)
        )
        popup.open()


if __name__ == "__main__":
    TicTacToeApp().run()
