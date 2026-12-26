import random
from flask import Flask, request, render_template_string

app = Flask(__name__)

PAGE = """
<title>Worksheet Generator</title>
<style>
  body { font-family:Arial; max-width:600px; margin:30px auto; }
  input, select, button { padding:10px; margin:5px; font-size:16px; }
  li { margin:18px; font-size:20px; }
  @media print { .hide { display:none; } }
</style>
<form method="post" class="hide">
  <select name="topic">
    <option value="+">Addition</option>
    <option value="-">Subtraction</option>
    <option value="x">Multiplication</option>
    <option value="/">Division</option>
    <option value="%">Percentages</option>
  </select>
  <input name="count" type="number" min="1" max="50" placeholder="Questions" required>
  <label><input type="checkbox" name="key"> Show answers</label>
  <button>Generate</button>
</form>
{% if questions %}
  <button class="hide" onclick="window.print()">Print</button>
  <h1>Maths Worksheet</h1>
  <p>Name: ____________ &nbsp; Date: ________</p>
  <ol>
  {% for q, a in questions %}
    <li>{{ q }} = {% if key %}<b>{{ a }}</b>{% else %}______{% endif %}</li>
  {% endfor %}
  </ol>
{% endif %}
"""

def make_question(topic):
    a, b = random.randint(1, 50), random.randint(1, 12)
    if topic == "+":
        return f"{a} + {b}", a + b
    if topic == "-":
        return f"{a + b} - {b}", a
    if topic == "x":
        return f"{a} x {b}", a * b
    if topic == "/":
        return f"{a * b} ÷ {b}", a
    p = random.choice([10, 20, 25, 50, 75])
    n = a * 20
    return f"{p}% of {n}", p * n // 100

@app.route("/", methods=["GET", "POST"])
def home():
    questions, key = [], False
    if request.method == "POST":
        count = int(request.form["count"])
        key = "key" in request.form
        questions = [make_question(request.form["topic"]) for _ in range(count)]
    return render_template_string(PAGE, questions=questions, key=key)

if __name__ == "__main__":
    app.run(debug=True)