from PySide6.QtWidgets import (
    QWidget,
    QLabel,
    QLineEdit,
    QPushButton,
    QVBoxLayout,
    QHBoxLayout,
    QMessageBox,
    QSpacerItem,
    QSizePolicy,
)
from PySide6.QtGui import QColor, QPalette, QFont, QKeyEvent
from PySide6.QtCore import Qt
from game import generate_word, check_guess


class WordleGame(QWidget):  # 猜单词游戏类
    def __init__(self):  # 初始化游戏窗口和游戏设置
        super().__init__()
        self.word = generate_word()  # 随机生成的单词
        self.word_length = len(self.word)
        self.init_ui()

    def init_ui(self):  # 创建游戏窗口和控件
        self.setWindowTitle("猜单词游戏")
        self.setGeometry(200, 200, 400, 250)

        # 创建统一字体设置
        font = QFont()
        font.setPointSize(25)  # 设置所有字体大小为25

        # 创建整体布局
        main_layout = QVBoxLayout()

        # 创建一个用于垂直居中的输入框的布局
        central_widget = QWidget()
        central_layout = QVBoxLayout()
        central_layout.setAlignment(Qt.AlignCenter)  # 使内容居中

        # 创建提示标签并应用字体
        self.label = QLabel(f"你要猜的单词有 {self.word_length} 个字母。")
        self.label.setFont(font)
        central_layout.addWidget(self.label)

        # 创建单词输入框并应用字体
        self.input_line = QLineEdit()
        self.input_line.setMaxLength(self.word_length)  # 限制输入长度
        self.input_line.setFont(font)  # 设置字体
        central_layout.addWidget(self.input_line)

        # 创建猜测结果显示区域为水平布局
        self.result_layout = QHBoxLayout()
        central_layout.addLayout(self.result_layout)

        # 创建中央控件并添加到主布局中
        central_widget.setLayout(central_layout)
        main_layout.addWidget(central_widget)

        # 添加一个垂直间隔器将提交按钮推到底部
        spacer = QSpacerItem(20, 40, QSizePolicy.Minimum, QSizePolicy.Expanding)
        main_layout.addItem(spacer)

        # 创建提交按钮并应用字体
        self.submit_button = QPushButton("提交")
        self.submit_button.setFont(font)  # 设置字体
        self.submit_button.clicked.connect(self.check_guess)
        main_layout.addWidget(self.submit_button)

        # 设置整体布局
        self.setLayout(main_layout)

    def keyPressEvent(self, event: QKeyEvent):  # 绑定提交键和回车键
        if event.key() == Qt.Key_Return:  # 检查是否是回车键
            self.check_guess()  # 模拟点击提交按钮

    def check_guess(self):  # 处理提交按钮点击事件
        guess = self.input_line.text()
        if len(guess) != self.word_length:
            QMessageBox.warning(
                self, "错误", f"请输入 {self.word_length} 个字母的单词。"
            )
            return

        # 清除上一次的反馈
        for i in reversed(range(self.result_layout.count())):
            widget = self.result_layout.itemAt(i).widget()
            if widget:
                widget.deleteLater()

        # 设置字体大小
        font = QFont()
        font.setPointSize(25)  # 设置字号大小为25

        # 获取反馈
        feedback = check_guess(self.word, guess)

        # 检查猜测结果并提供提示
        for i in range(self.word_length):
            letter_label = QLabel(guess[i] if guess else " ")  # 使用空格代替字母
            letter_label.setFont(font)  # 应用字体

            palette = letter_label.palette()
            if feedback[i] == "green":
                palette.setColor(
                    QPalette.WindowText, QColor("green")
                )  # 绿色表示正确位置
            elif feedback[i] == "yellow":
                palette.setColor(
                    QPalette.WindowText, QColor("yellow")
                )  # 黄色表示字母正确但位置错误
            else:
                palette.setColor(
                    QPalette.WindowText, QColor("red")
                )  # 红色表示字母不在单词中

            letter_label.setPalette(palette)
            letter_label.setAlignment(Qt.AlignCenter)
            letter_label.setFixedSize(60, 60)  # 调整大小以适应较大的字体
            self.result_layout.addWidget(letter_label)  # 水平添加字母反馈

        # 清空输入框
        self.input_line.clear()

        # 判断是否猜对
        if guess == self.word:
            QMessageBox.information(self, "恭喜！", "恭喜你，猜对了！")
            self.word = generate_word()  # 重新生成新单词
            self.label.setText(f"你要猜的单词有 {self.word_length} 个字母。")
        else:
            self.label.setText("很遗憾，猜错了。再试试吧！")
