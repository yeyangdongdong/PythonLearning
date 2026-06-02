"""
Python入门习题第85练：统计项目受欢迎度

需求：从 student_like.txt 文件中读取学生喜欢的项目列表，并统计各个项目的受欢迎程度（即被多少学生喜欢）。
"""
# 定义字典保存每个项目的名称及其受欢迎程度
like_count = {}

# 读取文件内容
with open("student_like.txt", encoding="utf-8") as f:
    # 遍历文件的每一行
    for line in f.readlines():
        # 去除每行末尾的换行符
        line = line[:-1]
        # 根据空格分割每行
        name, likes = line.split(" ")
        # 根据逗号分割项目列表字符串
        like_list = likes.split(",")
        # print(like_list)
        # 遍历项目列表中的每一个项目
        for like in like_list:
            # 判断项目是否不存在于字典中
            if like not in like_count:
                # 添加到字典，并初始化为 1
                like_count[like] = 1
            else:
                # 存在，则将该项目的喜欢次数加 1
                like_count[like] += 1

# 打印结果
print(like_count)