import random


# 生成随机单词
def generate_word():
    with open("./src/word.txt", "r") as f:
        words = f.readlines()
    return random.choice(words).strip()


# 检查猜测并返回反馈
def check_guess(word, guess):
    feedback = []
    word_length = len(word)

    for i in range(word_length):
        if guess[i] == word[i]:
            feedback.append("green")  # 绿色表示正确位置
        elif guess[i] in word:
            feedback.append("yellow")  # 黄色表示字母在单词中但位置不对
        else:
            feedback.append("red")  # 红色表示字母不在单词中

    return feedback
