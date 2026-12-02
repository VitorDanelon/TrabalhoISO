# Leitura dos tres arquivos de entrada

import re

from processo import Processo, MAIOR_PRIORIDADE_USUARIO, MENOR_PRIORIDADE_USUARIO, PRIORIDADE_TEMPO_REAL


def ler_linhas(caminho):
    with open(caminho, encoding="utf-8-sig") as arquivo:
        return [linha.strip() for linha in arquivo if linha.strip()]


def separar_campos(linha):
    # aceita virgula e/ou espaco como separador e ignora virgula sobrando no fim
    return [campo for campo in re.split(r"[,\s]+", linha) if campo]


def ler_referencias(caminho):
    return [[int(pagina) for pagina in separar_campos(linha)] for linha in ler_linhas(caminho)]


def ajustar_prioridade(prioridade):
    # usuario so pode ficar entre 1 e 3
    if prioridade == PRIORIDADE_TEMPO_REAL:
        return prioridade
    return max(MAIOR_PRIORIDADE_USUARIO, min(prioridade, MENOR_PRIORIDADE_USUARIO))


def ler_processos(caminho, referencias):
    processos = []
    for pid, linha in enumerate(ler_linhas(caminho)):
        campos = [int(campo) for campo in separar_campos(linha)]
        if len(campos) != 8:
            raise ValueError(f"a linha do processo {pid} em {caminho} deveria ter 8 campos")
        inicio, prioridade, tempo_cpu, working_set, impressora, scanner, modem, sata = campos
        referencias_do_processo = referencias[pid] if pid < len(referencias) else []
        processos.append(Processo(pid, inicio, ajustar_prioridade(prioridade), tempo_cpu, working_set,
                                  impressora, scanner, modem, sata, referencias_do_processo))
    return processos


def ler_sistema_arquivos(caminho):
    linhas = ler_linhas(caminho)
    total_blocos = int(linhas[0])
    quantidade_segmentos = int(linhas[1])

    segmentos = []
    for linha in linhas[2:2 + quantidade_segmentos]:
        nome, primeiro_bloco, tamanho = separar_campos(linha)
        segmentos.append((nome, int(primeiro_bloco), int(tamanho)))

    operacoes = []
    for linha in linhas[2 + quantidade_segmentos:]:
        campos = separar_campos(linha)
        blocos = int(campos[3]) if len(campos) > 3 else None
        operacoes.append((int(campos[0]), int(campos[1]), campos[2], blocos))

    return total_blocos, segmentos, operacoes
