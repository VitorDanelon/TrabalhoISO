# Modulo de Processos: guarda as informacoes de cada processo (tipo um PCB)

PRIORIDADE_TEMPO_REAL = 0
MAIOR_PRIORIDADE_USUARIO = 1
MENOR_PRIORIDADE_USUARIO = 3


class Processo:
    def __init__(self, pid, tempo_inicio, prioridade, tempo_cpu, tamanho_working_set,
                 impressora, scanner, modem, disco_sata, referencias):
        self.pid = pid
        self.tempo_inicio = tempo_inicio
        self.prioridade = prioridade
        self.tempo_cpu = tempo_cpu
        self.tamanho_working_set = tamanho_working_set
        self.impressora = impressora
        self.scanner = scanner
        self.modem = modem
        self.disco_sata = disco_sata
        self.referencias = referencias

        self.instrucoes_executadas = 0
        self.tempo_espera = 0
        self.ja_iniciou = False
        self.faltas_pagina = 0
        self.frames = []
        self.recursos_alocados = []

    def eh_tempo_real(self):
        return self.prioridade == PRIORIDADE_TEMPO_REAL

    def terminou(self):
        return self.instrucoes_executadas >= self.tempo_cpu

    def tempo_restante(self):
        return self.tempo_cpu - self.instrucoes_executadas

    def executar_instrucao(self):
        self.instrucoes_executadas += 1
        print(f"P{self.pid} instruction {self.instrucoes_executadas}")

    def referencias_da_instrucao(self, numero_instrucao):
        # divide a string de referencia igualmente entre as instrucoes do processo
        total = len(self.referencias)
        inicio = (numero_instrucao - 1) * total // self.tempo_cpu
        fim = numero_instrucao * total // self.tempo_cpu
        return self.referencias[inicio:fim]
