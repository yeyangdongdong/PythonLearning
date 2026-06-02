"""
Python入门习题第57练：数字猜谜游戏

需求：编写一个程序，实现数字猜谜游戏并测试反应速度。
该程序会生成一个 0 至 99 间的随机数字供用户猜测，通过实时反馈引导用户直至猜中。
同时，程序会记录用户的猜测耗时，并在游戏结束时提供表现反馈。
"""
import random    # 导入 random 模块，用于生成随机数
import time      # 导入 time 模块，用于处理时间相关的任务

# 生成一个 0 至 99 之间的随机整数
target_number = random.randint(0, 99)

# 定义变量保存游戏开始时间
start_time = time.time()

# 打印提示信息
print("欢迎来到数字猜谜游戏！")
print("我已经想好了一个 0 到 99 之间的数字，你能猜到它是什么吗？")

while True:
    try:
        # 获取用户输入并进行转换
        guess = int(input("请输入你的猜测："))
    except ValueError:
        print("请输入一个有效的数字！")
    else:
        # 判断用户猜测与目标数字的大小关系
        if guess < target_number:
            print("猜小了，再试一次吧！")
        elif guess > target_number:
            print("猜大了，继续加油！")
        else:
            # 定义变量保存猜中时的时间
            end_time = time.time()
            # 退出循环
            break

# 计算反应时间
reaciton_time = end_time - start_time

# 提供表现反馈
if reaciton_time < 5:
    print(f"恭喜你猜中了！你的反应时间非常快，只用了 {reaciton_time:.2f} 秒。")
elif reaciton_time < 10:
    print(f"猜中了！你的反应时间不错，用了 {reaciton_time:.2f} 秒。")
else:
    print(f"终于猜中了！你的反应时间是 {reaciton_time:.2f} 秒，下次争取更快哦！")