"""
Módulo de Log — registra eventos de execução do sistema.
"""

import os
from datetime import datetime


class Logger:
    def __init__(self, caminho="logs/sistema.log"):
        self.caminho = caminho
        try:
            os.makedirs(os.path.dirname(caminho), exist_ok=True)
        except Exception:
            pass

    def _escrever(self, nivel, mensagem):
        agora = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        linha = f"[{agora}] [{nivel}] {mensagem}\n"
        try:
            with open(self.caminho, "a", encoding="utf-8") as f:
                f.write(linha)
        except Exception:
            pass  # Log não deve quebrar o sistema

    def info(self, msg):
        self._escrever("INFO", msg)

    def aviso(self, msg):
        self._escrever("AVISO", msg)

    def erro(self, msg):
        self._escrever("ERRO", msg)
