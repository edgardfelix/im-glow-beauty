import base64, io, json, re
from PIL import Image

SRC = "assets-src"

def data_uri(name, max_w=900, q=72):
    im = Image.open(f"{SRC}/{name}.jpg").convert("RGB")
    if im.width > max_w:
        im = im.resize((max_w, int(im.height * max_w / im.width)), Image.LANCZOS)
    buf = io.BytesIO()
    im.save(buf, "JPEG", quality=q, optimize=True)
    return "data:image/jpeg;base64," + base64.b64encode(buf.getvalue()).decode()

gal = [
    ("unhas-douradas-glitter", "Unhas douradas com glitter", "Dourado glow", 1),
    ("unhas-pretas-cetim-branco", "Unhas pretas amêndoa sobre cetim branco", "Preto cetim", 0),
    ("sobrancelhas-rosto-completo", "Sobrancelhas desenhadas, rosto completo", "Sobrancelhas", 0),
    ("unhas-peroladas-brancas-cetim", "Unhas peroladas brancas", "Perolado", 1),
    ("unhas-azul-marinho", "Unhas azul marinho", "Azul marinho", 0),
    ("unhas-nude-animal-print", "Unhas nude com animal print", "Nude animal print", 0),
    ("unhas-vermelhas-coracoes", "Unhas vermelhas com corações", "Vermelho corações", 1),
    ("sobrancelhas-perfil-olhos-fechados", "Sobrancelhas de perfil, olhos fechados", "Design + henna", 0),
    ("unhas-brancas-amendoa", "Unhas brancas amêndoa", "Branco amêndoa", 0),
    ("unhas-francesa-flor-vermelha", "Francesa com flor vermelha", "Francesa floral", 0),
    ("unhas-pretas-amendoa", "Unhas pretas amêndoa com anéis", "Preto amêndoa", 1),
    ("unhas-cromadas-perola", "Unhas cromadas efeito pérola", "Cromado pérola", 0),
]

html = open("template.html", encoding="utf-8").read()
for name in set(re.findall(r"\{\{img:([\w-]+)\}\}", html)):
    html = html.replace("{{img:%s}}" % name, data_uri(name, 1000, 76))
gal_js = [{"src": data_uri(n, 760, 70), "alt": a, "cap": c, "t": t} for n, a, c, t in gal]
html = html.replace("{{GAL}}", json.dumps(gal_js, ensure_ascii=False))
open("index.html", "w", encoding="utf-8").write(html)
print("index.html bytes:", len(html.encode()))
