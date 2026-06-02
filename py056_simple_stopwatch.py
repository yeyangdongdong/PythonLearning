"""
Python入门习题第56练：实现简单秒表

需求：编写一个程序，实现简单秒表功能。该程序在用户按下回车键后开始计时，在用户中断程序时停止计时。
"""
import time    # 导入 time 模块，用于处理时间相关的任务

# 打印提示信息
print("按下回车开始计时，中断程序则停止计时。")

# 等待用户按下回车键以开始计时
input("准备...")

# 定义变量保存计时开始时间
start_time = time.time()

# 打印消息表示计时已经开始
print('开始计时...')

try:
    # 无限循环，用于持续更新计时显示
    while True:
        # 计算经过的时间
        elapsed_time = time.time() - start_time
        # 使用格式化字符串来限制小数点后的位数，并覆盖上次输出
        print(f"\r计时：{elapsed_time:.0f} 秒", end="")
        # 暂停一秒以每秒更新一次显示
        time.sleep(1)
except KeyboardInterrupt:
    # 捕捉用户中断程序的信号
    # 定义变量保存计时结束时间
    end_time = time.time()
    # 计算总时间，并四舍五入到小数点后两位
    total_time = round(end_time - start_time, 2)
    # 打印计时结束的信息和总时间
    print(f"\n计时结束，总共时间为：{total_time} 秒")