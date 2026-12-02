# Modulo de Memoria: paginacao com substituicao LRU local

from collections import OrderedDict

TOTAL_FRAMES = 20
FRAMES_TEMPO_REAL = 8


class GerenciadorMemoria:
    def __init__(self):
        # frames 0-7 so de tempo real, 8-19 so de usuario
        self.livres_tempo_real = list(range(FRAMES_TEMPO_REAL))
        self.livres_usuario = list(range(FRAMES_TEMPO_REAL, TOTAL_FRAMES))
        self.paginas_por_processo = {}  # pid -> {pagina: frame}, da menos pra mais recente

    def frames_livres_da_regiao(self, processo):
        return self.livres_tempo_real if processo.eh_tempo_real() else self.livres_usuario

    def cabe_na_regiao(self, processo):
        limite = FRAMES_TEMPO_REAL if processo.eh_tempo_real() else TOTAL_FRAMES - FRAMES_TEMPO_REAL
        return processo.tamanho_working_set <= limite

    def alocar(self, processo):
        livres = self.frames_livres_da_regiao(processo)
        if len(livres) < processo.tamanho_working_set:
            return False
        processo.frames = [livres.pop(0) for _ in range(processo.tamanho_working_set)]
        self.paginas_por_processo[processo.pid] = OrderedDict()
        if processo.referencias:
            self.carregar_pagina(processo, processo.referencias[0])  # pre-carga, nao conta falta
        return True

    def acessar_pagina(self, processo, pagina):
        paginas = self.paginas_por_processo[processo.pid]
        if pagina in paginas:
            paginas.move_to_end(pagina)  # vira a mais recente
            return
        processo.faltas_pagina += 1
        self.carregar_pagina(processo, pagina)

    def carregar_pagina(self, processo, pagina):
        paginas = self.paginas_por_processo[processo.pid]
        if not processo.frames:
            return
        if len(paginas) < len(processo.frames):
            frame = processo.frames[len(paginas)]
        else:
            _, frame = paginas.popitem(last=False)  # LRU: sai a usada ha mais tempo
        paginas[pagina] = frame

    def liberar(self, processo):
        livres = self.frames_livres_da_regiao(processo)
        livres.extend(processo.frames)
        livres.sort()
        processo.frames = []
        self.paginas_por_processo.pop(processo.pid, None)
