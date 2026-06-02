"""
Python入门习题第79练：计算目录下所有文件大小总和

需求：编写一个程序，计算当前工作目录下所有文件的大小总和，并将结果以千字节（KB）为单位进行打印。
"""
import os    # 导入 os 模块，用于文件和目录操作

# 获取文件大小
# print(os.path.getsize("BeginnerGuideToPython.txt"))   # 5180字节

# 定义变量保存所有文件的大小总和（单位：字节）
sum_size = 0

# 遍历当前目录下的所有文件和文件夹
for file in os.listdir():
    # print(file)
    # os.path.isfile(文件)：判断路径是否存在且为文件
    if os.path.isfile(file):
        # 获取文件大小并累加到总和
        sum_size += os.path.getsize(file)


# 将字节转换为千字节（1KB = 1024字节）
sum_size_kb = sum_size / 1024

# 打印结果，保留两位小数输出
print(f"当前工作目录下所有文件的大小总和：{sum_size_kb:.2f}")