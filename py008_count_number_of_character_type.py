"""
Python入门习题第8练：统计字符类型个数

需求：输入一行字符，分别统计出其中英文字母、空格、数字和其它字符的个数。
"""
# 输入一行字符 ==> 输入函数 input
s = input("请输入一个字符串：")

# 定义变量保存英文字母字符个数
letters = 0
# 定义变量保存空格字符个数
space = 0
# 定义变量保存数字字符个数
digit = 0
# 定义变量保存其它字符个数
others = 0

# 遍历字符串
for c in s:
    # 判断字符是否是英文字母
    if c.isalpha():
        # 对应个数加 1
        letters += 1
    # 判断字符是否是空格
    elif c.isspace():
        # 对应个数加 1
        space += 1
    # 判断字符是否是数字
    elif c.isdigit():
        # 对应个数加 1
        digit += 1
    # 如果字符不属于上述任何一类，则视为其它字符
    else:
        # 对应个数加 1
        others += 1

# 打印统计结果
print(f"英文字母字符：{letters} 个，空格字符：{space} 个，数字字符：{digit} 个，其它字符：{others} 个。")








