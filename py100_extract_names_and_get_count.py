"""
Python入门习题第100练：中文文本人名提取与频率统计

需求：从 鹿鼎记.txt 文件中提取所有人名，并统计这些人名出现的频率，打印出现频率最高的前20个人名。
"""
import jieba.posseg as posseg    # 导入 jieba.posseg 模块，用于分词和词性标注
import pandas as pd                    # 导入 pandas 模块，用于数据处理

# # 示例文本
# content = "张三跟李四说：'你快去找王红玩！'"

# 读取文件内容
with open("鹿鼎记.txt", encoding="utf-8") as f:
    # 定义变量保存读取到的所有数据
    content = ""
    # 持续读取，直到为''为止
    while True:
        # 以行的方式读取
        text = f.readline()
        # 如果读取到的内容为空字符
        if text == "":
            # 退出循环
            break
        # 将读取到的内容拼接到 content中
        content = content + text

# 定义列表保存提取到的人名
words = []

# 对文本进行分词和词性标注
for word, flag in posseg.cut(content):
    # print(word, flag)
    # 判断词性是否为人名
    if flag == "nr":
        # 将人名添加到列表
        words.append(word)

# 统计人名出现的频率，并打印频率最高的前二十个
print(pd.Series(words).value_counts()[:20])