"""
Python入门习题第92练：文件中提取手机号码

需求：从 webpage_phone_numbers.txt 文件中提取并输出所有符合格式的中国手机号码。
"""
import re    # 导入 re 模块，用于正则表达式相关的操作

# 定义正则表达式模式，用于匹配中国手机号码
pattern = r"1[3-9]\d{9}"

# 读取文件内容
with open("webpage_phone_numbers.txt", encoding="utf-8") as f:
    file_content = f.read()

# 使用正则表达式查找所有匹配的手机号码
results = re.findall(pattern, file_content)

# 遍历 results 列表
for result in results:
    print(result)