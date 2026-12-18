
file = open(input(), "r", encoding="utf-8")
text = file.read()
file.close()

def escape(text):
    text = text.replace("&", "&amp;")
    text = text.replace("<", "&lt;")
    text = text.replace(">", "&gt;")
    text = text.replace('"', "&quot;")
    return text

def inline(text):
    result = ""
    i = 0

    while i < len(text):

        if text[i:i+2] == "**":
            end = text.find("**", i+2)
            if end != -1:
                result += "<strong>" + inline(text[i+2:end]) + "</strong>"
                i = end + 2
                continue

        if text[i] == "*":
            end = text.find("*", i+1)
            if end != -1:
                result += "<em>" + inline(text[i+1:end]) + "</em>"
                i = end + 1
                continue

        if text[i] == "`":
            end = text.find("`", i+1)
            if end != -1:
                result += "<code>" + escape(text[i+1:end]) + "</code>"
                i = end + 1
                continue

        if text[i] == "[":
            middle = text.find("](", i)
            if middle != -1:
                end = text.find(")", middle)
                if end != -1:
                    name = text[i+1:middle]
                    link = text[middle+2:end]
                    result += '<a href="' + escape(link) + '">' + inline(name) + "</a>"
                    i = end + 1
                    continue

        result += escape(text[i])
        i += 1

    return result 
def convert(text):
    lines = text.split("\n")
    html = []
    i = 0

    while i < len(lines):
        line = lines[i].strip()

        if line == "":
            i += 1
            continue

        if line.startswith("#"):
            count = len(line) - len(line.lstrip("#"))
            if count <= 6 and len(line) > count and line[count] == " ":
                html.append("<h" + str(count) + ">" + inline(line[count+1:]) + "</h" + str(count) + ">")
                i += 1
                continue

        if line == "---":
            html.append("<hr>")
            i += 1
            continue

        if line.startswith("```"):
            code = []
            i += 1

            while i < len(lines) and not lines[i].strip().startswith("```"):
                code.append(escape(lines[i]))
                i += 1

            html.append("<pre><code>" + "\n".join(code) + "</code></pre>")
            i += 1
            continue


        if line.startswith("- ") or line.startswith("* "):
            html.append("<ul>")

            while i < len(lines):
                item = lines[i].strip()

                if item.startswith("- ") or item.startswith("* "):
                    html.append("<li>" + inline(item[2:]) + "</li>")
                    i += 1
                else:
                    break

            html.append("</ul>")
            continue

        # Нумерованный список
        if len(line) >= 3 and line[0].isdigit() and line[1:3] == ". ":
            html.append("<ol>")

            while i < len(lines):
                item = lines[i].strip()

                if len(item) >= 3 and item[0].isdigit() and item[1:3] == ". ":
                    html.append("<li>" + inline(item[3:]) + "</li>")
                    i += 1
                else:
                    break

            html.append("</ol>")
            continue

        # Цитаты
        if line.startswith("> "):
            quote = []

            while i < len(lines) and lines[i].strip().startswith("> "):
                quote.append(lines[i].strip()[2:])
                i += 1

            html.append("<blockquote>" + inline(" ".join(quote)) + "</blockquote>")
            continue

        # Обычный текст
        paragraph = []

        while i < len(lines):
            current = lines[i].strip()

            if current == "" or current.startswith("#") or current.startswith("```"):
                break
            if current in ("---", "***", "___"):
                break
            if current.startswith("> ") or current.startswith("- ") or current.startswith("* "):
                break
            if len(current) >= 3 and current[0].isdigit() and current[1:3] == ". ":
                break

            paragraph.append(current)
            i += 1

        if paragraph:
            html.append("<p>" + inline(" ".join(paragraph)) + "</p>")

    return "\n".join(html)


# 5. Преобразование

result = convert(text)


# 6. Вывод результата

print("HTML RESULT:")
print(result)


# 7. Сохранение результата

output = open("output.html", "w", encoding="utf-8")
output.write("<!DOCTYPE html>\n<html>\n<head>\n<meta charset='UTF-8'>\n<title>Result</title>\n</head>\n<body>\n")
output.write(result)
output.write("\n</body>\n</html>")
output.close()

print("HTML file created!")