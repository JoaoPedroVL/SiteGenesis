#!/usr/bin/env python3
"""
Backend dos Questionários - Ecossistema Rio Doce Genesis 2026.

Python 3 puro (biblioteca padrao). Sem dependencias, sem custo.

Uso:
    python3 server.py            # porta 8000
    python3 server.py 8080       # porta customizada
    PORT=8080 python3 server.py  # idem, via env

Rotas:
    GET  /                -> serve index.html
    GET  /schema.json     -> schema dos 4 instrumentos
    POST /api/respostas   -> grava uma resposta (SQLite) e devolve o total
    GET  /api/export      -> CSV consolidado (wide, com dummies para multipla escolha)
    GET  /api/codebook    -> CSV de dicionario de variaveis
    GET  /api/respostas   -> JSON com todas as respostas
    GET  /api/stats       -> total por instrumento e geral (JSON)
    GET  /api/importar-jsonl -> migra respostas.jsonl para SQLite (opcional)
    GET  /health          -> ok

Arquivos gerados ao lado deste script:
    respostas.db          (SQLite, substitui respostas.jsonl)
    respostas.jsonl       (mantido apenas para migracao, se existir)

Variaveis de ambiente:
    PORT         porta do servidor (padrao 8000)
    CORS_ORIGIN  valor do header Access-Control-Allow-Origin (padrao "*")
"""
import csv
import io
import json
import os
import sqlite3
import sys
import time
from datetime import datetime, timezone
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
INDEX_PATH = os.path.join(BASE_DIR, "index.html")
SCHEMA_PATH = os.path.join(BASE_DIR, "schema.json")
DB_PATH = os.path.join(BASE_DIR, "respostas.db")
JSONL_PATH = os.path.join(BASE_DIR, "respostas.jsonl")

CORS_ORIGIN = os.environ.get("CORS_ORIGIN", "*")

with open(SCHEMA_PATH, encoding="utf-8") as f:
    SCHEMA = json.load(f)

INSTRUMENTOS = {i["id"]: i for i in SCHEMA["instrumentos"]}
ESCALAS = SCHEMA["escalas"]


# ---------------------------------------------------------------- banco SQLite

def get_conn():
    """Abre conexao SQLite com WMI para melhor concorrencia de escrita."""
    conn = sqlite3.connect(DB_PATH, timeout=30, isolation_level=None)
    conn.execute("PRAGMA journal_mode=WAL")
    conn.execute("PRAGMA synchronous=NORMAL")
    return conn


