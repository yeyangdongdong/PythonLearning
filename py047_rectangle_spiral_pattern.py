"""
Python入门习题第47练：绘制矩形螺旋图案

需求：请使用 Python 的 tkinter 库来创建一个图形界面，并在其中绘制一个由矩形组成的螺旋形图案。
"""
from tkinter import *    # 导入 tkinter 模块，用于创建图形用户界面

# 创建一个 Canvas 组件，用于绘制图形，并设置宽度和高度均为 400 像素，背景颜色为白色
canvas = Canvas(width=400, height=400, bg="white")
# 使用 pack 布局管理器将 Canvas 组件添加到窗口中，并设置其扩展和填充属性以便填满整个窗口
canvas.pack(expand=True, fill=BOTH)

# 初始化第一个矩形的左上角坐标
x0, y0 = 163, 163

# 初始化第一个矩形的右下角坐标
x1, y1 = 175, 175   # 矩形的高度、宽度均为 12 像素

# 绘制 19 个矩形，形成螺旋形图案
for i in range(19):
    # 使用 create_rectangle 方法绘制矩形，其参数分别代表矩形的左上角和右下角坐标
    canvas.create_rectangle(x0, y0, x1, y1)
    # 更新坐标以形成螺旋效果
    # 更新左上角坐标，每次向左上方移动 5 个像素
    x0 -= 5
    y0 -= 5
    # 更新右下角坐标，每次向右下方移动 5 个像素
    x1 += 5
    y1 += 5


# 进入 tkinter 的主事件循环，保持窗口打开状态并响应用户操作
mainloop()