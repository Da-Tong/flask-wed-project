import pygame
import sys
import math

# 1. 初始化和屏幕设置
pygame.init()
WIDTH, HEIGHT = 1000, 800
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("3D Wireframe Cube Renderer")
clock = pygame.time.Clock()

# 颜色
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
RED = (255, 0, 0)

# 2. 定义3D立方体的顶点 (Vertices)
# 立方体的8个顶点，每个顶点是一个(x, y, z)坐标
points = []
points.append([-1, -1, 1])  # 0
points.append([1, -1, 1])  # 1
points.append([1, 1, 1])  # 2
points.append([-1, 1, 1])  # 3
points.append([-1, -1, -1])  # 4
points.append([1, -1, -1])  # 5
points.append([1, 1, -1])  # 6
points.append([-1, 1, -1])  # 7

# 定义连接顶点的边 (Edges)
# 每条边由两个顶点的索引组成
edges = [
    (0, 1), (1, 2), (2, 3), (3, 0),  # 前面
    (4, 5), (5, 6), (6, 7), (7, 4),  # 后面
    (0, 4), (1, 5), (2, 6), (3, 7)  # 连接前后
]

# 旋转角度
angle_x = angle_y = angle_z = 0
scale = 150  # 缩放系数，让立方体看起来大一点
distance = 5  # 模拟观察者与物体的距离，用于透视投影


# 3. 核心：旋转和投影的函数
def rotate_point(point, axis, angle):
    """根据给定的轴和角度旋转一个点"""
    x, y, z = point
    rad_angle = math.radians(angle)
    cos_a = math.cos(rad_angle)
    sin_a = math.sin(rad_angle)

    if axis == 'x':
        y_new = y * cos_a - z * sin_a
        z_new = y * sin_a + z * cos_a
        return [x, y_new, z_new]
    elif axis == 'y':
        x_new = x * cos_a - z * sin_a
        z_new = x * sin_a + z * cos_a
        return [x_new, y, z_new]
    elif axis == 'z':
        x_new = x * cos_a - y * sin_a
        y_new = x * sin_a + y * cos_a
        return [x_new, y_new, z]


def project_point(point):
    """将3D点投影到2D屏幕上（透视投影）"""
    x, y, z = point
    # 透视投影的核心公式
    factor = distance / (distance - z)
    x_proj = x * factor * scale + WIDTH / 2
    y_proj = y * factor * scale + HEIGHT / 2
    return (x_proj, y_proj)


# 4. 主循环
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # 清屏
    screen.fill(BLACK)

    # 存储旋转和投影后的2D点
    projected_points = []

    # 对每个3D顶点进行处理
    for point in points:
        # 依次绕X, Y, Z轴旋转
        rotated = rotate_point(point, 'x', angle_x)
        rotated = rotate_point(rotated, 'y', angle_y)
        rotated = rotate_point(rotated, 'z', angle_z)

        # 将旋转后的3D点投影到2D屏幕
        projected = project_point(rotated)
        projected_points.append(projected)

        # 在顶点位置画一个小圆点
        pygame.draw.circle(screen, RED, (int(projected[0]), int(projected[1])), 4)

    # 根据边的定义，连接投影后的点
    for edge in edges:
        p1_index, p2_index = edge
        p1_proj = projected_points[p1_index]
        p2_proj = projected_points[p2_index]
        pygame.draw.line(screen, WHITE, p1_proj, p2_proj, 2)

    # 更新旋转角度，实现动画
    angle_x += 0.5
    angle_y += 0.5
    angle_z += 0.5

    # 更新显示
    pygame.display.flip()
    clock.tick(60)

# 5. 退出
pygame.quit()
sys.exit()