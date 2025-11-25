# 猜单词游戏

import random


# 定义一个函数，用于生成随机单词
def generate_word():
    with open("./src/word.txt", "r") as f:
        words = f.readlines()
    return random.choice(words).strip()


# 定义一个函数，用于提示用户猜单词
def guess_word(word):
    word_length = len(word)
    print("猜单词游戏开始！")
    print(f"你要猜的单词有{word_length}个字母。")
    while True:
        guess = input("请输入一个单词：")
        if guess == word:
            print("恭喜你，猜对了！")
            return
        else:
            print("很遗憾，猜错了。")
            # 核对每一位字母
            hints = []
            for i in range(min(len(guess), len(word))):
                if guess[i] == word[i]:
                    hints.append(f"字母 '{guess[i]}' 在位置 {i + 1} 是正确的。")
            print("\n".join(hints))


# 主函数
def main():
    word = generate_word()
    guess_word(word)
    print("你要猜的单词是：", word)


if __name__ == "__main__":
    main()
