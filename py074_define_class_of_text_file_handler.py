"""
Python入门习题第74练：定义文本文件处理类

需求：定义一个名为 TextFileHandler 的类，该类支持文本文件的读取和写入功能。
"""


# 定义文本文件处理类
class TextFileHandler:
    """用于处理文本文件的读取和写入操作"""
    def __init__(self, file_path):
        """初始化 TextFileHandler 对象"""
        self.file_path = file_path   # 文本文件路径

    def read_file(self):
        """
        作用：读取文本文件内容。

        参数：无

        返回值：读取到的内容。如果文件不存在，返回 "文件不存在"
        """
        try:
            # 读取文件内容
            with open(self.file_path, "r", encoding="utf-8") as f:
                content = f.read()
        except FileNotFoundError:
            # 如果文件不存在，捕获异常并返回 "文件不存在！"
            return "文件不存在！"
        else:
            # 返回读取到的内容
            return content

    def write_file(self, content):
        """
        作用：将内容写入文本文件。

        参数：content(要写入的内容)

        返回值：无
        """
        # 往文件追加内容
        with open(self.file_path, "a", encoding="utf-8") as f:
            f.write(content + "\n")   # 追加内容并换行


# 示例使用
handler = TextFileHandler("example.txt")

# 往文件写入内容
handler.write_file("Hello BingBing!")
handler.write_file("Hello 美女!")

# 读取文件内容
print(handler.read_file())