# -*- coding: utf-8 -*-
"""
Servidor HTTP leve para o Apex Gourmet
Sincroniza automaticamente as alterações do frontend diretamente nos arquivos clientes.json e pedidos.json no disco.
Sem dependências externas (utiliza apenas a biblioteca padrão do Python).
"""

import http.server
import json
import os
import socketserver
import sys

# Importa as funções de análise estatística do arquivo analise.py
from analise import clientes_inativos, combos_frequentes, ranking_clientes, resumo_vendas, vendas_por_dia, vendas_por_unidade

PORT = 8000
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
CLIENTES_FILE = os.path.join(BASE_DIR, "clientes.json")
PEDIDOS_FILE = os.path.join(BASE_DIR, "pedidos.json")

class ApexRequestHandler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=BASE_DIR, **kwargs)

    def end_headers(self):
        # Permite requisições tanto de http://localhost:8000 quanto de file://
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Methods", "GET, POST, OPTIONS")
        self.send_header("Access-Control-Allow-Headers", "Content-Type")
        self.send_header("Cache-Control", "no-cache, no-store, must-revalidate")
        super().end_headers()

    def do_OPTIONS(self):
        self.send_response(200, "OK")
        self.end_headers()

    def _enviar_json(self, dados, status=200):
        """Converte os dados para JSON e envia a resposta HTTP para quem chamou."""
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.end_headers()
        # default=int evita erro caso algum número venha no formato do Pandas/NumPy
        texto_json = json.dumps(dados, ensure_ascii=False, indent=2, default=int)
        self.wfile.write(texto_json.encode("utf-8"))

    def do_GET(self):
        # API: Obter clientes
        if self.path.startswith("/api/clientes"):
            if os.path.exists(CLIENTES_FILE):
                try:
                    with open(CLIENTES_FILE, "r", encoding="utf-8") as f:
                        data = json.load(f)
                except Exception as e:
                    data = []
            else:
                data = []

            self.send_response(200)
            self.send_header("Content-Type", "application/json; charset=utf-8")
            self.end_headers()
            self.wfile.write(json.dumps(data, ensure_ascii=False, indent=2).encode("utf-8"))
            return

        # API: Obter pedidos
        if self.path.startswith("/api/pedidos"):
            if os.path.exists(PEDIDOS_FILE):
                try:
                    with open(PEDIDOS_FILE, "r", encoding="utf-8") as f:
                        data = json.load(f)
                except Exception as e:
                    data = []
            else:
                data = []

            self.send_response(200)
            self.send_header("Content-Type", "application/json; charset=utf-8")
            self.end_headers()
            self.wfile.write(json.dumps(data, ensure_ascii=False, indent=2).encode("utf-8"))
            return

        # Status da API
        if self.path.startswith("/api/status"):
            self.send_response(200)
            self.send_header("Content-Type", "application/json; charset=utf-8")
            self.end_headers()
            info = {
                "status": "online",
                "clientes_file": os.path.exists(CLIENTES_FILE),
                "pedidos_file": os.path.exists(PEDIDOS_FILE)
            }
            self.wfile.write(json.dumps(info).encode("utf-8"))
            return

        # Nova rotas de vendas
        if self.path.startswith("/api/vendas/resumo"):
            try:
                data = resumo_vendas()
                self._enviar_json(data)
            except Exception as e:
                print(f"[ERRO] resumo_vendas: {e}")
                self._enviar_json({"erro": str(e)}, status=500)
            return
        if self.path.startswith("/api/vendas/unidades"):
            try:
                data = vendas_por_unidade()
                self._enviar_json(data)
            except Exception as e:
                print(f"[ERRO] vendas_por_unidade: {e}")
                self._enviar_json({"erro": str(e)}, status=500)
            return
        if self.path.startswith("/api/vendas/por-dia"):
            try:
                data = vendas_por_dia()
                self._enviar_json(data)
            except Exception as e:
                print(f"[ERRO] vendas_por_dia: {e}")
                self._enviar_json({"erro": str(e)}, status=500)
            return
        if self.path.startswith("/api/vendas/ranking"):
            try:
                data = ranking_clientes()
                self._enviar_json(data)
            except Exception as e:
                print(f"[ERRO] ranking_clientes: {e}")
                self._enviar_json({"erro": str(e)}, status=500)
            return
        if self.path.startswith("/api/vendas/combos"):
            try:
                data = combos_frequentes()
                self._enviar_json(data)
            except Exception as e:
                print(f"[ERRO] combos_frequentes: {e}")
                self._enviar_json({"erro": str(e)}, status=500)
            return
        if self.path.startswith("/api/vendas/inativos"):
            try:
                data = clientes_inativos()
                self._enviar_json(data)
            except Exception as e:
                print(f"[ERRO] clientes_inativos: {e}")
                self._enviar_json({"erro": str(e)}, status=500)
            return
        # New route for chart data used by frontend
        if self.path.startswith("/api/graficos/faturamento_por_unidade"):
            try:
                data = vendas_por_unidade()
                self._enviar_json(data)
            except Exception as e:
                print(f"[ERRO] faturamento_por_unidade: {e}")
                self._enviar_json({"erro": str(e)}, status=500)
            return

        # Rota padrão: entrega arquivos estáticos (index.html, etc.)
        super().do_GET()

    def do_POST(self):
        # API: Gravar clientes no arquivo clientes.json
        if self.path.startswith("/api/clientes"):
            content_length = int(self.headers.get("Content-Length", 0))
            body = self.rfile.read(content_length).decode("utf-8")
            
            try:
                dados = json.loads(body)
                if not isinstance(dados, list):
                    raise ValueError("O formato esperado é uma lista de clientes.")
                
                # Grava diretamente no arquivo clientes.json no disco
                with open(CLIENTES_FILE, "w", encoding="utf-8") as f:
                    json.dump(dados, f, ensure_ascii=False, indent=2)

                print(f"[OK] clientes.json atualizado no disco! Total de {len(dados)} clientes.")

                resposta = {
                    "sucesso": True,
                    "mensagem": f"{len(dados)} clientes gravados com sucesso no arquivo clientes.json",
                    "total": len(dados)
                }
                self.send_response(200)
                self.send_header("Content-Type", "application/json; charset=utf-8")
                self.end_headers()
                self.wfile.write(json.dumps(resposta, ensure_ascii=False).encode("utf-8"))
            except Exception as e:
                print(f"[ERRO] Falha ao gravar clientes.json: {e}")
                self.send_response(400)
                self.send_header("Content-Type", "application/json; charset=utf-8")
                self.end_headers()
                self.wfile.write(json.dumps({"sucesso": False, "erro": str(e)}).encode("utf-8"))
            return

        # API: Gravar pedidos no arquivo pedidos.json
        if self.path.startswith("/api/pedidos"):
            content_length = int(self.headers.get("Content-Length", 0))
            body = self.rfile.read(content_length).decode("utf-8")
            
            try:
                dados = json.loads(body)
                with open(PEDIDOS_FILE, "w", encoding="utf-8") as f:
                    json.dump(dados, f, ensure_ascii=False, indent=2)

                print(f"[OK] pedidos.json atualizado no disco! Total de {len(dados)} pedidos.")

                resposta = {"sucesso": True, "mensagem": "pedidos.json atualizado com sucesso"}
                self.send_response(200)
                self.send_header("Content-Type", "application/json; charset=utf-8")
                self.end_headers()
                self.wfile.write(json.dumps(resposta, ensure_ascii=False).encode("utf-8"))
            except Exception as e:
                self.send_response(400)
                self.send_header("Content-Type", "application/json; charset=utf-8")
                self.end_headers()
                self.wfile.write(json.dumps({"sucesso": False, "erro": str(e)}).encode("utf-8"))
            return

        self.send_response(404)
        self.end_headers()

def run_server():
    socketserver.TCPServer.allow_reuse_address = True
    with socketserver.TCPServer(("", PORT), ApexRequestHandler) as httpd:
        print(f"===========================================================")
        print(f"  Apex Gourmet Server rodando em:")
        print(f"  👉 http://localhost:{PORT}")
        print(f"  👉 Sincronizando diretamente com {CLIENTES_FILE}")
        print(f"===========================================================")
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print("\nServidor encerrado.")
            httpd.server_close()

if __name__ == "__main__":
    run_server()
