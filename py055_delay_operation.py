"""
Python入门习题第55练：延时操作

需求：编写一个程序，该程序在暂停一秒后获取当前系统时间，并将其转换为 "YYYY-MM-DD HH:MM:SS" 格式的字符串进行打印。
"""
import time    # 导入 time 模块，用于处理时间相关的任务

# 获取当前系统时间，并将其转换为指定格式的字符串输出
print(time.strftime("%Y-%m-%d %H:%M:%S", time.localtime()))

# 使用 time.sleep() 将程序暂停执行指定的描述
time.sleep(1)  # 暂停 1 秒

# 获取当前系统时间，并将其转换为指定格式的字符串输出
print(time.strftime("%Y-%m-%d %H:%M:%S", time.localtime()))