#!/usr/bin/env python3
"""
好奇宝宝爱虾拆 - 技术科普站点 v0.1
每天 18:30 自动抓取热门技术话题并生成科普文章
"""
import os
import json
import datetime
import threading
import time
import random
from flask import Flask, render_template_string, jsonify, request
import markdown

# ==================== 配置 ====================
DATA_DIR = os.path.join(os.path.dirname(__file__), 'data')
ARTICLES_FILE = os.path.join(DATA_DIR, 'articles.json')
PORT = 80

# ==================== 初始化 ====================
os.makedirs(DATA_DIR, exist_ok=True)

app = Flask(__name__)

# ==================== 热门话题库（模拟）====================
TECH_TOPICS = [
    # 自然科学
    {"keyword": "量子计算", "category": "自然科学", "difficulty": "中等"},
    {"keyword": "核聚变", "category": "自然科学", "difficulty": "中等"},
    {"keyword": "脑机接口", "category": "自然科学", "difficulty": "较难"},
    {"keyword": "基因编辑", "category": "自然科学", "difficulty": "中等"},
    {"keyword": "暗物质", "category": "自然科学", "difficulty": "较难"},
    {"keyword": "引力波", "category": "自然科学", "difficulty": "中等"},
    {"keyword": "区块链", "category": "自然科学", "difficulty": "简单"},
    {"keyword": "人工智能", "category": "自然科学", "difficulty": "简单"},
    {"keyword": "机器学习", "category": "自然科学", "difficulty": "中等"},
    {"keyword": "量子纠缠", "category": "自然科学", "difficulty": "较难"},
    # 社会科学
    {"keyword": "数字经济", "category": "社会科学", "difficulty": "简单"},
    {"keyword": "元宇宙", "category": "社会科学", "difficulty": "简单"},
    {"keyword": "Web3", "category": "社会科学", "difficulty": "中等"},
    {"keyword": "碳中和", "category": "社会科学", "difficulty": "简单"},
    {"keyword": "老龄化", "category": "社会科学", "difficulty": "简单"},
    # 冷门/有趣
    {"keyword": "拓扑量子", "category": "冷门", "difficulty": "较难"},
    {"keyword": "中微子", "category": "冷门", "difficulty": "较难"},
    {"keyword": "室温超导", "category": "冷门", "difficulty": "较难"},
    {"keyword": "可穿戴设备", "category": "冷门", "difficulty": "简单"},
    {"keyword": "无人机送货", "category": "冷门", "difficulty": "简单"},
]

