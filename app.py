from flask import Flask, request, render_template_string

app = Flask(__name__)

# Define which karts are good
good_karts = {2, 5, 17, 24, 33}

# Track positions
kart_positions = {i: None for i in range(1, 71)}
lines = {"green": [], "red": [], "blue": []}

TEMPLATE = """
<h2>Kart Tracker</h2>
<form method="post" action="/pit">
  Kart Number: <input name="kart_number" type="number" required>
  Line: <select name="line">
    <option value="green">Green</option>
    <option value="red">Red</option>
    <option value="blue">Blue</option>
  </select>
  <button type="submit">Pit</button>
</form>
<h3>Good Karts</h3>
<ul>
{% for k, pos in good_positions.items() %}
  <li>Kart {{k}} → {{pos}}</li>
{% endfor %}
</ul>
"""

@app.route("/")
def index():
    return render_template_string(TEMPLATE, good_positions={k: kart_positions[k] for k in good_karts})

@app.route("/pit", methods=["POST"])
def pit():
    kart_number = int(request.form["kart_number"])
    line = request.form["line"]

    # driver sits in front kart in chosen line
    lines[line].insert(0, kart_number)
    kart_positions[kart_number] = line

    return render_template_string(TEMPLATE, good_positions={k: kart_positions[k] for k in good_karts})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
