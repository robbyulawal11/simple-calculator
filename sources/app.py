"""
app.py — Kalkulator web (Flask).

Memodifikasi aplikasi Proyek 1 (simple-calculator) agar lebih menarik & useful
(sesuai Tips Kriteria 1). Tetap memakai ulang logika inti lewat modul
`operations` (yang penjumlahannya mendelegasikan ke `calc.calc`).

- Lokal / pipeline Jenkins : jalan di port 5000 (default).
- Render (cloud)           : membaca PORT dari environment variable.

Jalankan lokal:  python sources/app.py
Jalankan prod  :  gunicorn --chdir sources --bind 0.0.0.0:$PORT app:app
"""

import os

from flask import Flask, render_template_string, request

import operations

app = Flask(__name__)

PAGE = """
<!doctype html>
<html lang="id">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Kalkulator CI/CD — Dicoding</title>
  <style>
    :root { color-scheme: light dark; }
    * { box-sizing: border-box; }
    body {
      font-family: system-ui, -apple-system, Segoe UI, Roboto, sans-serif;
      margin: 0; min-height: 100vh; display: grid; place-items: center;
      background: linear-gradient(135deg, #1e3a8a, #0f172a); color: #f8fafc;
    }
    .card {
      background: rgba(15, 23, 42, .75); padding: 2rem 2.25rem; border-radius: 16px;
      box-shadow: 0 20px 60px rgba(0,0,0,.45); width: min(92vw, 420px);
      border: 1px solid rgba(148, 163, 184, .2);
    }
    h1 { margin: 0 0 .25rem; font-size: 1.4rem; }
    p.sub { margin: 0 0 1.5rem; color: #94a3b8; font-size: .85rem; }
    label { display: block; font-size: .8rem; color: #cbd5e1; margin: .75rem 0 .25rem; }
    input, select, button {
      width: 100%; padding: .7rem .8rem; border-radius: 10px; font-size: 1rem;
      border: 1px solid rgba(148,163,184,.35); background: #0b1220; color: #f8fafc;
    }
    button {
      margin-top: 1.25rem; cursor: pointer; font-weight: 600; border: none;
      background: linear-gradient(135deg, #2563eb, #1d4ed8);
    }
    button:hover { filter: brightness(1.08); }
    .result {
      margin-top: 1.5rem; padding: 1rem; border-radius: 10px; text-align: center;
      background: rgba(37, 99, 235, .15); border: 1px solid rgba(59,130,246,.4);
    }
    .result .val { font-size: 1.8rem; font-weight: 700; }
    .error { background: rgba(239,68,68,.15); border-color: rgba(248,113,113,.5); }
    footer { margin-top: 1.25rem; text-align: center; color: #64748b; font-size: .72rem; }
  </style>
</head>
<body>
  <main class="card">
    <h1>🧮 Kalkulator CI/CD</h1>
    <p class="sub">Submission Proyek Akhir — CD Pipeline dengan Jenkins</p>
    <form method="post" action="/">
      <label for="a">Angka pertama</label>
      <input id="a" name="a" type="number" step="any" value="{{ a if a is not none else '' }}" required>

      <label for="op">Operasi</label>
      <select id="op" name="op">
        {% for key, sym in ops %}
        <option value="{{ key }}" {{ 'selected' if key == op else '' }}>{{ sym }} ({{ key }})</option>
        {% endfor %}
      </select>

      <label for="b">Angka kedua</label>
      <input id="b" name="b" type="number" step="any" value="{{ b if b is not none else '' }}" required>

      <button type="submit">Hitung</button>
    </form>

    {% if result is not none %}
    <div class="result"><div class="val">{{ result }}</div></div>
    {% elif error %}
    <div class="result error">{{ error }}</div>
    {% endif %}

    <footer>Python · Flask · Jenkins · Prometheus · Grafana</footer>
  </main>
</body>
</html>
"""


def _format(value):
    """Tampilkan bilangan bulat tanpa desimal (mis. 6.0 -> 6)."""
    if isinstance(value, float) and value.is_integer():
        return int(value)
    return value


@app.route("/", methods=["GET", "POST"])
def index():
    result = error = a = b = None
    op = "add"
    if request.method == "POST":
        op = request.form.get("op", "add")
        try:
            a = float(request.form["a"])
            b = float(request.form["b"])
            result = _format(operations.compute(a, b, op))
        except operations.DivisionByZeroError as exc:
            error = str(exc)
        except (ValueError, KeyError):
            error = "Masukan tidak valid. Isi kedua angka dengan benar."
    ops = [(key, sym) for key, (_f, sym) in operations.OPERATIONS.items()]
    return render_template_string(
        PAGE, ops=ops, op=op, a=a, b=b, result=result, error=error
    )


@app.route("/health")
def health():
    """Endpoint sederhana untuk health check (mis. Render)."""
    return {"status": "ok"}, 200


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