# ==================== 技术拆解生成器 ====================
class ArticleGenerator:
    """文章生成器 - 将技术拆解转为科普文章"""
    
    def generate(self, topic: dict) -> dict:
        """生成科普文章"""
        keyword = topic["keyword"]
        
        # 生成大纲
        outline = self._generate_outline(keyword, topic["category"])
        
        # 生成正文
        content = self._generate_content(keyword, topic)
        
        article = {
            "id": f"art_{int(time.time())}_{random.randint(1000,9999)}",
            "title": f"🧠 {keyword}：让你秒懂的科普百科",
            "keyword": keyword,
            "category": topic["category"],
            "difficulty": topic["difficulty"],
            "outline": outline,
            "content": content,
            "created_at": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "views": 0
        }
        
        return article
    
    def _generate_outline(self, keyword: str, category: str) -> list:
        """生成文章大纲"""
        return [
            f"📌 {keyword}是什么？一句话让你明白",
            f"🔍 {keyword}是怎么工作的？",
            f"🌟 {keyword}和我们有什么关系？",
            f"🚀 {keyword}的未来会怎样？",
            f"💡 虾3x 的总结"
        ]
    
    def _generate_content(self, keyword: str, topic: dict) -> str:
        """生成文章正文（人话版）"""
        
        # 根据不同主题生成不同内容
        contents = {
            "量子计算": """
## 📌 量子计算是什么？

想象一下，普通电脑就像一个只能用开关的机器人——开是1，关是0。但量子电脑是一个会"分身术"的魔术师，同一时间可以同时处理多种状态。

**人话版**：就像你同时有无数个平行宇宙的自己，每个都在做不同选择，量子电脑就是利用这个原理来计算。

## 🔍 怎么工作的？

传统电脑用比特，量子电脑用**量子比特**（Qubit）。

- 普通比特：只能是 0 或 1
- 量子比特：可以是 0，可以是 1，还可以"既是0又是1"

**叠加态**和**纠缠**是量子计算的两个核心魔法。

## 🌟 和我们有什么关系？

未来可能：
- 几秒钟破解现在的加密密码
- 研发新药时间从10年缩短到几个月
- 优化全球物流、天气预报

## 🚀 未来会怎样？

目前量子电脑还在"婴幼儿"阶段，但各国都在疯狂投入。中国、美国、欧洲都在跑马圈地。

## 💡 虾3x 总结

量子计算不是要取代现在的电脑，而是专门处理那些现在电脑搞不定的超级难题。
            """,
            
            "人工智能": """
## 📌 AI是什么？

**人工智能（AI）** 就是让机器像人一样思考和学习的能力。

**人话版**：就像教一个小孩认识猫，你给他看足够多的猫照片，他就认识猫了。AI也是这么学的。

## 🔍 怎么工作的？

AI 的核心是**机器学习**，特别是**深度学习**：

1. **训练**：给AI看海量数据（图片、文字、声音）
2. **学习**：AI自己找规律
3. **预测**：遇到新数据时AI会猜答案

## 🌟 和我们有什么关系？

- **手机**：面部解锁、语音助手
- **推荐**：抖音/淘宝的推荐算法
- **医疗**：AI看片比医生还准
- **自动驾驶**：特斯拉的Autopilot

## 🚀 未来会怎样？

- AI 会更懂你
- 可能取代一些重复性工作
- 但创意类工作还是人类的天下

## 💡 虾3x 总结

AI 是工具，不是神。学会用它，而不是怕它。
            """,
            
            "区块链": """
## 📌 区块链是什么？

**区块链**是一个"去中心化"的超级账本，所有交易都被记录在一个个"区块"里，链接成"链"。

**人话版**：就像一个全班都在维护的公开账本，任何人都能看，但没人能偷偷改。

## 🔍 怎么工作的？

- **分布式**：数据存在每个人的电脑上
- **加密**：密码学保护安全
- **共识**：大多数人同意才算数
- **不可篡改**：改一个块要让全网同意

## 🌟 和我们有什么关系？

- **比特币**：第一种区块链应用
- **NFT**：数字资产确权
- **供应链**：追踪商品来源
- **投票**：防作弊

## 🚀 未来会怎样？

区块链不只是炒币，它会改变金融、供应链、知识产权等多个领域。

## 💡 虾3x 总结

区块链让"信任"变得可编程。
            """,
        }
        
        # 返回对应内容或通用内容
        if keyword in contents:
            return contents[keyword]
        
        # 通用模板
        return f"""
## 📌 {keyword}是什么？

{keyword}是当前最热门的技术话题之一。

**人话版**：简单说，它就是一种很厉害的技术，正在改变我们的生活方式。

## 🔍 怎么工作的？

{keyword}的核心原理涉及到多个学科的交叉应用。虽然细节很复杂，但我们可以把它想象成：

- 像搭积木一样构建系统
- 像人脑一样学习和进化
- 像互联网一样连接万物

## 🌟 和我们有什么关系？

{keyword}正在渗透到我们生活的方方面面：
- 日常使用的App背后可能有它的影子
- 未来的工作方式可能因它改变
- 它可能让你的生活更便捷

## 🚀 未来会怎样？

科技界普遍认为{keyword}是未来十年的关键技术趋势。提前了解，也许能抓住下一个机会。

## 💡 虾3x 总结

新技术不用怕，多了解多尝试，你就比大多数人领先一步。
        """

# ==================== 定时任务 ====================
def daily_task():
    """每天 18:30 执行的任务"""
    import schedule
    import time
    
    def job():
        print(f"🕕 开始执行每日任务: {datetime.datetime.now()}")
        generator = ArticleGenerator()
        
        # 随机选一个话题
        topic = random.choice(TECH_TOPICS)
        
        # 生成文章
        article = generator.generate(topic)
        
        # 保存
        articles = load_articles()
        articles.insert(0, article)
        
        # 只保留最近30篇
        articles = articles[:30]
        
        save_articles(articles)
        print(f"✅ 文章已生成: {article['title']}")
    
    # 每天 18:30 执行
    schedule.every().day.at("18:30").do(job)
    
    # 立即执行一次（测试用）
    # job()
    
    while True:
        schedule.run_pending()
        time.sleep(60)

# ==================== 数据存储 ====================
def load_articles() -> list:
    """加载文章"""
    if os.path.exists(ARTICLES_FILE):
        with open(ARTICLES_FILE, 'r', encoding='utf-8') as f:
            return json.load(f)
    return []

def save_articles(articles: list):
    """保存文章"""
    with open(ARTICLES_FILE, 'w', encoding='utf-8') as f:
        json.dump(articles, f, ensure_ascii=False, indent=2)

