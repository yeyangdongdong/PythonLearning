"""
Python入门习题第49练：随机生成验证码

需求：编写一个程序，该程序能够根据用户指定的长度随机生成一个验证码（可包含大小写英文字母以及数字）。
"""
import random    # 导入 random 模块，用于生成随机数
import string    # 导入 string 模块，用于获取字符集


# 获取用户输入的长度，并将其转换为整型
length = int(input("请输入你想要的验证码长度："))

# 定义验证码中可能包含的字符集
# string.ascii_letters 包含所有大小写英文字母
# string.digits        包含所有数字
characters = string.ascii_letters + string.digits
# print(characters)

# 定义一个变量保存验证码，初始值为空(字符)
verify_code = ""

# 循环指定次数
for i in range(length):
    # 将当前随机生成的一个字符拼接到验证码中
    verify_code += random.choice(characters)

# 打印结果
print(f"生成的验证码是：{verify_code}")