#!/usr/bin/env python3
"""Servidor local do site (como `python3 -m http.server`), mas com suporte a Range.

Sem Range o navegador não consegue pular para um ponto do áudio (link com tempo, avançar e voltar) e o Safari do iPhone
nem toca MP3. O GitHub Pages já responde Range; este servidor faz o mesmo no localhost.

Uso (da raiz do projeto):  python3 .github/scripts/serve.py [PORTA] [--bind 127.0.0.1]
"""
import os
import re
import sys
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer


class Handler(SimpleHTTPRequestHandler):
    # Como no deploy (build.sh): /architecture e /architecture/ mostram docs/architecture/architecture.html
    ROTAS = {'/architecture': '/docs/architecture/architecture.html'}

    def translate_path(self, path):
        base, sep, resto = path.partition('?')
        destino = self.ROTAS.get(base.rstrip('/') or '/')
        return super().translate_path(destino + sep + resto if destino else path)

    def send_head(self):
        faixa = self.headers.get('Range')
        caminho = self.translate_path(self.path)
        if not faixa or not os.path.isfile(caminho):
            return super().send_head()
        m = re.fullmatch(r'bytes=(\d*)-(\d*)', faixa.strip())
        tamanho = os.path.getsize(caminho)
        if not m or not (m[1] or m[2]):
            return super().send_head()
        ini, fim = (int(m[1]), int(m[2]) if m[2] else tamanho - 1) if m[1] else (max(0, tamanho - int(m[2])), tamanho - 1)
        fim = min(fim, tamanho - 1)
        if ini > fim or ini >= tamanho:
            self.send_response(416)
            self.send_header('Content-Range', f'bytes */{tamanho}')
            self.end_headers()
            return None
        f = open(caminho, 'rb')
        f.seek(ini)
        self.send_response(206)
        self.send_header('Content-Type', self.guess_type(caminho))
        self.send_header('Accept-Ranges', 'bytes')
        self.send_header('Content-Range', f'bytes {ini}-{fim}/{tamanho}')
        self.send_header('Content-Length', str(fim - ini + 1))
        self.end_headers()
        self.restante = fim - ini + 1
        return f

    def copyfile(self, source, outputfile):
        restante = getattr(self, 'restante', None)
        self.restante = None
        if restante is None:
            return super().copyfile(source, outputfile)
        while restante > 0:
            bloco = source.read(min(64 * 1024, restante))
            if not bloco:
                break
            try:
                outputfile.write(bloco)
            except (BrokenPipeError, ConnectionResetError):
                break
            restante -= len(bloco)

    def end_headers(self):
        self.send_header('Accept-Ranges', 'bytes') if not any(h.startswith(b'Accept-Ranges') for h in getattr(self, '_headers_buffer', [])) else None
        super().end_headers()

    def log_message(self, formato, *args):
        if '/assets/audios/' not in self.path:
            super().log_message(formato, *args)


if __name__ == '__main__':
    args = sys.argv[1:]
    bind = args[args.index('--bind') + 1] if '--bind' in args else '127.0.0.1'
    porta = next((int(a) for a in args if a.isdigit()), 8000)
    ThreadingHTTPServer((bind, porta), partial(Handler, directory=os.getcwd())).serve_forever()
