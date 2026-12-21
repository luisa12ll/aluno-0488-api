from flask import Flask, jsonify, request

ALUNO = "0488"
app = Flask(f"aluno-{ALUNO}-api")
CLIENTES = {}   # dado simulado só para o lab

@app.after_request
def identifica(resp):
    resp.headers["X-Aluno"] = ALUNO
    return resp

@app.get("/health")
def health():
    return jsonify(status="ok", servico=f"aluno-{ALUNO}-api"), 200

@app.put("/clientes/<int:cid>")
def atualiza_cliente(cid):
    dados = request.get_json(silent=True)
    if not isinstance(dados, dict) or not str(dados.get("nome", "")).strip():
        return jsonify(erro="campo 'nome' é obrigatório", servico=f"aluno-{ALUNO}-api"), 400
    CLIENTES[cid] = {"id": cid, "nome": dados["nome"]}
    return jsonify(CLIENTES[cid]), 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)
