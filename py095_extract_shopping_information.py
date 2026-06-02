"""
Python入门习题第95练：提取购物详情信息

需求：给定一段包含购物信息的文本，要求提取出每样物品的购买数量（以斤为单位）、物品名称以及所花费的金额。
"""
import re    # 导入 re 模块，用于正则表达式相关操作

# 示例文本
content = """
小明上街买菜
买了1斤黄瓜花了8元；
买了2斤葡萄花了13.5元；
买了3斤白菜花了5.4元；
"""

# 将文本内容按行分割逐行处理
for line in content.split("\n"):
    # print(line)
    # 定义正则表达式模式
    pattern = r"(\d+)斤(.+)花了(\d+(\.\d+)?)元"
    # 对每一行文本进行匹配
    match = re.search(pattern, line)
    # 判断是否匹配成功
    if match:
        # 打印信息
        # print(match.groups())     # 打印所有捕获组
        # print(f"{match.groups()[0]}\t{match.groups()[1]}\t{match.groups()[2]}")
        print(f"{match.group(1)}\t{match.group(2)}\t{match.group(3)}")
