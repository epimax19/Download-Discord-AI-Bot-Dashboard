from flask import Flask, render_template_string
import json, os

app = Flask(__name__)
MEMORY_FILE = "memory.json"

HTML = '''
<!doctype html>
<title>Discord AI Bot Dashboard</title>
<h1>🤖 Discord AI Bot Dashboard</h1>
<p>Status: Online</p>
<h2>Geheugen (laatste items)</h2>
<pre>{{ memory }}</pre>
'''

@app.route("/")
def index():
    if os.path.exists(MEMORY_FILE):
        with open(MEMORY_FILE) as f:
            data = json.load(f)
    else:
        data = {}
    return render_template_string(HTML, memory=data)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)
