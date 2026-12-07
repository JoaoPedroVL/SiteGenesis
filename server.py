#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Servidor unificado para o projeto SiteGenesis.
Serve:
  - GET /      -> index.html (redirect para o site principal no GitHub Pages)
  - GET /site/* -> arquivos estáticos de site/
  - GET /questionario/* -> arquivos estáticos de questionario/ (frontend)
  - GET /api/export, /api/codebook, /api/stats, /api/importar-jsonl -> APIs do questionário
  - POST /api/respostas -> grava resposta no SQLite do questionário
"""
import csv
import io
import json
import os
import sqlite3
import sys
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import unquote, urlparse

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
QUESTIONARIO_DIR = os.path.join(BASE_DIR, "questionario")
SITE_DIR = os.path.join(BASE_DIR, "site")
DB_PATH = os.path.join(QUESTIONARIO_DIR, "respostas.db")
JSONL_PATH = os.path.join(QUESTIONARIO_DIR, "respostas.jsonl")

# -------- Banco de dados SQLite --------
def init_db():
    conn = sqlite3.connect(DB_PATH)
    conn.execute("""
        CREATE TABLE IF NOT EXISTS respostas (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            instrumento TEXT,
            consentimento INTEGER,
            respondente TEXT,
            entrevistador TEXT,
            data_hora TEXT,
            payload TEXT
        )
    """)
    conn.commit()
    conn.close()

def gravar_registro(registro):
    for tentativa in range(5):
        try:
            conn = sqlite3.connect(DB_PATH, timeout=10)
            conn.execute(
                "INSERT INTO respostas (instrumento, consentimento, respondente, entrevistador, data_hora, payload) VALUES (?, ?, ?, ?, ?, ?)",
                (
                    registro.get("instrumento", ""),
                    1 if registro.get("consentimento") else 0,
                    registro.get("respondente", ""),
                    registro.get("entrevistador", ""),
                    registro.get("data_hora", ""),
                    json.dumps(registro, ensure_ascii=False)
                )
            )
            conn.commit()
            conn.close()
            return True
        except sqlite3.OperationalError as e:
            if tentativa < 4:
                import time
                time.sleep(0.2 * (tentativa + 1))
            else:
                raise

def ler_registros():
    if not os.path.exists(DB_PATH):
        return []
    conn = sqlite3.connect(DB_PATH)
    cur = conn.execute("SELECT payload FROM respostas ORDER BY id")
    registros = [json.loads(row[0]) for row in cur.fetchall()]
    conn.close()
    return registros

def total_por_instrumento(registros, iid):
    return sum(1 for r in registros if r.get("instrumento") == iid and r.get("consentimento"))

# -------- Export CSV --------
INSTRUMENTOS = ["A", "B", "C", "D"]

def opcoes_de(q):
    return q.get("opcoes", [])

def perguntas_de(inst):
    for secao in inst.get("secoes", []):
        for q in secao.get("perguntas", []):
            yield q

def _valor(reg, qid, tipo, extra):
    respostas = reg.get("respostas", {}) or {}
    v = respostas.get(qid)
    if v is None:
        return ""
    if tipo == "single":
        return v
    if tipo == "multi":
        if isinstance(v, list):
            return "|".join(str(x) for x in v)
        return str(v)
    if tipo == "grupo":
        if isinstance(v, dict):
            return v.get(extra, "")
        return ""
    if tipo == "tabela":
        if isinstance(v, dict):
            linha, coluna = extra
            return ((v.get(linha) or {}).get(coluna, ""))
        return ""
    return str(v)

def carregar_schema():
    schema_path = os.path.join(QUESTIONARIO_DIR, "schema.json")
    with open(schema_path, "r", encoding="utf-8") as f:
        return json.load(f)

def montar_colunas_por_instrumento(schema):
    colunas = {}
    for inst in schema.get("instrumentos", []):
        iid = inst["id"]
        cols = []
        for secao in inst.get("secoes", []):
            for q in secao.get("perguntas", []):
                qid = q["id"]
                tipo = q.get("tipo", "single")
                if tipo in ("single",) or q.get("opcoes"):
                    cols.append((qid, qid, tipo, None))
                elif tipo == "multi":
                    for i, _ in enumerate(q.get("opcoes", []), start=1):
                        cols.append((f"{qid}_{i:02d}", qid, tipo, None))
                elif tipo == "group":
                    for campo in q.get("campos", []):
                        cols.append((f"{qid}_{campo['chave']}", qid, tipo, campo["chave"]))
                elif tipo == "table":
                    for linha in q.get("linhas", []):
                        for coluna in q.get("colunas", []):
                            cols.append((f"{qid}_{linha['chave']}_{coluna['chave']}", qid, tipo, (linha["chave"], coluna["chave"])))
        colunas[iid] = cols
    return colunas

SCHEMA = None
COLUNAS_POR_INSTRUMENTO = None

def exportar_csv(registros):
    global SCHEMA, COLUNAS_POR_INSTRUMENTO
    if SCHEMA is None:
        SCHEMA = carregar_schema()
        COLUNAS_POR_INSTRUMENTO = montar_colunas_por_instrumento(SCHEMA)
    buf = io.StringIO()
    w = csv.writer(buf, lineterminator="\r\n")
    cabecalho = ["instrumento", "consentimento", "respondente", "entrevistador", "data_hora"]
    for iid in INSTRUMENTOS:
        for coluna, qid, tipo, extra in COLUNAS_POR_INSTRUMENTO.get(iid, []):
            cabecalho.append(coluna)
    w.writerow(cabecalho)
    for reg in registros:
        base = [
            reg.get("instrumento", ""),
            1 if reg.get("consentimento") else 0,
            reg.get("respondente", ""),
            reg.get("entrevistador", ""),
            reg.get("data_hora", ""),
        ]
        linha = list(base)
        for iid in INSTRUMENTOS:
            for coluna, qid, tipo, extra in COLUNAS_POR_INSTRUMENTO.get(iid, []):
                if reg.get("instrumento") == iid:
                    linha.append(_valor(reg, qid, tipo, extra))
                else:
                    linha.append("")
        w.writerow(linha)
    return ("\ufeff" + buf.getvalue()).encode("utf-8")

def exportar_codebook():
    global SCHEMA
    if SCHEMA is None:
        SCHEMA = carregar_schema()
    linhas = []
    for inst in SCHEMA.get("instrumentos", []):
        for q in perguntas_de(inst):
            t = q.get("tipo", "single")
            opcoes = opcoes_de(q)
            if t == "single" or opcoes:
                for i, rotulo in enumerate(opcoes, start=1):
                    linhas.append([inst["id"], q["id"], q["rotulo"], t, i, rotulo])
            elif t == "multi":
                for i, rotulo in enumerate(q.get("opcoes", []), start=1):
                    linhas.append([inst["id"], f"{q['id']}_{i:02d}", q["rotulo"] + " (dummy 1=selecionado)", t, 1, rotulo])
            elif t == "group":
                for campo in q.get("campos", []):
                    linhas.append([inst["id"], f"{q['id']}_{campo['chave']}", q["rotulo"] + " — " + campo["rotulo"], campo.get("tipo", ""), "", ""])
            elif t == "table":
                for linha_q in q.get("linhas", []):
                    for coluna in q.get("colunas", []):
                        linhas.append([inst["id"], f"{q['id']}_{linha_q['chave']}_{coluna['chave']}",
                                       q["rotulo"] + " — " + linha_q["rotulo"] + " — " + coluna["rotulo"],
                                       coluna.get("tipo", ""), "", ""])
            else:
                linhas.append([inst["id"], q["id"], q["rotulo"], t, "", ""])
    buf = io.StringIO()
    w = csv.writer(buf, lineterminator="\r\n")
    w.writerow(["instrumento", "variavel", "rotulo", "tipo", "codigo", "rotulo_codigo"])
    for l in linhas:
        w.writerow(l)
    return ("\ufeff" + buf.getvalue()).encode("utf-8")

# -------- HTTP Handler --------
class Handler(BaseHTTPRequestHandler):
    protocol_version = "HTTP/1.1"

    def log_message(self, fmt, *args):
        sys.stderr.write("%s - %s\n" % (self.address_string(), fmt % args))

    def _send(self, code, body, content_type, extra_headers=None):
        self.send_response(code)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Headers", "Content-Type")
        self.send_header("Access-Control-Allow-Methods", "GET, POST, OPTIONS")
        for k, v in (extra_headers or {}).items():
            self.send_header(k, v)
        self.end_headers()
        self.wfile.write(body)

    def _json(self, code, obj):
        self._send(code, json.dumps(obj, ensure_ascii=False).encode("utf-8"),
                   "application/json; charset=utf-8")

    def _arquivo(self, caminho, content_type):
        try:
            with open(caminho, "rb") as f:
                body = f.read()
        except FileNotFoundError:
            self._json(404, {"erro": "arquivo nao encontrado: %s" % os.path.basename(caminho)})
            return
        self._send(200, body, content_type)

    def do_OPTIONS(self):
        self._send(204, "", "text/plain")

    def do_GET(self):
        caminho = self.path.split("?")[0]
        caminho_decodado = unquote(caminho)

        if caminho_decodado == "/":
            self._arquivo(os.path.join(BASE_DIR, "index.html"), "text/html; charset=utf-8")
        elif caminho_decodado.startswith("/site/"):
            rel = caminho_decodado[len("/site/"):]
            self._arquivo(os.path.join(SITE_DIR, rel), "text/html; charset=utf-8")
        elif caminho_decodado.startswith("/questionario/"):
            rel = caminho_decodado[len("/questionario/"):]
            if not rel or rel == "/":
                rel = "index.html"
            self._arquivo(os.path.join(QUESTIONARIO_DIR, rel), "text/html; charset=utf-8")
        elif caminho_decodado == "/api/export":
            registros = ler_registros()
            body = exportar_csv(registros)
            self._send(200, body, "text/csv; charset=utf-8",
                       {"Content-Disposition": 'attachment; filename="genesis-rio-doce-2026-respostas.csv"'})
        elif caminho_decodado == "/api/codebook":
            body = exportar_codebook()
            self._send(200, body, "text/csv; charset=utf-8",
                       {"Content-Disposition": 'attachment; filename="genesis-rio-doce-2026-codebook.csv"'})
        elif caminho_decodado == "/api/stats":
            registros = ler_registros()
            stats = {"total": len(registros), "por_instrumento": {}}
            for iid in INSTRUMENTOS:
                stats["por_instrumento"][iid] = total_por_instrumento(registros, iid)
            self._json(200, stats)
        elif caminho_decodado == "/api/importar-jsonl":
            if not os.path.exists(JSONL_PATH):
                self._json(404, {"erro": "respostas.jsonl não encontrado"})
                return
            importados = 0
            with open(JSONL_PATH, "r", encoding="utf-8") as f:
                for linha in f:
                    linha = linha.strip()
                    if not linha:
                        continue
                    try:
                        reg = json.loads(linha)
                        gravar_registro(reg)
                        importados += 1
                    except Exception:
                        pass
            self._json(200, {"importados": importados})
        elif caminho_decodado == "/api/health":
            self._json(200, {"ok": True})
        else:
            self._json(404, {"erro": "rota desconhecida: %s" % caminho_decodado})

    def do_POST(self):
        caminho = self.path.split("?")[0]
        if caminho == "/api/respostas":
            try:
                length = int(self.headers.get("Content-Length", 0))
                body = self.rfile.read(length)
                registro = json.loads(body.decode("utf-8"))
                gravar_registro(registro)
                registros = ler_registros()
                iid = registro.get("instrumento", "")
                self._json(201, {
                    "ok": True,
                    "total": len(registros),
                    "total_instrumento": total_por_instrumento(registros, iid)
                })
            except Exception as e:
                self._json(500, {"erro": str(e)})
        else:
            self._json(404, {"erro": "rota desconhecida"})

if __name__ == "__main__":
    init_db()
    porta = int(sys.argv[1]) if len(sys.argv) > 1 else int(os.environ.get("PORT", "8000"))
    print("Servidor unificado no ar: http://localhost:%d" % porta)
    ThreadingHTTPServer(("0.0.0.0", porta), Handler).serve_forever()
