"""
Python入门习题第18练：判断是否为闰年

需求：用户输入年份，判断该年份是否为闰年，并给出相应的输出结果。

闰年：
    1. 如果一个年份能被 4 整除但不能被 100 整除，那么它是闰年。
    2. 如果一个年份能被 400 整除，那么它也是闰年。
"""
# 获取用户输入的年份信息，并将其转换为整型
year = int(input("请输入年份："))

# 判断年份是否是闰年
# if year % 4 == 0 and year % 100 != 0:
#     print(f"{year} 年是闰年~")
# elif year % 400 == 0:
#     print(f"{year} 年是闰年~")
# else:
#     print(f"{year} 年不是闰年~")

if (year % 4 == 0 and year % 100 != 0) or year % 400 == 0:
    print(f"{year} 年是闰年~")
else:
    print(f"{year} 年不是闰年~")