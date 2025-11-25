from PySide6.QtWidgets import QApplication
import sys
from gui import WordleGame

if __name__ == "__main__":
    app = QApplication(sys.argv)
    game = WordleGame()
    game.show()
    sys.exit(app.exec())