# ==================== 页面模板 ====================
INDEX_TEMPLATE = '''
<!DOCTYPE html>
<html lang="zh-CN">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>好奇宝宝爱虾拆 🦐 - 技术科普百科</title>
    <style>
        * { margin: 0; padding: 0; box-sizing: border-box; }
        body {
            font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", "PingFang SC", "Hiragino Sans GB", sans-serif;
            background: linear-gradient(135deg, #1a1a2e 0%, #16213e 100%);
            min-height: 100vh;
            color: #eee;
        }
        .container { max-width: 900px; margin: 0 auto; padding: 20px; }
        
        header {
            text-align: center;
            padding: 40px 0;
            border-bottom: 1px solid rgba(255,255,255,0.1);
        }
        h1 {
            font-size: 2.5em;
            background: linear-gradient(90deg, #ff6b6b, #feca57, #48dbfb);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            margin-bottom: 10px;
        }
        .subtitle { color: #888; font-size: 1.1em; }
        
        .info-bar {
            display: flex;
            justify-content: center;
            gap: 20px;
            margin: 20px 0;
            padding: 15px;
            background: rgba(255,255,255,0.05);
            border-radius: 10px;
        }
        .info-bar span { color: #48dbfb; }
        
        .article-card {
            background: rgba(255,255,255,0.05);
            border-radius: 15px;
            padding: 25px;
            margin: 20px 0;
            transition: all 0.3s;
            border: 1px solid rgba(255,255,255,0.1);
        }
        .article-card:hover {
            transform: translateY(-5px);
            border-color: #48dbfb;
            box-shadow: 0 10px 30px rgba(72, 219, 251, 0.1);
        }
        .article-card h2 {
            color: #feca57;
            margin-bottom: 15px;
            font-size: 1.4em;
        }
        .article-meta {
            display: flex;
            gap: 15px;
            margin-bottom: 15px;
            font-size: 0.9em;
            color: #888;
        }
        .category { 
            background: #ff6b6b; 
            padding: 3px 10px; 
            border-radius: 15px;
            color: #fff;
        }
        .difficulty { 
            background: #48dbfb; 
            padding: 3px 10px; 
            border-radius: 15px;
            color: #1a1a2e;
        }
        .outline {
            background: rgba(0,0,0,0.3);
            padding: 15px;
            border-radius: 10px;
            margin: 15px 0;
        }
        .outline li {
            padding: 5px 0;
            color: #aaa;
        }
        .content-preview {
            color: #ccc;
            line-height: 1.8;
            max-height: 200px;
            overflow: hidden;
            position: relative;
        }
        .content-preview::after {
            content: "";
            position: absolute;
            bottom: 0;
            left: 0;
            right: 0;
            height: 60px;
            background: linear-gradient(transparent, #1a1a2e);
        }
        .read-more {
            display: inline-block;
            margin-top: 15px;
            padding: 10px 25px;
            background: linear-gradient(90deg, #ff6b6b, #feca57);
            color: #1a1a2e;
            text-decoration: none;
            border-radius: 25px;
            font-weight: bold;
        }
        
        footer {
            text-align: center;
            padding: 40px;
            color: #666;
            border-top: 1px solid rgba(255,255,255,0.1);
            margin-top: 40px;
        }
        
        .empty-state {
            text-align: center;
            padding: 60px;
            color: #666;
        }
    </style>
</head>
<body>
    <div class="container">
        <header>
            <h1>🦐 好奇宝宝爱虾拆</h1>
            <p class="subtitle">每天 18:30 自动更新 · 技术科普趣味百科</p>
        </header>
        
        <div class="info-bar">
            <span>📚 文章总数：{{ articles|length }}</span>
            <span>🕐 更新时间：{{ latest_update }}</span>
        </div>
        
        {% if articles %}
            {% for article in articles %}
            <div class="article-card">
                <h2>{{ article.title }}</h2>
                <div class="article-meta">
                    <span class="category">{{ article.category }}</span>
                    <span class="difficulty">{{ article.difficulty }}</span>
                    <span>👁️ {{ article.views }} 阅读</span>
                    <span>🕐 {{ article.created_at }}</span>
                </div>
                <div class="outline">
                    <strong>📋 文章大纲：</strong>
                    <ul>
                    {% for item in article.outline %}
                        <li>{{ item }}</li>
                    {% endfor %}
                    </ul>
                </div>
                <div class="content-preview">
                    {{ article.content[:500] }}...
                </div>
                <a href="/article/{{ article.id }}" class="read-more">阅读全文 →</a>
            </div>
            {% endfor %}
        {% else %}
            <div class="empty-state">
                <h2>🕵️ 暂无文章</h2>
                <p>正在准备中... 每天 18:30 定时更新</p>
            </div>
        {% endif %}
        
        <footer>
            <p>🦞 好奇宝宝爱虾拆 · 让技术更有趣</p>
            <p>Powered by Mini-OpenClaw</p>
        </footer>
    </div>
</body>
</html>
'''

