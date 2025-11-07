import tkinter as tk
import random

# 雪花的一些参数
SNOW_COUNT = 200  # 雪花的数量
SNOW_COLOR = "white"  # 雪花的颜色
SNOW_SHAPE = "❄"  # 雪花的形状 (也可以用小圆点 "*")
SNOW_MIN_SPEED = 1  # 最小垂直速度
SNOW_MAX_SPEED = 4  # 最大垂直速度


class Snowfall:
    def __init__(self, root):
        self.root = root
        # 设置窗口为无边框、置顶、透明
        self.root.overrideredirect(True)
        self.root.attributes("-topmost", True)
        # Windows系统下设置特定颜色为透明
        self.root.wm_attributes("-transparentcolor", "black")

        self.screen_width = self.root.winfo_screenwidth()
        self.screen_height = self.root.winfo_screenheight()

        # 设置窗口大小与屏幕一致
        self.root.geometry(f"{self.screen_width}x{self.screen_height}+0+0")
        self.root.configure(bg="black")  # 将背景设为黑色，以便透明化

        # 创建画布用于绘制雪花
        self.canvas = tk.Canvas(root, bg="black", highlightthickness=0)
        self.canvas.pack(fill=tk.BOTH, expand=True)

        # 存储所有雪花的信息
        self.snowflakes = []
        self.create_snowflakes()

        # 绑定ESC键用于退出程序
        self.root.bind("<Escape>", lambda e: self.root.destroy())

        # 开始动画
        self.animate()

    def create_snowflakes(self):
        """初始化所有雪花"""
        for _ in range(SNOW_COUNT):
            x = random.randrange(self.screen_width)
            y = random.randrange(self.screen_height)
            speed = random.randint(SNOW_MIN_SPEED, SNOW_MAX_SPEED)
            size = random.randint(10, 20)
            # 在画布上创建雪花文字
            flake_id = self.canvas.create_text(x, y, text=SNOW_SHAPE, fill=SNOW_COLOR, font=('Arial', size))
            self.snowflakes.append({'id': flake_id, 'speed': speed})

    def animate(self):
        """动画循环，移动雪花"""
        for flake in self.snowflakes:
            # 移动雪花
            self.canvas.move(flake['id'], 0, flake['speed'])

            # 获取当前位置
            x, y = self.canvas.coords(flake['id'])

            # 如果雪花飘出屏幕底部，则重置到顶部随机位置
            if y > self.screen_height:
                new_x = random.randrange(self.screen_width)
                # 将雪花移动到新位置（先移到0,0，再移到目标）
                self.canvas.coords(flake['id'], new_x, 0)

        # 每隔50毫秒刷新一次动画
        self.root.after(50, self.animate)


if __name__ == "__main__":
    root = tk.Tk()
    app = Snowfall(root)
    root.mainloop()