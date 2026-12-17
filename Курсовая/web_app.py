"""Веб-приложение визуализации хеш-таблицы с открытой адресацией (Тема 18)."""
import json
import os
import random
import threading
import webbrowser
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from hash_table import HashTable

STATE = {
    "ht": HashTable(capacity=16, strategy="linear"),
    "app_ht": HashTable(capacity=23, strategy="double"),
}
for k, v in [(24101, "Иванов И. (гр. 543)"), (24124, "Петров П. (гр. 543)"), (24147, "Сидоров С. (гр. 544)")]:
    STATE["app_ht"].insert(k, v)

def serialize_ht(ht):
    cl = ht.find_clusters(min_len=2)
    cl_idx = sorted(ht.get_cluster_indices(min_len=2))
    slots = []
    for i, s in enumerate(ht.slots):
        st = "OCCUPIED" if s.is_occupied() else ("DELETED" if s.is_deleted else "EMPTY")
        slots.append({"idx": i, "status": st, "key": s.key, "value": s.value, "in_cluster": i in cl_idx})
    return {
        "capacity": ht.capacity,
        "strategy": ht.strategy,
        "size": ht.size,
        "load_factor": round(ht.load_factor(), 4),
        "clusters": [[st, ln] for st, ln in cl],
        "slots": slots,
    }

def parse_key(raw):
    s = str(raw).strip()
    return int(s) if s.lstrip("-").isdigit() and s != "" else s

def run_benchmark():
    alphas = [round(0.1 * i, 1) for i in range(1, 10)]
    res = {s: [] for s in ("linear", "quadratic", "double")}
    for s in res:
        for a in alphas:
            tot = 0
            for _ in range(12):
                ht = HashTable(capacity=211, strategy=s)
                for k in random.sample(range(100000), int(211 * a)):
                    ht.insert(k)
                for q in random.sample(range(100000, 200000), 30):
                    tot += ht.search(q)[1]
            res[s].append(round(tot / (12 * 30), 2))
    return {"alphas": alphas, "data": res}

class HashWebHandler(BaseHTTPRequestHandler):
    def _send_json(self, payload, code=200):
        body = json.dumps(payload, ensure_ascii=False).encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def _read_json(self):
        n = int(self.headers.get("Content-Length", 0))
        return json.loads(self.rfile.read(n).decode("utf-8")) if n > 0 else {}

    def do_GET(self):
        static_dir = os.path.join(os.path.dirname(__file__), "static")
        if self.path == "/" or self.path == "/index.html":
            self._send_file(os.path.join(static_dir, "index.html"), "text/html; charset=utf-8")
        elif self.path == "/static/style.css":
            self._send_file(os.path.join(static_dir, "style.css"), "text/css; charset=utf-8")
        elif self.path == "/static/app.js":
            self._send_file(os.path.join(static_dir, "app.js"), "application/javascript; charset=utf-8")
        elif self.path == "/api/state":
            self._send_json({"vis": serialize_ht(STATE["ht"]), "app": serialize_ht(STATE["app_ht"])})
        elif self.path == "/api/benchmark":
            self._send_json(run_benchmark())
        else:
            self._send_json({"error": "Not found"}, 404)

    def _send_file(self, path, ctype):
        data = open(path, "rb").read()
        self.send_response(200)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def do_POST(self):
        body = self._read_json()
        try:
            if self.path == "/api/reset":
                STATE["ht"] = HashTable(capacity=int(body.get("capacity", 16)), strategy=body.get("strategy", "linear"))
                self._send_json({"vis": serialize_ht(STATE["ht"])})
            elif self.path == "/api/demo":
                cap = int(body.get("capacity", STATE["ht"].capacity))
                strat = body.get("strategy", STATE["ht"].strategy)
                ht = HashTable(capacity=cap, strategy=strat)
                for k in [5, 5 + cap, 5 + 2 * cap, 5 + 3 * cap, 1]:
                    ht.insert(k, f"V_{k}")
                ht.delete(5 + cap)
                STATE["ht"] = ht
                self._send_json({"vis": serialize_ht(ht)})
            elif self.path == "/api/op":
                ht, op, key = STATE["ht"], body.get("op"), parse_key(body.get("key", ""))
                val = body.get("value") or None
                fn = {"insert": lambda: ht.trace_insert(key, val), "search": lambda: ht.trace_search(key), "delete": lambda: ht.trace_delete(key)}[op]
                res, trace = fn()
                self._send_json({"result": res, "trace": trace, "vis": serialize_ht(ht)})
            elif self.path == "/api/applied":
                ht, op, key = STATE["app_ht"], body.get("op"), parse_key(body.get("key", ""))
                val = body.get("value") or None
                fn = {"insert": lambda: ht.trace_insert(key, val), "search": lambda: ht.trace_search(key), "delete": lambda: ht.trace_delete(key)}[op]
                res, trace = fn()
                self._send_json({"result": res, "trace": trace, "app": serialize_ht(ht)})
        except Exception as exc:
            self._send_json({"error": str(exc)}, 400)

if __name__ == "__main__":
    import sys
    srv = ThreadingHTTPServer(("127.0.0.1", 8000), HashWebHandler)
    print("Сервер запущен: http://127.0.0.1:8000", flush=True)
    if "--no-browser" not in sys.argv:
        threading.Timer(0.6, lambda: webbrowser.open("http://127.0.0.1:8000")).start()
    srv.serve_forever()
