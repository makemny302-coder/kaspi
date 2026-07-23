from bs4 import BeautifulSoup
import html

with open("me.html", "r", encoding="utf-8") as f:
    soup = BeautifulSoup(f.read(), "html.parser")

lines = []

for td in soup.select("td.line-content"):
    text = td.get_text()
    if text:
        lines.append(html.unescape(text))

result = "\n".join(lines)

with open("index.html", "w", encoding="utf-8") as f:
    f.write(result)

print("Готово! Создан index.html")