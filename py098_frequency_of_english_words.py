"""
Python入门习题第98练：英文分词计算词频

需求：从 BeginnerGuideToPython.txt 文件中提取单词并统计词频，打印频率最高的前20个单词及其出现次数。
"""
import re    # 导入 re 模块,用于正则表达式相关操作
import pandas as pd    # 导入 pandas 模块, 并设置别名为 pd, 用于数据处理

# 读取文件内容
with open("BeginnerGuideToPython.txt", encoding="utf-8") as f:
    content = f.read()
# print(content)

# 使用正则表达式分割内容并提取单词
words = re.split(r"[\s?!\.;,()/]+", content)

# 将单词转换为 Pandas Series 对象
word_series = pd.Series(words)
# print(word_series)

# 统计频率最高的前 20 个单词及其出现次数
top_20_words = word_series.value_counts()[:20]

# 打印结果
print(top_20_words)