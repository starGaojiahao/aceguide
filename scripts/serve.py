#!/usr/bin/env python3
"""
AceGuide 本地与局域网真机预览服务器。
运行方式：python3 scripts/serve.py [port]
"""

import http.server
import os
import socket
import socketserver
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PORT = int(sys.argv[1]) if len(sys.argv) > 1 else 8080


class AceGuideHandler(http.server.SimpleHTTPRequestHandler):
    extensions_map = {
        **http.server.SimpleHTTPRequestHandler.extensions_map,
        ".js": "application/javascript; charset=utf-8",
        ".mjs": "application/javascript; charset=utf-8",
        ".css": "text/css; charset=utf-8",
        ".json": "application/json; charset=utf-8",
        ".webmanifest": "application/manifest+json; charset=utf-8",
        ".svg": "image/svg+xml",
        ".webp": "image/webp",
        ".png": "image/png",
        ".jpg": "image/jpeg",
        ".jpeg": "image/jpeg",
    }

    def end_headers(self):
        # 开发期禁用激进缓存，方便即时调试；离线缓存由 Service Worker 管理
        self.send_header("Cache-Control", "no-cache")
        super().end_headers()


def get_lan_ip():
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    try:
        s.connect(("8.8.8.8", 80))
        return s.getsockname()[0]
    except Exception:
        return "127.0.0.1"
    finally:
        s.close()


def main():
    os.chdir(ROOT)
    lan_ip = get_lan_ip()
    socketserver.TCPServer.allow_reuse_address = True
    with socketserver.TCPServer(("0.0.0.0", PORT), AceGuideHandler) as httpd:
        print("=" * 56)
        print("  AceGuide · 影石 Ace Pro 旅拍助手 本地预览服务已启动")
        print("=" * 56)
        print(f"  电脑浏览器访问:   http://127.0.0.1:{PORT}/")
        print(f"  安卓手机同Wi-Fi:  http://{lan_ip}:{PORT}/")
        print("  按 Ctrl+C 停止服务")
        print("=" * 56)
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print("\n服务已停止。")


if __name__ == "__main__":
    main()
