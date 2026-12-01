# Modulo de Filas: fila global + fila de tempo real + 3 filas de usuario

from collections import deque

from processo import MAIOR_PRIORIDADE_USUARIO, MENOR_PRIORIDADE_USUARIO

MAX_PROCESSOS = 1000
LIMITE_AGING = 10  # ms esperando ate o processo subir uma fila


class GerenciadorFilas:
    def __init__(self):
        self.fila_global = deque()
        self.fila_tempo_real = deque()
        self.filas_usuario = {
            prioridade: deque()
            for prioridade in range(MAIOR_PRIORIDADE_USUARIO, MENOR_PRIORIDADE_USUARIO + 1)
        }

    def total_processos(self):
        total_usuario = sum(len(fila) for fila in self.filas_usuario.values())
        return len(self.fila_global) + len(self.fila_tempo_real) + total_usuario

    def vazias(self):
        return self.total_processos() == 0

    def adicionar_global(self, processo):
        if self.total_processos() >= MAX_PROCESSOS:
            return False
        self.fila_global.append(processo)
        return True

    def admitir_processos(self, conseguiu_reservar):
        # so sai da fila global quem conseguiu memoria e recursos, o resto continua esperando
        ainda_esperando = deque()
        while self.fila_global:
            processo = self.fila_global.popleft()
            if conseguiu_reservar(processo):
                self.inserir_pronto(processo)
            else:
                ainda_esperando.append(processo)
        self.fila_global = ainda_esperando

    def inserir_pronto(self, processo):
        if processo.eh_tempo_real():
            self.fila_tempo_real.append(processo)
        else:
            self.filas_usuario[processo.prioridade].append(processo)

    def proximo_processo(self):
        # tempo real sempre primeiro, depois a fila de usuario de maior prioridade
        if self.fila_tempo_real:
            return self.fila_tempo_real.popleft()
        for fila in self.filas_usuario.values():
            if fila:
                processo = fila.popleft()
                processo.tempo_espera = 0
                return processo
        return None

    def aplicar_aging(self):
        # quem espera demais sobe uma fila, assim ninguem sofre starvation
        for prioridade in range(MAIOR_PRIORIDADE_USUARIO + 1, MENOR_PRIORIDADE_USUARIO + 1):
            fila = self.filas_usuario[prioridade]
            for processo in list(fila):
                processo.tempo_espera += 1
                if processo.tempo_espera >= LIMITE_AGING:
                    fila.remove(processo)
                    processo.prioridade -= 1
                    processo.tempo_espera = 0
                    self.filas_usuario[processo.prioridade].append(processo)
