# Modulo de Recursos de E/S: um semaforo por tipo de dispositivo

from threading import Semaphore

QUANTIDADE_POR_RECURSO = {"impressora": 2, "scanner": 1, "modem": 1, "sata": 2}


class GerenciadorRecursos:
    def __init__(self):
        self.semaforos = {nome: Semaphore(quantidade) for nome, quantidade in QUANTIDADE_POR_RECURSO.items()}

    def recursos_pedidos(self, processo):
        pedidos = {"impressora": processo.impressora, "scanner": processo.scanner,
                   "modem": processo.modem, "sata": processo.disco_sata}
        return [nome for nome, valor in pedidos.items() if valor > 0]

    def alocar(self, processo):
        if processo.eh_tempo_real():
            return True  # tempo real nao usa E/S
        for nome in self.recursos_pedidos(processo):
            if not self.semaforos[nome].acquire(blocking=False):
                self.liberar(processo)  # tudo-ou-nada: devolve o que ja tinha pego
                return False
            processo.recursos_alocados.append(nome)
        return True

    def liberar(self, processo):
        for nome in processo.recursos_alocados:
            self.semaforos[nome].release()
        processo.recursos_alocados = []
