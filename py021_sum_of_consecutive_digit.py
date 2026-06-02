"""
Python入门习题第21练：计算连续数字串和

需求：编写一个程序，计算 a + aa + aaa + aaaa + ... 的值，其中 a 是一个数字，且加数的个数由键盘输入决定。例如，当 a = 2 且共有 5 个数相加时，表达式为 2 + 22 + 222 + 2222 + 22222。
"""
# 获取用户输入数据，并将其转换为整型
n = int(input("请输入加数的个数："))
a = int(input("请输入数字："))

# 定义变量保存当前项
current_term = 0

# 定义变量保存总和
result = 0

# 循环生成并累加每一项
for i in range(1, n+1):
    # print(i)
    # 生成当前项，例如当 a = 2， i = 3时，当前项：222
    current_term = current_term * 10 + a
    # 将当前项累加到总和
    result += current_term

# 打印结果
print("计算和为：", result)
