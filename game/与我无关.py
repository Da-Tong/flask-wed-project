import tkinter as tk
import random

# 弹窗计数器
window_count = 0
# 最大弹窗数量（可自行调整）
MAX_WINDOWS = 300


def create_warm_tip():
    global window_count
    if window_count >= MAX_WINDOWS:
        return

    # 创建单个弹窗
    window = tk.Toplevel(root)
    # 获取屏幕宽高
    screen_width = root.winfo_screenwidth()
    screen_height = root.winfo_screenheight()

    # 随机窗口位置（确保显示在屏幕内）
    window_width = 250
    window_height = 60
    x = random.randrange(0, screen_width - window_width)
    y = random.randrange(0, screen_height - window_height)

    # 设置窗口标题、大小和位置
    window.title('温馨提示')
    window.geometry(f"{window_width}x{window_height}+{x}+{y}")

    # 图中对应的温馨文字列表
    tips = (
        '天天开心', '记得吃水果', '愿所有烦恼都消失',
        '我想你了', '天冷了，多穿衣服', '每天都要元气满满',
        '好好爱自己', '别熬夜', '早点休息',
        '期待下一次见面', '顺顺利利', '今天过得开心嘛',
        '保持好心情'
    )
    tip = random.choice(tips)

    # 图中对应的柔和背景色
    bg_colors = (
        'lightpink', 'skyblue', 'lightgreen', 'lavender',
        'lightyellow', 'plum', 'coral', 'bisque', 'aquamarine'
    )
    bg = random.choice(bg_colors)

    # 创建文字标签
    tk.Label(
        window,
        text=tip,
        bg=bg,
        font=('微软雅黑', 16),
        width=30,
        height=3
    ).pack()

    # 窗口置顶（显示在最上层）
    window.attributes('-topmost', True)
    window_count += 1


def auto_pop_tips(interval=300):
    # 定时创建弹窗（0.3秒一个）
    if window_count < MAX_WINDOWS:
        create_warm_tip()
        root.after(interval, auto_pop_tips, interval)
    else:
        print(f"已生成{MAX_WINDOWS}个弹窗，停止创建~")


# 创建主窗口（隐藏，仅作为弹窗的父容器）
root = tk.Tk()
root.withdraw()

# 启动弹窗
auto_pop_tips()
root.mainloop()