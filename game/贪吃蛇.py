import tkinter as tk
import random

# --- 游戏参数与常量 ---
# 定义颜色和字体等 UI 常量，方便统一修改
bg_color, text_color = "#2c3e50", "#ecf0f1"
snake_head_color, snake_body_color, food_color = "#1abc9c", "#16a085", "#e74c3c"
size, speed, font = 20, 250, "Arial"
# 使用字典进行方向管理，dx, dy 代表 x, y 坐标的变化量。代码更简洁高效。
# 例如 "Up" 对应 y 坐标减 1，x 坐标不变。
directions = {"Up": (0, -1), "Down": (0, 1), "Left": (-1, 0), "Right": (1, 0)}
# 预先定义好每个方向的相反方向，用于防止 180 度掉头
opposites = {"Up": "Down", "Down": "Up", "Left": "Right", "Right": "Left"}

# --- 游戏状态变量 ---
# 这些是全局变量，用于追踪游戏的实时状态
snake, food, direction = [], (), "Right"  # 蛇的身体坐标、食物坐标和当前方向
score, after_id = 0, None  # 分数和 Tkinter 的 after 循环 ID
game_started, game_over, direction_lock = False, False, False  # 游戏状态标志位

# --- 核心函数 ---
def reset_game(start_direction="Right"):
    """ 一个函数负责初始化和重置所有游戏状态。
    无论是初次启动还是点击按钮重启，都调用此函数。
    """
    global snake, food, direction, score, after_id, game_started, game_over, direction_lock
    # 如果存在上一个游戏循环，则取消它，防止多个循环并存
    if after_id:
        root.after_cancel(after_id)
    # 隐藏“重新开始”按钮
    restart_button.place_forget()
    # 重置游戏核心变量
    snake, score, direction = [(100, 100)], 0, start_direction
    game_started, game_over = True, False
    direction_lock = True  # 核心：立即上锁，防止游戏启动瞬间的按键竞争 bug
    # 更新 UI 显示
    score_label.config(text=f"分数: {score}")
    generate_food()
    # 核心：使用 after(0, ...) 预约第一次移动。
    # 这可以确保所有初始化状态都已更新完毕，游戏循环才安全开始，从而避免启动时的时序 bug。
    root.after(0, move_snake)

def generate_food():
    """生成食物，并确保新生成的位置不与蛇的身体重叠"""
    global food
    while True:
        # 在 20x20 的网格内随机生成一个坐标
        food = (random.randint(0, 19) * size, random.randint(0, 19) * size)
        # 如果新位置不在蛇身上，则生成成功，跳出循环
        if food not in snake:
            break

def move_snake():
    """游戏主循环：负责移动蛇、检测碰撞、处理逻辑"""
    global food, score, after_id, game_over, direction_lock
    # 如果游戏结束，则停止一切活动
    if game_over:
        return
    # 在蛇的每次移动前，解锁方向，允许玩家输入下一次移动的指令
    direction_lock = False
    # --- 计算新蛇头的位置 ---
    x, y = snake[0]  # 获取当前蛇头的坐标
    dx, dy = directions[direction]  # 从字典中获取方向对应的坐标变化量
    new_head = (x + dx * size, y + dy * size)  # 计算出新蛇头的坐标
    # --- 碰撞检测 ---
    if (new_head[0] < 0 or new_head[0] >= 400 or  # 检测是否撞到左右墙壁
            new_head[1] < 0 or new_head[1] >= 400 or  # 检测是否撞到上下墙壁
            new_head in snake):  # 检测是否撞到自己的身体
        game_over = True  # 发生碰撞，游戏结束
        draw()  # 调用 draw 来显示结束画面
        return
    # --- 更新蛇的位置 ---
    snake.insert(0, new_head)  # 将新蛇头添加到列表的最前面
    # 判断是否吃到食物
    if new_head == food:
        score += 10  # 增加分数
        score_label.config(text=f"分数: {score}")  # 更新分数显示
        generate_food()  # 重新生成一个新食物
    else:
        snake.pop()  # 如果没吃到食物，则移除蛇尾，保持身体长度不变
    draw()  # 重新绘制游戏画面
    after_id = root.after(speed, move_snake)  # 预约下一次移动，形成游戏循环

def change_dir(event):
    """处理所有的键盘输入事件"""
    global direction, direction_lock
    key = event.keysym  # 获取按下的键名，如 "Up", "Left"
    # 忽略非方向键的输入
    if key not in directions:
        return
    # 如果游戏未开始或已结束，按方向键则开始新游戏
    if not game_started or game_over:
        reset_game(key)
    # 如果游戏正在进行中，并且方向锁是开的，并且新方向不是当前方向的反方向
    elif not direction_lock and key != opposites.get(direction):
        direction = key  # 更新方向
        direction_lock = True  # 立即上锁，防止在一帧内多次改变方向

def draw():
    """根据游戏的当前状态，绘制所有界面元素"""
    canvas.delete("all")  # 绘制前先清空画布
    # 游戏进行中：绘制蛇和食物
    if game_started and not game_over:
        # 使用 *food 参数解包，等效于 canvas.create_oval(food[0], food[1], ...)
        canvas.create_oval(*food, food[0] + size, food[1] + size, fill=food_color, outline=bg_color)
        # 绘制蛇头
        canvas.create_rectangle(*snake[0], snake[0][0] + size, snake[0][1] + size, fill=snake_head_color, outline=bg_color)
        # 绘制蛇身
        for x, y in snake[1:]:
            canvas.create_rectangle(x, y, x + size, y + size, fill=snake_body_color, outline=bg_color)
    # 游戏未开始：显示欢迎信息
    elif not game_started:
        canvas.create_text(200, 200, text="按任意方向键开始游戏", font=(font, 16, "bold"), fill=text_color)
    # 游戏已结束：显示结束信息和重启按钮
    elif game_over:
        canvas.create_text(200, 180, text=f"游戏结束!\n 最终得分: {score}", font=(font, 18, "bold"), fill=text_color, justify="center")
        # 使用 place 将按钮精确定位在画布中央
        restart_button.place(relx=0.5, rely=0.55, anchor=tk.CENTER)

# --- 界面设置和主循环 ---
root = tk.Tk()  # 创建主窗口
root.title("贪吃蛇 - 精简注释版")
root.config(bg=bg_color)
root.resizable(False, False)  # 禁止调整窗口大小

# 创建顶部的分数标签
score_label = tk.Label(root, text="分数: 0", font=(font, 16, "bold"), bg=bg_color, fg=text_color)
score_label.pack(pady=5)

# 创建游戏画布
canvas = tk.Canvas(root, width=400, height=400, bg=bg_color, highlightthickness=0)
canvas.pack(padx=10, pady=(0, 10))

# 创建“重新开始”按钮，但此时不显示它
restart_button = tk.Button(root, text="重新开始", font=(font, 14, "bold"), bg=snake_head_color, fg=text_color,
                           command=reset_game, relief=tk.FLAT, activebackground=snake_body_color,
                           activeforeground=text_color, padx=20, pady=5)

# 将键盘事件绑定到整个主窗口，确保全局响应
root.bind("<KeyPress>", change_dir)

# 绘制初始界面（"按任意方向键开始游戏"）
draw()

# 启动 Tkinter 的事件循环，让程序运行起来
root.mainloop()