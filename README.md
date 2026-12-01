# Pseudo-SO — Introdução a Sistemas Operacionais (UnB)

Simulador de um SO multiprogramado com gerenciador de processos, memória, E/S e arquivos.

## Requisitos
- Python 3.7 ou superior, só a biblioteca padrão (nenhuma dependência externa)
- Testado em ambiente UNIX/Linux

## Como executar
```
python3 dispatcher.py exemplos/processes.txt exemplos/files.txt exemplos/string.txt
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

## Integrantes
- [NOME 1]
- [NOME 2]
