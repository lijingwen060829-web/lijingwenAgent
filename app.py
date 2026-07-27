from flask import Flask, abort, redirect, render_template, request, url_for

# 创建 Flask 应用实例，__name__ 帮助 Flask 找到模板等项目资源
app = Flask(__name__)

# 暂时用 Python 列表模拟数据库，后续再替换成真正的 SQLite
KNOWLEDGE_CARDS = [
    {
        "id": 1,
        "title": "Python 函数基础",
        "summary": "函数可以把一段代码封装起来，方便重复使用，也能让程序结构更清晰。",
        "content": "函数是 Python 中组织代码的重要方式。我们可以用 def 定义函数，把一组相关步骤放在一起，需要时直接调用它。这样可以减少重复代码，也能让程序更容易阅读和维护。",
        "category": "Python",
        "tags": ["函数", "基础", "def"],
    },
    {
        "id": 2,
        "title": "Flask 路由入门",
        "summary": "路由负责把浏览器访问的地址和 Python 函数对应起来，是 Flask 项目的入口。",
        "content": "在 Flask 中，路由用 @app.route() 定义。比如 @app.route('/') 表示用户访问首页时，Flask 会执行下面对应的 Python 函数，并把函数返回的内容发送给浏览器。",
        "category": "Web 开发",
        "tags": ["Flask", "路由", "网页"],
    },
    {
        "id": 3,
        "title": "高效阅读笔记法",
        "summary": "阅读时先记录核心观点，再写下自己的理解，最后整理成可以复习的知识卡片。",
        "content": "做阅读笔记时，不建议整段照抄。可以先写下书中的核心观点，再用自己的话解释这个观点，最后补充一个真实例子。这样整理出来的知识卡片更容易复习，也更容易转化成自己的知识。",
        "category": "学习方法",
        "tags": ["阅读", "笔记", "复习"],
    },
]


def find_card(card_id):
    """根据卡片 id 查找卡片；找不到时返回 None。"""
    for card in KNOWLEDGE_CARDS:
        if card["id"] == card_id:
            return card
    return None


def get_next_card_id():
    """生成下一张卡片的 id；内存列表为空时从 1 开始。"""
    if not KNOWLEDGE_CARDS:
        return 1
    return max(card["id"] for card in KNOWLEDGE_CARDS) + 1


def split_tags(tags_text):
    """把用户输入的标签文本拆成列表，例如：Python, Flask。"""
    return [tag.strip() for tag in tags_text.split(",") if tag.strip()]


@app.route("/")
def index():
    """首页：显示模拟的知识卡片列表。"""
    return render_template("index.html", cards=KNOWLEDGE_CARDS)


@app.route("/cards/new", methods=["GET", "POST"])
def new_card():
    """新建卡片：GET 显示表单，POST 保存表单内容。"""
    if request.method == "POST":
        title = request.form.get("title", "").strip()
        content = request.form.get("content", "").strip()
        category = request.form.get("category", "").strip()
        tags = split_tags(request.form.get("tags", ""))

        new_card_data = {
            "id": get_next_card_id(),
            "title": title,
            "summary": content[:60] + ("……" if len(content) > 60 else ""),
            "content": content,
            "category": category or "未分类",
            "tags": tags,
        }
        KNOWLEDGE_CARDS.append(new_card_data)
        return redirect(url_for("index"))

    return render_template("card_form.html")


@app.route("/cards/<int:card_id>")
def card_detail(card_id):
    """详情页：显示单张知识卡片的完整内容。"""
    card = find_card(card_id)
    if card is None:
        abort(404)
    return render_template("card_detail.html", card=card)


if __name__ == "__main__":
    # debug=True 方便初学阶段开发：修改代码后会自动重启，并显示详细错误信息
    app.run(debug=True)
