
from flask import Flask, request, render_template_string

app = Flask(__name__)

PAGE = """
<!doctype html>
<html lang="pt-BR">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>GARIMPEI! OAuth</title>
  <style>
    body{font-family:Arial,sans-serif;background:#0f0f0f;color:#fff;display:flex;align-items:center;justify-content:center;min-height:100vh;margin:0}
    .card{background:#181818;border:1px solid #333;border-radius:16px;padding:28px;max-width:680px;width:90%;box-shadow:0 20px 60px rgba(0,0,0,.4)}
    h1{color:#ffd400;margin-top:0}
    .ok{color:#43d17a}.err{color:#ff7070}
    code{display:block;background:#0b0b0b;border:1px solid #333;border-radius:8px;padding:12px;word-break:break-all;color:#ffd400}
    p{line-height:1.5;color:#ddd}
  </style>
</head>
<body>
  <div class="card">
    <h1>GARIMPEI!</h1>
    {% if code %}
      <h2 class="ok">Autorização recebida ✅</h2>
      <p>O Mercado Livre devolveu o código de autorização.</p>
      <p>Copie o código abaixo e cole no GARIMPEI quando ele solicitar:</p>
      <code>{{ code }}</code>
    {% elif error %}
      <h2 class="err">Autorização não concluída</h2>
      <p><strong>Erro:</strong> {{ error }}</p>
      {% if description %}<p>{{ description }}</p>{% endif %}
    {% else %}
      <h2>Callback OAuth online</h2>
      <p>Este endereço está funcionando corretamente e pronto para receber o retorno do Mercado Livre.</p>
    {% endif %}
  </div>
</body>
</html>
"""

@app.get("/")
def home():
    return render_template_string(PAGE)

@app.get("/callback")
def callback():
    code = request.args.get("code", "")
    error = request.args.get("error", "")
    description = request.args.get("error_description", "")
    return render_template_string(PAGE, code=code, error=error, description=description)

@app.get("/health")
def health():
    return {"status": "ok", "service": "garimpei-oauth"}

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)
