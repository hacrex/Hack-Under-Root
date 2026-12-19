import markdown
import bleach

def render(body):
    html = markdown.markdown(body, extensions=["fenced_code", "tables"])
    return bleach.clean(html, tags=set(bleach.sanitizer.ALLOWED_TAGS) | {"p","h2","h3","h4","pre","hr","table","thead","tbody","tr","th","td"}, attributes={"a":["href","title"],"code":["class"]}, protocols=["https","http","mailto"], strip=True)
