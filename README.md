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

## Exemplos
| Arquivos | O que testa |
|---|---|
| `processes.txt`, `files.txt`, `string.txt` | Exemplo do PDF (P0 = 7 e P1 = 15 faltas) |
| `processes_usuarios.txt`, `string_usuarios.txt` | Preempção, quantum e aging |
| `processes_disputa.txt`, `files_disputa.txt`, `string_disputa.txt` | Disputa de recursos e memória, rejeição e permissões de arquivo |

## Integrante
- [NOME]
