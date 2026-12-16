"""Keep previous Quartz article and directory URLs working on GitHub Pages."""
from pathlib import Path
from urllib.parse import quote

# Old directory, new directory, and article slug pairs.
routes = {
    "创业思考": ("商业与创业", {
        "steve-jobs": "1985年《花花公子》访谈——steve-jobs",
    }),
    "哲学": ("哲学与思想", {"人生开悟-bilibili": "人生开悟-bilibili"}),
    "嬴月咏": ("社会与文化", {"月鸽说": "月鸽说——嬴月咏"}),
    "经济、金融思考": ("经济与金融", {
        "《黑天鹅》": "《黑天鹅》——纳西姆·尼古拉斯·塔勒布",
        "股票交易基本知识": "股票交易基本知识",
    }),
    "编程": ("计算机与编程", {
        "win10安装wsl": "win10安装wsl",
        "windows-wsl-ubuntu常见软件安装与问题": "windows-wsl-ubuntu常见软件安装与问题",
    }),
}

root = Path("public")
for old, (new, articles) in routes.items():
    for src, dst in {"index": "index", **articles}.items():
        target = root / new / (dst + ".html")
        if not target.is_file():
            raise FileNotFoundError(target)
        path = root / old / (src + ".html")
        path.parent.mkdir(parents=True, exist_ok=True)
        url = quote(f"/{new}/" + ("" if dst == "index" else dst))
        with path.open("x", encoding="utf-8") as page:
            page.write(f'''<!doctype html><html lang="zh-CN"><meta charset="utf-8">
<title>页面已迁移</title><meta name="robots" content="noindex">
<link rel="canonical" href="{url}">
<script>location.replace("{url}" + location.search + location.hash)</script>
<meta http-equiv="refresh" content="0;url={url}">
<a href="{url}">前往新地址</a></html>''')
