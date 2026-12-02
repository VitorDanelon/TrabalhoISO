# Pseudo-SO — Introdução a Sistemas Operacionais (UnB)

Grupo 3 — Vitor Caldas Danelon Lopes

Simulador de um SO multiprogramado com gerenciador de processos, memória, E/S e arquivos.

## Requisitos
- Python 3.7 ou superior, só a biblioteca padrão (nenhuma dependência externa)
- Compatível com UNIX/Linux (também roda no Windows)

## Como executar
```
python3 dispatcher.py <processes.txt> <files.txt> <string.txt>
```
Exemplo com o caso do enunciado:
```
python3 dispatcher.py testes/teste1_exemplo_pdf/processes.txt testes/teste1_exemplo_pdf/files.txt testes/teste1_exemplo_pdf/string.txt
```

## Estrutura
| Arquivo | Módulo |
|---|---|
| `dispatcher.py` | Despachante (programa principal) |
| `processo.py` | Processos |
| `filas.py` | Filas |
| `memoria.py` | Memória |
| `recursos.py` | Recursos de E/S |
| `arquivos.py` | Sistema de arquivos |
| `entrada.py` | Leitura dos arquivos de entrada |

## Testes
Cada pasta em `testes/` tem os 3 arquivos de entrada e a `saida_esperada.txt`.

| Pasta | O que testa |
|---|---|
| `teste1_exemplo_pdf` | Exemplo do enunciado (P0 = 7 e P1 = 15 faltas) |
| `teste2_aging` | Preempção, quantum de 1 ms, tempo real interrompendo usuário e aging |
| `teste3_disputa` | Disputa de scanner e de memória, rejeição de processo e permissões de arquivo |
| `teste4_entrada_irregular` | Espaços, linhas em branco, quebra de linha do Windows, prioridade fora da faixa, tempo 0 |
| `teste5_carga` | 60 processos sorteados e 25 operações de arquivo |
