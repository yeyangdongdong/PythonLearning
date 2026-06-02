"""
Python入门习题第77练：读取学生成绩并统计最高分最低分平均分

需求：从 students_grade_file.txt 文件中读取学生的成绩数据，
并计算这些成绩中的最高分、最低分以及平均分(平均分需保留两位小数)。
"""
# 定义函数
def compute_scores():
    """
    作用：从文件中读取学生成绩，并计算最高分、最低分和平均分。

    参数：无

    返回值：包含最高分、最低分和平均分的元组
    """
    # 定义列表保存读取的所有成绩数据
    scores = []
    # 读取文件内容
    with open("students_grade_file.txt", encoding="utf-8") as f:
        # 遍历文件的每一行
        for line in f.readlines():
            # 去除每行末尾的换行符
            line = line[:-1]
            # 每行按照,分割
            line = line.split(",")
            # 提取成绩并转换为整数添加到列表
            scores.append(float(line[-1]))
    # print(scores)
    # 使用 max 函数计算最高分
    max_score = max(scores)

    # 使用 min 函数计算最低分
    min_score = min(scores)

    # 计算平均分并保留两位小数
    avg_score = round(sum(scores) / len(scores), 2)

    # 返回包含最高分、最低分和平均分的元组
    return max_score, min_score, avg_score


# 调用函数并接收返回值
max_score, min_scores, avg_score = compute_scores()
# 打印最高分、最低分和平均分
print(f"最高分：{max_score}，最低分：{min_scores}，平均分：{avg_score}")