# Modulo de Arquivos: alocacao contigua com first-fit

BLOCO_LIVRE = 0
OPERACAO_CRIAR = 0
OPERACAO_DELETAR = 1


class SistemaArquivos:
    def __init__(self, total_blocos, segmentos):
        self.disco = [BLOCO_LIVRE] * total_blocos
        self.donos = {}  # nome do arquivo -> pid de quem criou (os que ja vem no disco nao tem dono)
        for nome, primeiro_bloco, tamanho in segmentos:
            self.gravar(nome, primeiro_bloco, tamanho)
            self.donos[nome] = None

    def gravar(self, nome, primeiro_bloco, tamanho):
        for bloco in range(primeiro_bloco, min(primeiro_bloco + tamanho, len(self.disco))):
            self.disco[bloco] = nome

    def first_fit(self, tamanho):
        # sempre procura a partir do bloco 0 o primeiro trecho livre que cabe o arquivo
        livres_seguidos = 0
        for bloco, conteudo in enumerate(self.disco):
            livres_seguidos = livres_seguidos + 1 if conteudo == BLOCO_LIVRE else 0
            if livres_seguidos == tamanho:
                return bloco - tamanho + 1
        return None

    def executar_operacoes(self, operacoes, processos):
        for numero, (pid, codigo, nome, blocos) in enumerate(operacoes, start=1):
            sucesso, mensagem = self.executar(pid, codigo, nome, blocos, processos)
            print(f"Operação {numero} => {'Sucesso' if sucesso else 'Falha'}")
            print(mensagem + "\n")

    def executar(self, pid, codigo, nome, blocos, processos):
        if not 0 <= pid < len(processos):
            return False, f"O processo {pid} não existe."
        if codigo == OPERACAO_CRIAR:
            return self.criar(pid, nome, blocos)
        if codigo == OPERACAO_DELETAR:
            return self.deletar(processos[pid], nome)
        return False, f"Operação {codigo} desconhecida."

    def criar(self, pid, nome, tamanho):
        if nome in self.donos:
            return False, f"O processo {pid} não pode criar o arquivo {nome} (já existe)."
        primeiro_bloco = self.first_fit(tamanho) if tamanho else None
        if primeiro_bloco is None:
            return False, f"O processo {pid} não pode criar o arquivo {nome} (falta de espaço)."
        self.gravar(nome, primeiro_bloco, tamanho)
        self.donos[nome] = pid
        blocos = range(primeiro_bloco, primeiro_bloco + tamanho)
        return True, f"O processo {pid} criou o arquivo {nome} ({descrever_blocos(blocos)})."

    def deletar(self, processo, nome):
        if nome not in self.donos:
            return False, f"O processo {processo.pid} não pode deletar o arquivo {nome} porque ele não existe."
        # tempo real apaga qualquer um, usuario so apaga o que ele mesmo criou
        if not processo.eh_tempo_real() and self.donos[nome] != processo.pid:
            return False, f"O processo {processo.pid} não pode deletar o arquivo {nome} (sem permissão)."
        self.disco = [BLOCO_LIVRE if conteudo == nome else conteudo for conteudo in self.disco]
        del self.donos[nome]
        return True, f"O processo {processo.pid} deletou o arquivo {nome}."

    def mostrar_mapa(self):
        print("Mapa de ocupação do disco:")
        print(" ".join(str(conteudo) for conteudo in self.disco))


def descrever_blocos(blocos):
    numeros = [str(bloco) for bloco in blocos]
    if len(numeros) == 1:
        return f"bloco {numeros[0]}"
    return "blocos " + ", ".join(numeros[:-1]) + " e " + numeros[-1]