def init_db():
    conn = get_conn()
    try:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS respostas (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                instrumento TEXT NOT NULL,
                consentimento INTEGER NOT NULL,
                respondente TEXT,
                entrevistador TEXT,
                data_hora TEXT NOT NULL,
                payload TEXT NOT NULL
            )
        """)
        conn.execute("CREATE INDEX IF NOT EXISTS idx_respostas_instrumento "
                     "ON respostas(instrumento)")
        conn.execute("CREATE INDEX IF NOT EXISTS idx_respostas_data_hora "
                     "ON respostas(data_hora)")
    finally:
        conn.close()


def ler_registros():
    """Lê todas as respostas do SQLite como lista de dicionarios (compatível com JSONL)."""
    conn = get_conn()
    try:
        cur = conn.execute(
            "SELECT instrumento, consentimento, respondente, entrevistador, "
            "data_hora, payload FROM respostas ORDER BY id"
        )
        out = []
        for instrumento, consentimento, respondente, entrevistador, data_hora, payload in cur.fetchall():
            reg = json.loads(payload)
            reg["instrumento"] = instrumento
            reg["consentimento"] = bool(consentimento)
            reg["respondente"] = respondente or ""
            reg["entrevistador"] = entrevistador or ""
            reg["data_hora"] = data_hora
            out.append(reg)
        return out
    finally:
        conn.close()


def gravar_registro(reg):
    """Grava uma resposta no SQLite com retry curto em caso de bloqueio de escrita."""
    payload = json.dumps(reg, ensure_ascii=False)
    ultimo_erro = None
    for tentativa in range(5):
        try:
            conn = get_conn()
            try:
                conn.execute(
                    "INSERT INTO respostas "
                    "(instrumento, consentimento, respondente, entrevistador, data_hora, payload) "
                    "VALUES (?, ?, ?, ?, ?, ?)",
                    (
                        reg["instrumento"],
                        1 if reg.get("consentimento") else 0,
                        reg.get("respondente", "") or "",
                        reg.get("entrevistador", "") or "",
                        reg.get("data_hora", ""),
                        payload,
                    ),
                )
                return
            finally:
                conn.close()
        except sqlite3.OperationalError as e:
            ultimo_erro = e
            time.sleep(0.05 * (tentativa + 1))
    raise ultimo_erro


def total_geral():
    conn = get_conn()
    try:
        cur = conn.execute("SELECT COUNT(*) FROM respostas")
        return cur.fetchone()[0]
    finally:
        conn.close()


def total_por_instrumento_db():
    conn = get_conn()
    try:
        cur = conn.execute(
            "SELECT instrumento, COUNT(*) FROM respostas GROUP BY instrumento"
        )
        return {iid: 0 for iid in INSTRUMENTOS} | {
            row[0]: row[1] for row in cur.fetchall()
        }
    finally:
        conn.close()


def importar_jsonl():
    """Migra respostas.jsonl para o SQLite, se existir. Retorna quantidade importada."""
    if not os.path.exists(JSONL_PATH):
        return 0
    n = 0
    with open(JSONL_PATH, encoding="utf-8") as f:
        for linha in f:
            linha = linha.strip()
            if not linha:
                continue
            try:
                reg = json.loads(linha)
            except json.JSONDecodeError:
                continue
            if "data_hora" not in reg:
                reg["data_hora"] = datetime.now(timezone.utc).isoformat(timespec="seconds")
            gravar_registro(reg)
            n += 1
    return n


# ---------------------------------------------------------------- CSV

def _valor(reg, qid, tipo, extra):
    respostas = reg.get("respostas") or {}
    v = respostas.get(qid)
    if v is None:
        return ""
    if tipo == "codigo":
        return v
    if tipo == "dummy":
        return 1 if isinstance(v, list) and extra in v else 0
    if tipo == "valor":
        return v
    if tipo == "grupo":
        return (v or {}).get(extra, "")
    if tipo == "tabela":
        linha, coluna = extra
        return ((v or {}).get(linha) or {}).get(coluna, "")
    return ""


def exportar_csv():
    registros = ler_registros()
    buf = io.StringIO()
    w = csv.writer(buf, lineterminator="\r\n")
    w.writerow(CABECALHO)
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
            for coluna, qid, tipo, extra in COLUNAS_POR_INSTRUMENTO[iid]:
                if reg.get("instrumento") == iid:
                    linha.append(_valor(reg, qid, tipo, extra))
                else:
                    linha.append("")
        w.writerow(linha)
    return ("\ufeff" + buf.getvalue()).encode("utf-8")


def exportar_codebook():
    linhas = []
    for inst in SCHEMA["instrumentos"]:
        for q in perguntas_de(inst):
            t = q["tipo"]
            if t in ("single",) or t in ESCALAS:
                for i, rotulo in enumerate(opcoes_de(q), start=1):
                    linhas.append([inst["id"], q["id"], q["rotulo"], t, i, rotulo])
            elif t == "multi":
                for i, rotulo in enumerate(q.get("opcoes", []), start=1):
                    linhas.append([inst["id"], "%s_%02d" % (q["id"], i),
                                   q["rotulo"] + " (dummy 1=selecionado)", t, 1, rotulo])
            elif t == "group":
                for campo in q.get("campos", []):
                    linhas.append([inst["id"], "%s_%s" % (q["id"], campo["chave"]),
                                   q["rotulo"] + " — " + campo["rotulo"], campo["tipo"], "", ""])
            elif t == "table":
                for linha in q.get("linhas", []):
                    for coluna in q.get("colunas", []):
                        linhas.append([inst["id"], "%s_%s_%s" % (q["id"], linha["chave"], coluna["chave"]),
                                       q["rotulo"] + " — " + linha["rotulo"] + " — " + coluna["rotulo"],
                                       coluna["tipo"], "", ""])
            else:
                linhas.append([inst["id"], q["id"], q["rotulo"], t, "", ""])
    buf = io.StringIO()
    w = csv.writer(buf, lineterminator="\r\n")
    w.writerow(["instrumento", "variavel", "rotulo", "tipo", "codigo", "rotulo_codigo"])
    for l in linhas:
        w.writerow(l)
    return ("\ufeff" + buf.getvalue()).encode("utf-8")


# ---------------------------------------------------------------- colunas

def perguntas_de(inst):
    for secao in inst["secoes"]:
        for q in secao["perguntas"]:
            yield q


def opcoes_de(q):
    if q["tipo"] in ESCALAS:
        return ESCALAS[q["tipo"]]
    return q.get("opcoes", [])


def colunas_de(inst):
    """Lista de (coluna_csv, pergunta_id, tipo_campo, chave_extra)."""
    cols = []
    for q in perguntas_de(inst):
        t = q["tipo"]
        if t in ("single",) or t in ESCALAS:
            cols.append((q["id"], q["id"], "codigo", None))
        elif t == "multi":
            for i, _ in enumerate(q.get("opcoes", []), start=1):
                cols.append(("%s_%02d" % (q["id"], i), q["id"], "dummy", i))
        elif t in ("number", "text", "textarea"):
            cols.append((q["id"], q["id"], "valor", None))
        elif t == "group":
            for campo in q.get("campos", []):
                cols.append(("%s_%s" % (q["id"], campo["chave"]), q["id"], "grupo", campo["chave"]))
        elif t == "table":
            for linha in q.get("linhas", []):
                for coluna in q.get("colunas", []):
                    cols.append(("%s_%s_%s" % (q["id"], linha["chave"], coluna["chave"]),
                                 q["id"], "tabela", (linha["chave"], coluna["chave"])))
    return cols


COLUNAS_POR_INSTRUMENTO = {iid: colunas_de(inst) for iid, inst in INSTRUMENTOS.items()}
CABECALHO = ["instrumento", "consentimento", "respondente", "entrevistador", "data_hora"]
for iid in INSTRUMENTOS:
    CABECALHO.extend(c[0] for c in COLUNAS_POR_INSTRUMENTO[iid])


def total_por_instrumento(registros, iid):
    return sum(1 for r in registros if r.get("instrumento") == iid and r.get("consentimento"))


# ---------------------------------------------------------------- HTTP

class Handler(BaseHTTPRequestHandler):
    protocol_version = "HTTP/1.1"

    def log_message(self, fmt, *args):
        sys.stderr.write("%s - %s\n" % (self.address_string(), fmt % args))

    def _send(self, code, body, content_type, extra_headers=None):
        self.send_response(code)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.send_header("Access-Control-Allow-Origin", CORS_ORIGIN)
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
        # Preflight CORS
        self._send(204, b"", "text/plain")

    def do_GET(self):
        caminho = self.path.split("?")[0]
        if caminho in ("/", "/index.html"):
            self._arquivo(INDEX_PATH, "text/html; charset=utf-8")
        elif caminho == "/schema.json":
            self._arquivo(SCHEMA_PATH, "application/json; charset=utf-8")
        elif caminho == "/api/export":
            self._send(200, exportar_csv(), "text/csv; charset=utf-8",
                       {"Content-Disposition": 'attachment; filename="genesis-rio-doce-2026-respostas.csv"'})
        elif caminho == "/api/codebook":
            self._send(200, exportar_codebook(), "text/csv; charset=utf-8",
                       {"Content-Disposition": 'attachment; filename="genesis-rio-doce-2026-codebook.csv"'})
        elif caminho == "/api/respostas":
            registros = ler_registros()
            self._json(200, {"total": len(registros), "respostas": registros})
        elif caminho == "/api/stats":
            self._json(200, {
                "total": total_geral(),
                "por_instrumento": total_por_instrumento_db(),
            })
        elif caminho == "/api/importar-jsonl":
            n = importar_jsonl()
            self._json(200, {"importados": n})
        elif caminho == "/health":
            self._json(200, {"ok": True})
        else:
            self._json(404, {"erro": "rota desconhecida"})

    def do_POST(self):
        if self.path.split("?")[0] != "/api/respostas":
            self._json(404, {"erro": "rota desconhecida"})
            return
        try:
            tamanho = int(self.headers.get("Content-Length", 0))
        except ValueError:
            tamanho = 0
        if tamanho <= 0 or tamanho > 2_000_000:
            self._json(400, {"erro": "corpo vazio ou grande demais"})
            return
        try:
            payload = json.loads(self.rfile.read(tamanho).decode("utf-8"))
        except (UnicodeDecodeError, json.JSONDecodeError):
            self._json(400, {"erro": "JSON invalido"})
            return

        iid = payload.get("instrumento")
        if iid not in INSTRUMENTOS:
            self._json(422, {"erro": "instrumento invalido (use A, B, C ou D)"})
            return
        consent = payload.get("consentimento")
        if not isinstance(consent, bool):
            self._json(422, {"erro": "campo consentimento deve ser true/false"})
            return
        respostas = payload.get("respostas") or {}
        if consent and not isinstance(respostas, dict):
            self._json(422, {"erro": "campo respostas deve ser um objeto"})
            return

        reg = {
            "instrumento": iid,
            "consentimento": consent,
            "respondente": str(payload.get("respondente") or "")[:120],
            "entrevistador": str(payload.get("entrevistador") or "")[:120],
            "data_hora": datetime.now(timezone.utc).isoformat(timespec="seconds"),
            "respostas": respostas if consent else {},
            "meta": {"user_agent": (self.headers.get("User-Agent") or "")[:200]},
        }
        try:
            gravar_registro(reg)
        except sqlite3.OperationalError as e:
            self._json(503, {"erro": "servidor ocupado, tente novamente em instantes"})
            return

        registros = ler_registros()
        self._json(201, {
            "ok": True,
            "total": len(registros),
            "total_instrumento": total_por_instrumento(registros, iid),
        })


if __name__ == "__main__":
    init_db()
    porta = int(sys.argv[1]) if len(sys.argv) > 1 else int(os.environ.get("PORT", "8000"))
    print("Questionarios no ar: http://localhost:%d" % porta)
    print("Dados (SQLite): %s" % DB_PATH)
    print("CSV:   http://localhost:%d/api/export" % porta)
    print("Stats: http://localhost:%d/api/stats" % porta)
    print("CORS_ORIGIN=%s" % CORS_ORIGIN)
    print("Ctrl+C para parar.")
    ThreadingHTTPServer(("0.0.0.0", porta), Handler).serve_forever()
