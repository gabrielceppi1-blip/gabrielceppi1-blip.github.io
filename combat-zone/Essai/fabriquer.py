"""Puts the compiled game and the 3D library inside one single page: python3 fabriquer.py three.module.min.js out.html"""
import base64, json, pathlib, sys


def content(path):
    data = path.read_bytes()
    if path.name.startswith("dotnet") and path.suffix == ".js":
        # Everything is inside the page, so the loader needs a stand-in address for its folder.
        data = data.replace(b"import.meta.url", b'"https://local.invalid/dotnet.js"')
    return data


here = pathlib.Path(__file__).parent
files = {p.name: p for p in (here / "bin/Release/net8.0/publish/wwwroot/_framework").iterdir()}
files["three.js"] = pathlib.Path(sys.argv[1])
data = json.dumps({n: base64.b64encode(content(p)).decode() for n, p in files.items()})
page = (here / "page.html").read_text()
pathlib.Path(sys.argv[2]).write_text(page.replace('<script type="module">', f"<script>window.FILES={data}</script>\n<script type=\"module\">", 1))
