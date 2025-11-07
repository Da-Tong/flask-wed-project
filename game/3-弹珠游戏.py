import tkinter as tk
import random

# --- 游戏参数与常量 ---
BG_COLOR, TEXT_COLOR = "#1c1c1c", "#ecf0f1"
PADDLE_COLOR, BALL_COLOR = "#3498db", "#e74c3c"
BRICK_COLORS = ["#1abc9c", "#2ecc71", "#f1c40f", "#e67e22", "#9b59b6"]
FONT = "Arial"
PADDLE_WIDTH, PADDLE_HEIGHT = 100, 15
BALL_RADIUS = 10

# --- 游戏状态变量 ---
score, lives = 0, 3
ball_dx, ball_dy = 2, -2
bricks = []
game_running, game_paused = False, False
# paddle变量在setup_game中创建
paddle, ball = None, None

# --- 核心函数 ---

def setup_game():
    """初始化和重置游戏，创建所有游戏元素"""
    global score, lives, game_running, game_paused, ball_dx, ball_dy, paddle, ball
    score, lives = 0, 3
    game_running, game_paused = True, False
    ball_dx, ball_dy = random.choice([-2, 2]), -2

    update_score_display()
    canvas.delete("all")
    info_label.config(text="")

    # 创建挡板、小球和砖块
    paddle = canvas.create_rectangle(150, 370, 150 + PADDLE_WIDTH, 370 + PADDLE_HEIGHT, fill=PADDLE_COLOR, outline=PADDLE_COLOR)
    ball = canvas.create_oval(190, 350, 190 + BALL_RADIUS * 2, 350 + BALL_RADIUS * 2, fill=BALL_COLOR, outline=BALL_COLOR)
    bricks.clear()
    for row in range(5):
        for col in range(8):
            x1, y1 = col * 50, row * 25 + 20
            brick = canvas.create_rectangle(x1, y1, x1 + 50, y1 + 25, fill=random.choice(BRICK_COLORS), outline=BG_COLOR, width=2)
            bricks.append(brick)
    game_loop()

def game_loop():
    """游戏主循环，负责移动小球和检测碰撞"""
    if not game_running or game_paused:
        return

    move_ball()
    check_collisions()
    if game_running:
        root.after(10, game_loop)

def move_ball():
    """移动小球"""
    canvas.move(ball, ball_dx, ball_dy)

def check_collisions():
    """全面的碰撞检测"""
    global ball_dx, ball_dy, score, lives, game_running

    ball_pos = canvas.coords(ball)
    x1, y1, x2, y2 = ball_pos

    if x1 <= 0 or x2 >= 400: ball_dx = -ball_dx
    if y1 <= 0: ball_dy = -ball_dy

    if y2 >= 400: # 小球掉落
        lives -= 1
        update_score_display()
        if lives > 0:
            toggle_pause(None) # 暂停游戏
            canvas.coords(paddle, 150, 370, 150 + PADDLE_WIDTH, 370 + PADDLE_HEIGHT)
            canvas.coords(ball, 190, 350, 190 + BALL_RADIUS * 2, 350 + BALL_RADIUS * 2)
        else:
            game_over("游戏结束！")
        return

    # 检测与挡板的碰撞
    paddle_pos = canvas.coords(paddle)
    if x2 >= paddle_pos[0] and x1 <= paddle_pos[2] and y2 >= paddle_pos[1] and y1 < paddle_pos[3]:
        ball_dy = -abs(ball_dy)
        # 根据击中位置改变小球x方向，增加操控感
        ball_center_x = (x1 + x2) / 2
        paddle_center_x = (paddle_pos[0] + paddle_pos[2]) / 2
        ball_dx = (ball_center_x - paddle_center_x) / 10

    # 检测与砖块的碰撞
    overlapping_items = canvas.find_overlapping(*ball_pos)
    for item in overlapping_items:
        if item in bricks:
            bricks.remove(item)
            canvas.delete(item)
            score += 10
            ball_dy = -ball_dy # 简单的反弹逻辑
            update_score_display()
            if not bricks:
                game_over("恭喜你，获得了胜利！")
            break

def move_paddle(event):
    """根据鼠标位置移动挡板"""
    # 只有在游戏运行且未暂停时才移动挡板
    if game_running and not game_paused:
        x = event.x
        if x < PADDLE_WIDTH / 2: x = PADDLE_WIDTH / 2
        if x > 400 - PADDLE_WIDTH / 2: x = 400 - PADDLE_WIDTH / 2
        canvas.coords(paddle, x - PADDLE_WIDTH / 2, 370, x + PADDLE_WIDTH / 2, 370 + PADDLE_HEIGHT)


def update_score_display():
    """更新分数和生命值"""
    score_label.config(text=f"分数: {score} | 生命: {lives}")

def game_over(message):
    """处理游戏结束逻辑"""
    global game_running
    game_running = False
    info_label.config(text=f"{message}\n点击鼠标左键重新开始")

def on_click(event):
    """处理鼠标点击事件，用于开始/重启游戏"""
    if not game_running:
        setup_game()

def toggle_pause(event):
    """切换游戏的暂停/继续状态"""
    global game_paused
    if game_running:
        game_paused = not game_paused
        info_label.config(text="游戏暂停" if game_paused else "")
        if not game_paused:
            game_loop()

# --- 界面设置和主循环 ---
root = tk.Tk()
root.title("打砖块 (优化版)")
root.config(bg=BG_COLOR)
root.resizable(False, False)

score_label = tk.Label(root, text="", font=(FONT, 14), bg=BG_COLOR, fg=TEXT_COLOR)
score_label.pack(pady=5)
info_label = tk.Label(root, text="", font=(FONT, 18, "bold"), bg=BG_COLOR, fg=TEXT_COLOR)
info_label.place(relx=0.5, rely=0.5, anchor=tk.CENTER)

canvas = tk.Canvas(root, width=400, height=400, bg=BG_COLOR, highlightthickness=0)
canvas.pack(padx=10, pady=(0, 10))

# --- 事件绑定 ---
# 【重要优化】将点击事件绑定到整个窗口，任何位置点击都能开始游戏
root.bind("<Button-1>", on_click)
canvas.bind("<Motion>", move_paddle)
root.bind("<space>", toggle_pause)

# 初始化显示
update_score_display()
game_over("点击鼠标左键开始")

root.mainloop()