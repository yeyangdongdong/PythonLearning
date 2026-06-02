"""
Python入门习题第50练：从指定范围随机选择3个不重复数字

需求：编写一个程序，该程序能够从用户指定的数字范围中随机选择 3 个不重复的数字。
"""
import random    # 导入 random 模块，用于生成随机数
# 获取用户输入并将其转换为整型
start = int(input("请输入开始范围数字："))
stop = int(input("请输入结束范围数字："))

# random.sample(population, k)：从指定的序列 population 中随机选择 k 个不重复的元素
random_sample = random.sample(range(start, stop+1), 3)

# 打印结果
print(random_sample)
