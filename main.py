import urllib.request
import json
import os
from flask import Flask, render_template_string, request

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def home():
    resultado = None
    ip_pesquisado = ""
    
    if request.method == 'POST':
        ip_pesquisado = request.form.get('ip_alvo', '').strip()
        
        if ip_pesquisado:
            try:
                url = f"http://ip-api.com/json/{ip_pesquisado}"
                req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
                
                with urllib.request.urlopen(req) as response:
                    dados = json.loads(response.read().decode())
                
                if dados.get("status") == "success":
                    resultado = {
                        "status": "sucesso",
                        "ip": dados.get("query"),
                        "pais": dados.get("country"),
                        "estado": dados.get("regionName"),
                        "cidade": dados.get("city"),
                        "provedor": dados.get("isp"),
                        "organizacao": dados.get("org"),
                        "lat_lon": f"{dados.get('lat')} / {dados.get('lon')}"
                    }
                else:
                    resultado = {"status": "erro", "mensagem": "IP inválido ou não encontrado."}
            except Exception as e:
                resultado = {"status": "erro", "mensagem": f"Erro de conexão: {str(e)}"}

    html_interface = """
    <!DOCTYPE html>
    <html lang="pt-BR">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>Painel de Reconhecimento IP - Pentest</title>
        <style>
            body { font-family: 'Courier New', Courier, monospace; background-color: #0d1117; color: #00ff00; padding: 20px; }
            .container { max-width: 600px; margin: 50px auto; background-color: #161b22; padding: 30px; border: 1px solid #00ff00; border-radius: 8px; box-shadow: 0 0 15px rgba(0, 255, 0, 0.2); }
            h2 { text-align: center; color: #ffffff; text-transform: uppercase; letter-spacing: 2px; }
            p.subtitle { text-align: center; color: #8b949e; margin-top: -10px; font-size: 12px; }
            form { display: flex; flex-direction: column; gap: 15px; margin-top: 20px; }
            input[type="text"] { background-color: #0d1117; border: 1px solid #00ff00; padding: 12px; color: #00ff00; font-size: 16px; border-radius: 4px; text-align: center; }
            input[type="submit"] { background-color: #00ff00; color: #0d1117; border: none; padding: 12px; font-weight: bold; font-size: 16px; cursor: pointer; border-radius: 4px; transition: 0.3s; }
            input[type="submit"]:hover { background-color: #00cc00; box-shadow: 0 0 10px rgba(0, 255, 0, 0.5); }
            .resultado { margin-top: 30px; padding: 15px; background-color: #0d1117; border-left: 4px solid #00ff00; border-radius: 4px; }
            .erro { border-left: 4px solid #ff0000; color: #ff3333; }
            ul { list-style: none; padding: 0; margin: 0; }
            li { margin-bottom: 10px; font-size: 14px; }
            strong { color: #ffffff; }
        </style>
    </head>
    <body>
        <div class="container">
            <h2>IP Tracker (Recon)</h2>
            <p class="subtitle">Mapeamento de Infraestrutura e Geolocalização</p>
            
            <form method="POST">
                <input type="text" name="ip_alvo" placeholder="Digite o IP (Ex: 8.8.8.8)" value="{{ ip_pesquisado }}" required>
                <input type="submit" value="RASTREAR IP">
            </form>

            {% if resultado %}
                <div class="resultado {% if resultado.status == 'erro' %}erro{% endif %}">
                    {% if resultado.status == 'sucesso' %}
                        <h3>[+] Dados Coletados:</h3>
                        <ul>
                            <li><strong>IP Alvo:</strong> {{ resultado.ip }}</li>
                            <li><strong>País:</strong> {{ resultado.pais }}</li>
                            <li><strong>Estado/Região:</strong> {{ resultado.estado }}</li>
                            <li><strong>Cidade:</strong> {{ resultado.cidade }}</li>
                            <li><strong>Provedor (ISP):</strong> {{ resultado.provedor }}</li>
                            <li><strong>Organização:</strong> {{ resultado.organizacao }}</li>
                            <li><strong>Latitude / Longitude:</strong> {{ resultado.lat_lon }}</li>
                        </ul>
                    {% else %}
                        <h3>[-] Falha no Rastreamento</h3>
                        <p>{{ resultado.mensagem }}</p>
                    {% endif %}
                </div>
            {% endif %}
        </div>
    </body>
    </html>
    """
    return render_template_string(html_interface, resultado=resultado, ip_pesquisado=ip_pesquisado)

if __name__ == '__main__':
    port = int(os.environ.get("PORT", 8080))
    app.run(host='0.0.0.0', port=port)
