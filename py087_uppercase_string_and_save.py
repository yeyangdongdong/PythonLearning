"""
Python入门习题第87练：字符串大写并保存至文件

需求：输入一个字符串数据，将其所有小写字母转换为大写字母，并将转换后的字符串保存到磁盘文件 test.txt 中。
"""
# 往文件写入内容
with open("test.txt", "w", encoding="utf-8") as f:
    # 接收用户输入并将其所有小写字母转换为大写
    uppercase_string = input("请输入一个字符串：").upper()
    # 写入到文件
    f.write(uppercase_string)