# Despachante: processo principal do pseudo-SO
# Uso: python3 dispatcher.py processes.txt files.txt string.txt

import sys

from entrada import ler_processos, ler_referencias, ler_sistema_arquivos
from filas import GerenciadorFilas
from memoria import GerenciadorMemoria
from recursos import GerenciadorRecursos
from arquivos import SistemaArquivos

QUANTUM = 1  # ms


class Despachante:
    def __init__(self, processos):
        self.processos = processos
        self.processos_a_chegar = sorted(processos, key=lambda p: (p.tempo_inicio, p.pid))
        self.filas = GerenciadorFilas()
        self.memoria = GerenciadorMemoria()
        self.recursos = GerenciadorRecursos()
        self.relogio = 0
        self.ultimo_executado = None

    def executar(self):
        while self.processos_a_chegar or not self.filas.vazias():
            self.receber_chegadas()
            self.filas.admitir_processos(self.reservar_memoria_e_recursos)
            processo = self.filas.proximo_processo()
            if processo is None:
                self.avancar_relogio()  # CPU ociosa
                continue
            self.despachar(processo)

    def receber_chegadas(self):
        while self.processos_a_chegar and self.processos_a_chegar[0].tempo_inicio <= self.relogio:
            processo = self.processos_a_chegar.pop(0)
            if not self.memoria.cabe_na_regiao(processo):
                print(f"dispatcher => P{processo.pid} rejeitado (working set maior que a memoria)\n")
            elif not self.filas.adicionar_global(processo):
                print(f"dispatcher => P{processo.pid} rejeitado (filas cheias)\n")

    def reservar_memoria_e_recursos(self, processo):
        if not self.memoria.alocar(processo):
            return False
        if not self.recursos.alocar(processo):
            self.memoria.liberar(processo)  # sem recurso nao segura memoria a toa
            return False
        return True

    def despachar(self, processo):
        if self.ultimo_executado not in (None, processo):
            print()  # troca de contexto
        if not processo.ja_iniciou:
            self.mostrar_info(processo)
        if processo is not self.ultimo_executado:
            print(f"process {processo.pid} =>")
        if not processo.ja_iniciou:
            print(f"P{processo.pid} STARTED")
            processo.ja_iniciou = True
        self.ultimo_executado = processo

        # tempo real roda ate o fim (sem preempcao), usuario roda 1 quantum
        fatia = processo.tempo_restante() if processo.eh_tempo_real() else min(QUANTUM, processo.tempo_restante())
        for _ in range(fatia):
            self.executar_instrucao(processo)

        if processo.terminou():
            self.finalizar(processo)
        else:
            self.filas.inserir_pronto(processo)  # preemptado, volta pro fim da fila

    def executar_instrucao(self, processo):
        processo.executar_instrucao()
        for pagina in processo.referencias_da_instrucao(processo.instrucoes_executadas):
            self.memoria.acessar_pagina(processo, pagina)
        self.avancar_relogio()

    def avancar_relogio(self):
        self.relogio += 1
        self.filas.aplicar_aging()
        self.receber_chegadas()

    def finalizar(self, processo):
        print(f"P{processo.pid} return SIGINT\n")
        self.memoria.liberar(processo)
        self.recursos.liberar(processo)
        self.ultimo_executado = None

    def mostrar_info(self, processo):
        print("dispatcher =>")
        print(f"    PID: {processo.pid}")
        print(f"    frames: {processo.tamanho_working_set}")
        print(f"    priority: {processo.prioridade}")
        print(f"    time: {processo.tempo_cpu}")
        print(f"    printers: {processo.impressora}")
        print(f"    scanners: {processo.scanner}")
        print(f"    modems: {processo.modem}")
        print(f"    drives: {processo.disco_sata}\n")

    def mostrar_faltas_pagina(self):
        print("Número de Faltas de Páginas por processo:")
        for processo in self.processos:
            print(f"P{processo.pid} = {processo.faltas_pagina} faltas de páginas")


def main():
    sys.stdout.reconfigure(encoding="utf-8", newline="\n")
    if len(sys.argv) != 4:
        print("Uso: python3 dispatcher.py processes.txt files.txt string.txt")
        sys.exit(1)

    caminho_processos, caminho_arquivos, caminho_referencias = sys.argv[1:]
    try:
        processos = ler_processos(caminho_processos, ler_referencias(caminho_referencias))
        total_blocos, segmentos, operacoes = ler_sistema_arquivos(caminho_arquivos)
    except (OSError, ValueError, IndexError) as erro:
        print(f"Erro ao ler os arquivos de entrada: {erro}")
        sys.exit(1)

    despachante = Despachante(processos)
    despachante.executar()

    # depois que todo mundo rodou o despachante mostra o sistema de arquivos
    sistema_arquivos = SistemaArquivos(total_blocos, segmentos)
    print("\nSistema de arquivos =>")
    sistema_arquivos.executar_operacoes(operacoes, processos)
    sistema_arquivos.mostrar_mapa()
    print()
    despachante.mostrar_faltas_pagina()


if __name__ == "__main__":
    main()