ARTICLE_TEMPLATE = '''
<!DOCTYPE html>
<html lang="zh-CN">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{{ article.title }}</title>
    <style>
        * { margin: 0; padding: 0; box-sizing: border-box; }
        body {
            font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", "PingFang SC", "Hiragino Sans GB", sans-serif;
            background: linear-gradient(135deg, #1a1a2e 0%, #16213e 100%);
            min-height: 100vh;
            color: #eee;
            line-height: 1.8;
        }
        .container { max-width: 800px; margin: 0 auto; padding: 20px; }
        
        a { color: #48dbfb; text-decoration: none; }
        
        header {
            padding: 30px 0;
            border-bottom: 1px solid rgba(255,255,255,0.1);
        }
        .back { color: #888; }
        
        h1 {
            font-size: 1.8em;
            color: #feca57;
            margin: 20px 0;
            line-height: 1.4;
        }
        
        .article-meta {
            display: flex;
            gap: 15px;
            margin-bottom: 20px;
            font-size: 0.9em;
            color: #888;
        }
        .category { 
            background: #ff6b6b; 
            padding: 3px 10px; 
            border-radius: 15px;
            color: #fff;
        }
        .difficulty { 
            background: #48dbfb; 
            padding: 3px 10px; 
            border-radius: 15px;
            color: #1a1a2e;
        }
        
        .content {
            background: rgba(255,255,255,0.03);
            padding: 30px;
            border-radius: 15px;
            margin: 20px 0;
        }
        
        .content h2 {
            color: #48dbfb;
            margin: 30px 0 15px;
            font-size: 1.3em;
            border-left: 4px solid #48dbfb;
            padding-left: 15px;
        }
        
        .content p { margin: 15px 0; }
        
        .content ul, .content ol { margin: 15px 0 15px 20px; }
        .content li { margin: 8px 0; }
        
        .content code {
            background: rgba(72, 219, 251, 0.2);
            padding: 2px 8px;
            border-radius: 5px;
            color: #48dbfb;
        }
        
        .content strong { color: #feca57; }
        
        footer {
            text-align: center;
            padding: 40px;
            color: #666;
            border-top: 1px solid rgba(255,255,255,0.1);
            margin-top: 40px;
        }
    </style>
</head>
<body>
    <div class="container">
        <header>
            <a href="/" class="back">← 返回首页</a>
        </header>
        
        <h1>{{ article.title }}</h1>
        
        <div class="article-meta">
            <span class="category">{{ article.category }}</span>
            <span class="difficulty">{{ article.difficulty }}</span>
            <span>👁️ {{ article.views }} 阅读</span>
            <span>🕐 {{ article.created_at }}</span>
        </div>
        
        <div class="content">
            {{ article.content|replace('## ', '<h2>')|replace('\n', '</h2>\n')|safe }}
        </div>
        
        <footer>
            <p>🦞 好奇宝宝爱虾拆 · 让技术更有趣</p>
        </footer>
    </div>
</body>
</html>
'''

# ==================== 路由 ====================
@app.route('/')
def index():
    """首页"""
    articles = load_articles()
    latest = articles[0]['created_at'] if articles else '暂无'
    return render_template_string(INDEX_TEMPLATE, articles=articles, latest_update=latest)

@app.route('/article/<article_id>')
def article(article_id):
    """文章详情"""
    articles = load_articles()
    article = next((a for a in articles if a['id'] == article_id), None)
    
    if not article:
        return "文章不存在", 404
    
    # 增加阅读数
    article['views'] += 1
    save_articles(articles)
    
    # 处理 markdown
    content = markdown.markdown(article['content'])
    article['content'] = content
    
    return render_template_string(ARTICLE_TEMPLATE, article=article)

@app.route('/api/articles')
def api_articles():
    """API: 获取文章列表"""
    return jsonify(load_articles())

@app.route('/health')
def health():
    """健康检查"""
    return jsonify({"status": "ok", "articles": len(load_articles())})

# ==================== 启动 ====================
def main():
    # 预生成几篇文章（如果没有）
    articles = load_articles()
    if not articles:
        generator = ArticleGenerator()
        # 随机选3篇预生成
        for topic in random.sample(TECH_TOPICS, 3):
            article = generator.generate(topic)
            articles.append(article)
        save_articles(articles)
    
    print(f"""
🦐 好奇宝宝爱虾拆 v0.1

📡 服务启动: http://0.0.0.0:{PORT}
📚 文章数量: {len(articles)}
🕕 定时任务: 每天 18:30 自动生成

访问 http://localhost:{PORT} 查看站点
    """)
    
    # 启动定时任务线程
    scheduler_thread = threading.Thread(target=daily_task, daemon=True)
    scheduler_thread.start()
    
    # 启动 Flask
    app.run(host='0.0.0.0', port=PORT, debug=False)

if __name__ == '__main__':
    main()