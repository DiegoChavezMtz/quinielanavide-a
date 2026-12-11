import base64, json, pathlib
root = pathlib.Path(__file__).resolve().parent.parent
S = root / "src/img"
ids = ["diego-chavez","marco","diego-rivas","axel","xime","xim","yess"]
def uri(p): return "data:image/jpeg;base64," + base64.b64encode(p.read_bytes()).decode()
imgs = {i: uri(S / f"{i}.jpg") for i in ids}
html = (root/"src/index.src.html").read_text()
html = html.replace("__IMGS__", json.dumps(imgs)).replace("__GRUPO__", uri(S/"grupo.jpg"))
(root/"index.html").write_text(html)
print(len(html))
