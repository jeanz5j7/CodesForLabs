import turtle

# 设置画布
screen = turtle.Screen()
screen.title("信封")
screen.bgcolor("white")
screen.setup(width=600, height=600)

# 创建海龟对象
pen = turtle.Turtle()
pen.speed(2)  # 设置绘制速度
pen.pensize(5)  # 设置画笔粗细为5
pen.hideturtle()  # 隐藏画笔


# 信封尺寸
length = 400  # 长
width = 200  # 宽

# 计算信封四个角的坐标（以中心为原点）
# 左下角
x1 = -length / 2
y1 = -width / 2
# 右下角
x2 = length / 2
y2 = -width / 2
# 右上角
x3 = length / 2
y3 = width / 2
# 左上角
x4 = -length / 2
y4 = width / 2

# 移动到起始点
pen.penup()
pen.goto(x1, y1)
pen.pendown()

# 绘制信封边框
pen.goto(x2, y2)
pen.goto(x3, y3)
pen.goto(x4, y4)
pen.goto(x1, y1)

# 绘制信封封口（三角形）
pen.penup()
pen.goto(x4, y4)  # 左上角
pen.pendown()
pen.goto(0, 0)  # 右上角0
pen.goto(x3, y3)  # 回到左上角


turtle.done()

