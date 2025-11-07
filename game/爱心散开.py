import tkinter as tk
import random
import threading
import time
import math

# 全局变量：记录已生成的弹窗窗口，用于统一控制分散
all_windows = []
# 全局锁：避免多线程操作全局列表时出现冲突
window_lock = threading.Lock()


def generate_heart_points(num_points=200):
    """生成爱心形状的坐标点"""
    points = []
    for i in range(num_points):
        t = (i / num_points) * 2 * math.pi
        x = 16 * (math.sin(t) ** 3)
        y = -(13 * math.cos(t) - 5 * math.cos(2 * t) - 2 * math.cos(3 * t) - math.cos(4 * t))
        points.append((x, y))
    return points


def get_random_screen_pos(screen_width, screen_height, window_width=200, window_height=50):
    """生成屏幕内的随机坐标（避免弹窗超出屏幕）"""
    pos_x = random.randint(0, screen_width - window_width)
    pos_y = random.randint(0, screen_height - window_height)
    return pos_x, pos_y


def show_warm_tip(x, y, screen_width, screen_height):
    window = tk.Tk()
    window_width = 200
    window_height = 50
    scale = min(screen_width, screen_height) / 40

    # 第一步：显示在爱心位置
    pos_x = int(screen_width / 2 + x * scale - window_width / 2)
    pos_y = int(screen_height / 2 + y * scale - window_height / 2)
    # 确保弹窗不超出屏幕
    pos_x = max(0, min(pos_x, screen_width - window_width))
    pos_y = max(0, min(pos_y, screen_height - window_height))

    window.title('Warm Tip')
    window.geometry(f"{window_width}x{window_height}+{pos_x}+{pos_y}")

    # 已添加你提供的所有提示语，整合为完整列表
    TIPS = [
        "日日是好日", "福运常相伴", "喜乐常相随", "未来皆可期", "岁岁无忧愁",
        "生活多暖阳", "万事顺意行", "平安伴一生", "顺心又顺意", "常笑无烦忧", "福禄皆满堂",
        "日子皆温柔", "好运常围绕", "余生皆安好", "事事皆如愿", "岁岁常安康", "前路多繁花", "生活皆明朗",
    ]
    bg_color = [
        'lightpink', 'mistyrose', 'lavenderblush', 'pink', 'hotpink',
        'salmon', 'plum', 'violet', 'orchid', 'thistle',
    ]

    tip = random.choice(TIPS)
    bg = random.choice(bg_color)

    # 构建弹窗布局：提示语+关闭按钮（横向排列）
    frame = tk.Frame(window, bg=bg)
    frame.pack(fill=tk.BOTH, expand=True)

    # 提示语标签
    label = tk.Label(
        frame,
        text=tip,
        bg=bg,
        font=('Microsoft YaHei', 11),
        width=20
    )
    label.pack(side=tk.LEFT, padx=5, pady=5)

    # 关闭按钮（点击立即关闭当前弹窗）
    close_btn = tk.Button(
        frame,
        text='×',
        bg='white',
        fg='red',
        borderwidth=0,
        font=('Arial', 10, 'bold'),
        width=2,
        command=lambda: [window.destroy(), all_windows.remove(window) if window in all_windows else None]
        # 优化：避免移除不存在的窗口报错
    )
    close_btn.pack(side=tk.RIGHT, padx=5, pady=5)
    # 按钮 hover 效果（优化体验）
    close_btn.bind('<Enter>', lambda e: close_btn.config(bg='red', fg='white'))
    close_btn.bind('<Leave>', lambda e: close_btn.config(bg='white', fg='red'))

    window.attributes('-topmost', True)
    try:
        window.overrideredirect(True)
    except:
        pass

    # 将当前窗口加入全局列表（加锁保护）
    with window_lock:
        all_windows.append(window)

    # 关键修改：改回 60000 毫秒（1分钟）后自动关闭弹窗
    window.after(30000, lambda: [window.destroy(), all_windows.remove(window) if window in all_windows else None])
    window.mainloop()


def check_heart_complete_and_spread(total_points, screen_width, screen_height, delay_after_complete=2):
    """检查所有弹窗是否生成完毕（爱心成型），成型后延迟指定时间再统一分散"""
    while True:
        with window_lock:
            # 当全局窗口数量等于预设弹窗数量，说明爱心完全成型
            if len(all_windows) == total_points:
                # 成型后延迟 N 秒（默认2秒，可调整），让用户看清爱心
                time.sleep(delay_after_complete)
                # 遍历所有窗口，统一移动到随机位置
                for window in all_windows:
                    new_pos_x, new_pos_y = get_random_screen_pos(screen_width, screen_height)
                    window.geometry(f"200x50+{new_pos_x}+{new_pos_y}")
                break
        # 每0.1秒检查一次，避免占用过多资源
        time.sleep(0.1)


def main():
    temp_window = tk.Tk()
    screen_width = temp_window.winfo_screenwidth()
    screen_height = temp_window.winfo_screenheight()
    temp_window.destroy()

    total_points = 200  # 弹窗数量（即爱心点数，可调整）
    heart_points = generate_heart_points(total_points)

    # 启动线程：检查爱心是否成型，成型后统一分散
    spread_thread = threading.Thread(
        target=check_heart_complete_and_spread,
        args=(total_points, screen_width, screen_height, 2)  # 最后一个参数是爱心成型后的停留时间（秒）
    )
    spread_thread.start()

    # 生成所有弹窗（组成爱心）
    threads = []
    for _, (x, y) in enumerate(heart_points):
        t = threading.Thread(target=show_warm_tip, args=(x, y, screen_width, screen_height))
        threads.append(t)
        t.start()
        time.sleep(0.08)  # 弹窗生成速度（值越小越快，避免过小导致卡顿）


if __name__ == "__main__":
    main()