# 个人知识卡片管理系统

这是一个使用 Flask 搭建的 Python 网页项目，目前处于第 5 步：添加新增知识卡片功能。

## 当前功能

- 访问首页 `/`
- 显示“个人知识卡片管理系统”
- 首页展示多张模拟知识卡片
- 每张卡片包含标题、内容摘要、分类和标签
- 点击“查看详情”进入卡片详情页
- 详情页展示完整标题、内容、分类和标签
- 通过“新建卡片”页面添加临时知识卡片
- 表单包含标题、内容、分类和标签
- 使用 `base.html` 作为公共模板
- 添加简单导航栏和基础 CSS 样式
- 暂时不使用数据库

## 文件结构

```text
.
├── app.py
├── requirements.txt
├── static/
│   └── css/
│       └── style.css
└── templates/
    ├── base.html
    ├── card_detail.html
    ├── card_form.html
    └── index.html
```

- `app.py`：Flask 应用入口，定义首页路由。
- `templates/base.html`：公共页面模板，包含页面骨架和导航栏。
- `templates/index.html`：首页 HTML 模板，继承公共模板。
- `templates/card_detail.html`：知识卡片详情页模板。
- `templates/card_form.html`：新建知识卡片表单模板。
- `static/css/style.css`：页面样式文件。
- `requirements.txt`：项目依赖列表。

## 本地运行

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python app.py
```

启动后访问：

```text
http://127.0.0.1:5000/
```
