import pygame
import random
import sys

# 1. 游戏初始化和基本设置
pygame.init()

# 屏幕设置
screen_width = 1200  # 建议使用宽一点的屏幕
screen_height = 800
screen = pygame.display.set_mode((screen_width, screen_height))
pygame.display.set_caption("矩阵代码雨 - Matrix Digital Rain")

# 字体和颜色
font_size = 20
# 使用Pygame自带的默认字体，无需外部字体文件
font = pygame.font.Font(None, font_size)
BACKGROUND_COLOR = (0, 0, 0)  # 纯黑背景
MAIN_GREEN = (0, 255, 0)  # 主要的绿色
LIGHT_GREEN = (200, 255, 200)  # 用于高亮的亮绿色

# 游戏时钟
clock = pygame.time.Clock()

# 可用的字符集 (片假名，有黑客帝国那味儿)
KATAKANA_CHARS = "アイウエオカキクケコサシスセソタチツテトナニヌネノハヒフヘホマミムメモヤユヨラリルレロワヲン"


# 2. 定义一个“字符流”类，这是代码雨的核心
class Stream:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.speed = random.randint(5, 15)
        self.symbols = []
        self.stream_length = random.randint(10, 30)  # 每个流的长度不同
        self._generate_symbols()

    def _generate_symbols(self):
        # 为流生成一组随机字符
        for i in range(self.stream_length):
            symbol = {
                'char': random.choice(KATAKANA_CHARS),
                'pos_y': self.y - i * font_size,
                'is_head': i == 0  # 判断是否是“领头”的那个字符
            }
            self.symbols.append(symbol)

    def update_and_draw(self):
        # 更新每个字符的位置并绘制它们
        self.y += self.speed
        if self.y > screen_height + self.stream_length * font_size:
            # 如果整个流都移出屏幕，则重置回顶部
            self.y = 0
            self.speed = random.randint(5, 15)

        for i, symbol in enumerate(self.symbols):
            # 更新y坐标
            symbol['pos_y'] += self.speed

            # 绘制字符
            if symbol['pos_y'] < screen_height:
                char_render = None
                if symbol['is_head']:
                    # 领头的字符用亮绿色
                    char_render = font.render(symbol['char'], True, LIGHT_GREEN)
                else:
                    # 后面的字符用普通绿色，并且有渐隐效果
                    # 通过索引i来计算透明度，离头部越远越暗
                    fade_factor = max(0, 255 - i * (255 // self.stream_length))
                    color = (0, fade_factor, 0)
                    char_render = font.render(symbol['char'], True, color)

                screen.blit(char_render, (self.x, symbol['pos_y']))

            # 每隔一段时间随机改变一下字符，让它看起来在“跳动”
            if random.random() > 0.98:
                symbol['char'] = random.choice(KATAKANA_CHARS)


# 3. 创建多个字符流实例
streams = []
for i in range(screen_width // font_size):
    stream = Stream(x=i * font_size, y=random.randint(-screen_height, 0))
    streams.append(stream)

# 4. 游戏主循环
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
            running = False

    # 渲染/绘制
    # 绘制一个有透明度的黑色矩形，以制造“拖尾”效果
    s = pygame.Surface((screen_width, screen_height))
    s.set_alpha(30)  # 透明度越低，拖尾越长
    s.fill(BACKGROUND_COLOR)
    screen.blit(s, (0, 0))

    # 更新和绘制所有的字符流
    for stream in streams:
        stream.update_and_draw()

    # 更新显示
    pygame.display.flip()

    # 控制刷新率
    clock.tick(60)

# 5. 游戏结束
pygame.quit()
sys.exit()