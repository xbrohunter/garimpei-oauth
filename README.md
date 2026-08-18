# GARIMPEI OAuth Callback

Mini servidor Flask para receber o retorno OAuth do Mercado Livre.

## Render
Build command:
pip install -r requirements.txt

Start command:
gunicorn app:app

Depois do deploy, use como Redirect URI:
https://SEU-NOME.onrender.com/callback

Teste:
https://SEU-NOME.onrender.com/
