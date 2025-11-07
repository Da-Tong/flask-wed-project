from flask import Flask

# 初始化Flask应用
app = Flask(__name__)

# 定义网页访问路由，浏览器打开网址会执行此函数
@app.route('/')
def run_my_project():
    # 这里替换成你的Python项目核心功能（如数据处理、调用其他脚本等）
    return "我的Python项目已成功转为Web应用！"

# 本地测试用（部署到Vercel时会自动忽略）
if __name__ == '__main__':
    app.run(debug=True)