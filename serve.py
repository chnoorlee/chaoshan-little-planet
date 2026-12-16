#!/usr/bin/env python3
"""本地静态服务器：启动游戏开发预览（python serve.py [port] [directory]）"""
import http.server
import socketserver
import sys
import os

PORT = int(sys.argv[1]) if len(sys.argv) > 1 else 8080
os.chdir(sys.argv[2] if len(sys.argv) > 2 else os.path.dirname(os.path.abspath(__file__)))


class Handler(http.server.SimpleHTTPRequestHandler):
    """禁用缓存，方便反复修改预览。"""

    # Some Windows MIME registries serve Pyodide modules as plain text.
    extensions_map = {**http.server.SimpleHTTPRequestHandler.extensions_map,
                      ".mjs": "text/javascript", ".wasm": "application/wasm"}

    def end_headers(self):
        self.send_header("Cache-Control", "no-store")
        super().end_headers()


class Server(socketserver.ThreadingTCPServer):
    """多线程，避免浏览器并发请求阻塞。"""

    allow_reuse_address = True
    daemon_threads = True


with Server(("127.0.0.1", PORT), Handler) as httpd:
    print(f"http://127.0.0.1:{PORT}/", flush=True)
    httpd.serve_forever()
