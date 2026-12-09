import http.server
import socketserver
import json
import os
import urllib.parse
from datetime import datetime

PORT = 8000
DIR_BASE = os.path.dirname(os.path.abspath(__file__))
ARQUIVO_CLIENTES = os.path.join(DIR_BASE, "clientes.json")
ARQUIVO_PEDIDOS = os.path.join(DIR_BASE, "pedidos.json")

class RestauranteAPIHandler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=DIR_BASE, **kwargs)

    def end_headers(self):
        # Suporte completo a CORS e Private Network Access (Chrome/Edge para file:/// e localhost)
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Private-Network', 'true')
        self.send_header('Access-Control-Allow-Methods', 'GET, POST, PUT, DELETE, OPTIONS, HEAD')
        self.send_header('Access-Control-Allow-Headers', 'Content-Type, Authorization, X-Requested-With, Access-Control-Request-Private-Network')
        self.send_header('Cache-Control', 'no-cache, no-store, must-revalidate')
        super().end_headers()

    def do_OPTIONS(self):
        self.send_response(200, "OK")
        self.end_headers()

    def _ler_body_json(self):
        try:
            length = int(self.headers.get('Content-Length', 0))
            if length > 0:
                raw = self.rfile.read(length).decode('utf-8')
                return json.loads(raw)
        except Exception as e:
            print(f"[ERRO] Falha ao ler corpo JSON: {e}")
        return None

    def _responder_json(self, dados, status=200):
        self.send_response(status)
        self.send_header('Content-Type', 'application/json; charset=utf-8')
        self.end_headers()
        self.wfile.write(json.dumps(dados, ensure_ascii=False, indent=2).encode('utf-8'))

    def do_GET(self):
        parsed = urllib.parse.urlparse(self.path)
        
        # Health check
        if parsed.path == '/api/status':
            return self._responder_json({
                'status': 'online', 
                'servidor': 'PulseDark Server',
                'arquivo_clientes': os.path.exists(ARQUIVO_CLIENTES),
                'arquivo_pedidos': os.path.exists(ARQUIVO_PEDIDOS),
                'hora': datetime.now().strftime('%H:%M:%S')
            })

        # Obter clientes diretamente de clientes.json no disco
        elif parsed.path == '/api/clientes':
            if os.path.exists(ARQUIVO_CLIENTES):
                with open(ARQUIVO_CLIENTES, 'r', encoding='utf-8') as f:
                    try:
                        clientes = json.load(f)
                    except Exception:
                        clientes = []
            else:
                clientes = []
            print(f"[GET /api/clientes] Retornando {len(clientes)} clientes de clientes.json")
            return self._responder_json(clientes)

        # Obter pedidos diretamente de pedidos.json no disco
        elif parsed.path == '/api/pedidos':
            if os.path.exists(ARQUIVO_PEDIDOS):
                with open(ARQUIVO_PEDIDOS, 'r', encoding='utf-8') as f:
                    try:
                        pedidos = json.load(f)
                    except Exception:
                        pedidos = []
            else:
                pedidos = []
            return self._responder_json(pedidos)

        # Servir arquivos normais (index.html, etc.)
        return super().do_GET()

    def do_POST(self):
        parsed = urllib.parse.urlparse(self.path)

        # Salvar lista completa em clientes.json
        if parsed.path in ('/api/clientes/salvar-todos', '/api/salvar-clientes'):
            dados = self._ler_body_json()
            if isinstance(dados, list):
                with open(ARQUIVO_CLIENTES, 'w', encoding='utf-8') as f:
                    json.dump(dados, f, ensure_ascii=False, indent=2)
                print(f"[ARQUIVO SALVO] clientes.json atualizado no disco com {len(dados)} clientes!")
                return self._responder_json({
                    'sucesso': True, 
                    'total': len(dados), 
                    'mensagem': f'{len(dados)} clientes salvos com sucesso em clientes.json!'
                })
            return self._responder_json({'sucesso': False, 'erro': 'Dados enviados devem ser uma lista'}, 400)

        # Adicionar novo cliente em clientes.json
        elif parsed.path == '/api/clientes':
            novo = self._ler_body_json()
            if not novo:
                return self._responder_json({'erro': 'Corpo vazio'}, 400)

            clientes = []
            if os.path.exists(ARQUIVO_CLIENTES):
                with open(ARQUIVO_CLIENTES, 'r', encoding='utf-8') as f:
                    try:
                        clientes = json.load(f)
                    except Exception:
                        clientes = []

            cpf_novo = str(novo.get('cpf', '')).replace('.', '').replace('-', '').strip()
            # Impede duplicidade de CPF
            if any(str(c.get('cpf', '')).replace('.', '').replace('-', '').strip() == cpf_novo for c in clientes):
                return self._responder_json({'erro': 'Cliente com este CPF já existe'}, 409)

            clientes.append(novo)
            with open(ARQUIVO_CLIENTES, 'w', encoding='utf-8') as f:
                json.dump(clientes, f, ensure_ascii=False, indent=2)

            print(f"[ARQUIVO SALVO] Novo cliente '{novo.get('nome')}' adicionado ao clientes.json! Total: {len(clientes)}")
            return self._responder_json({'sucesso': True, 'cliente': novo, 'total': len(clientes)})

        # Salvar todos os clientes e pedidos
        elif parsed.path == '/api/salvar-tudo':
            dados = self._ler_body_json()
            if not dados:
                return self._responder_json({'erro': 'Corpo vazio'}, 400)
            if 'clientes' in dados:
                with open(ARQUIVO_CLIENTES, 'w', encoding='utf-8') as f:
                    json.dump(dados['clientes'], f, ensure_ascii=False, indent=2)
            if 'pedidos' in dados:
                with open(ARQUIVO_PEDIDOS, 'w', encoding='utf-8') as f:
                    json.dump(dados['pedidos'], f, ensure_ascii=False, indent=2)
            print("[ARQUIVO SALVO] clientes.json e pedidos.json sincronizados com sucesso no disco!")
            return self._responder_json({'sucesso': True, 'mensagem': 'Arquivos gravados com sucesso no disco!'})

        return self._responder_json({'erro': 'Rota não encontrada'}, 404)

    def do_PUT(self):
        parsed = urllib.parse.urlparse(self.path)
        if parsed.path.startswith('/api/clientes'):
            dados = self._ler_body_json()
            if not dados or 'cpf' not in dados:
                return self._responder_json({'erro': 'CPF obrigatório para atualização'}, 400)

            clientes = []
            if os.path.exists(ARQUIVO_CLIENTES):
                with open(ARQUIVO_CLIENTES, 'r', encoding='utf-8') as f:
                    clientes = json.load(f)

            cpf_alvo = str(dados['cpf']).replace('.', '').replace('-', '').strip()
            atualizado = False

            for i, c in enumerate(clientes):
                c_cpf = str(c.get('cpf', '')).replace('.', '').replace('-', '').strip()
                if c_cpf == cpf_alvo:
                    clientes[i].update(dados)
                    atualizado = True
                    break

            if atualizado:
                with open(ARQUIVO_CLIENTES, 'w', encoding='utf-8') as f:
                    json.dump(clientes, f, ensure_ascii=False, indent=2)
                print(f"[ARQUIVO SALVO] Cliente CPF {cpf_alvo} atualizado no clientes.json!")
                return self._responder_json({'sucesso': True, 'cliente': clientes[i]})
            else:
                return self._responder_json({'erro': 'Cliente não encontrado'}, 404)

        return self._responder_json({'erro': 'Rota não encontrada'}, 404)

    def do_DELETE(self):
        parsed = urllib.parse.urlparse(self.path)
        query = urllib.parse.parse_qs(parsed.query)
        cpf_alvo = query.get('cpf', [None])[0]

        if not cpf_alvo:
            partes = parsed.path.strip('/').split('/')
            if len(partes) >= 3 and partes[0] == 'api' and partes[1] == 'clientes':
                cpf_alvo = partes[2]

        if not cpf_alvo:
            return self._responder_json({'erro': 'CPF não fornecido'}, 400)

        cpf_alvo_limpo = str(cpf_alvo).replace('.', '').replace('-', '').strip()

        clientes = []
        if os.path.exists(ARQUIVO_CLIENTES):
            with open(ARQUIVO_CLIENTES, 'r', encoding='utf-8') as f:
                clientes = json.load(f)

        total_antes = len(clientes)
        clientes = [c for c in clientes if str(c.get('cpf', '')).replace('.', '').replace('-', '').strip() != cpf_alvo_limpo]

        if len(clientes) < total_antes:
            with open(ARQUIVO_CLIENTES, 'w', encoding='utf-8') as f:
                json.dump(clientes, f, ensure_ascii=False, indent=2)
            print(f"[ARQUIVO SALVO] Cliente CPF {cpf_alvo_limpo} excluído do clientes.json! Restantes: {len(clientes)}")
            return self._responder_json({'sucesso': True, 'total': len(clientes)})
        else:
            return self._responder_json({'erro': 'Cliente não encontrado'}, 404)

if __name__ == '__main__':
    class ThreadedTCPServer(socketserver.ThreadingMixIn, socketserver.TCPServer):
        allow_reuse_address = True

    with ThreadedTCPServer(('0.0.0.0', PORT), RestauranteAPIHandler) as httpd:
        print(f"======================================================")
        print(f" Servidor PulseDark Ativo: http://localhost:{PORT}")
        print(f" Arquivo clientes: {ARQUIVO_CLIENTES}")
        print(f"======================================================")
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print("\nServidor encerrado.")
