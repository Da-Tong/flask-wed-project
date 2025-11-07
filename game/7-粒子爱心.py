import pygame
import math
import random

# 初始化pygame
pygame.init()

# 窗口设置
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("跳动的粒子爱心")

# 颜色定义
WHITE = (255, 255, 255)
PINK = (255, 105, 180)
LIGHT_PINK = (255, 179, 217)

# 粒子类
class Particle:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.size = random.randint(2, 4)  # 粒子大小随机
        self.speed_x = random.uniform(-0.5, 0.5)  # 水平速度
        self.speed_y = random.uniform(-0.5, 0.5)  # 垂直速度
        self.color = random.choice([PINK, LIGHT_PINK])  # 随机粉色系
        self.angle = random.uniform(0, 2 * math.pi)  # 用于跳动的角度
        self.amplitude = random.uniform(2, 5)  # 跳动幅度
        self.frequency = random.uniform(0.01, 0.03)  # 跳动频率

    def update(self):
        # 粒子微小随机运动（增加灵动性）
        self.x += self.speed_x
        self.y += self.speed_y

        # 跳动效果（基于正弦函数，模拟呼吸感）
        self.y += math.sin(self.angle) * self.amplitude
        self.angle += self.frequency

        # 边界反弹（防止粒子跑出窗口）
        if self.x < 0 or self.x > WIDTH:
            self.speed_x *= -1
        if self.y < 0 or self.y > HEIGHT:
            self.speed_y *= -1

    def draw(self, surface):
        pygame.draw.circle(surface, self.color, (int(self.x), int(self.y)), self.size)

# 生成爱心轮廓的点（基于数学公式）
def generate_heart_points(center_x, center_y, scale=20):
    points = []
    for t in range(0, 360):
        theta = math.radians(t)
        # 爱心极坐标公式
        r = scale * (16 * math.sin(theta) ** 3)
        x = center_x + r * math.cos(theta)
        y = center_y - r * math.sin(theta)  # 负号是因为pygame y轴向下
        points.append((x, y))
    return points

# 主程序
def main():
    clock = pygame.time.Clock()
    center_x, center_y = WIDTH // 2, HEIGHT // 2
    heart_points = generate_heart_points(center_x, center_y, scale=30)  # 调整scale改变爱心大小
    particles = []

    # 生成粒子（围绕爱心轮廓）
    for point in heart_points:
        for _ in range(3):  # 每个轮廓点生成3个粒子，增加密度
            particles.append(Particle(point[0], point[1]))

    running = True
    while running:
        # 控制帧率（60帧/秒，保证流畅）
        clock.tick(60)

        # 事件处理（关闭窗口、按ESC退出）
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    running = False

        # 填充背景（黑色，突出粒子）
        screen.fill((0, 0, 0))

        # 更新并绘制所有粒子
        for particle in particles:
            particle.update()
            particle.draw(screen)

        # 刷新屏幕
        pygame.display.flip()

    # 退出程序
    pygame.quit()

if __name__ == "__main__":
    main()