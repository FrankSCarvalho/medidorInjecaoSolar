# Medidor de Injeção Solar

Aplicativo em Python com Tkinter para controlar a energia injetada na rede elétrica pelas placas solares e o consumo da casa, calculando a diferença para estimar quanto será pago na conta de luz.

## Como funciona

Você registra a data, o consumo e a injeção. O programa calcula o resultado (injeção menos consumo) e guarda a leitura. As leituras salvas aparecem numa tabela na tela principal.

- Resultado positivo: você injetou mais do que consumiu.
- Resultado negativo: você consumiu mais do que injetou.

## Tecnologias

- Python
- Tkinter (interface gráfica)
- SQLite (banco de dados em arquivo, `medicoes.db`), usando o módulo `sqlite3` que já vem com o Python

## Arquivos

- `appui.py` — a janela do programa: campos de Data, Consumo e Injeção, botões e tabela de leituras.
- `banco.py` — conexão com o SQLite e funções para inserir e listar as leituras.

## Como rodar

Não precisa instalar nenhuma biblioteca: o projeto usa só o que já vem com o Python.

```bash
python -m venv .venv
.venv\Scripts\activate
python appui.py
```

## Estado do projeto

O que já funciona:

- [x] Janela principal com campos e tabela
- [x] Salvar leitura com cálculo do resultado
- [x] Listar as leituras salvas ao abrir o programa
- [x] Botão Limpar
- [x] Banco de dados SQLite, com tabela criada automaticamente

O que falta, acompanhado nas issues do repositório:

- [ ] Selecionar, atualizar e excluir um registro da tabela
- [ ] Atualizar a tabela logo depois de salvar
- [ ] Validar os campos do formulário e tratar erros
- [ ] Resumo de consumo e injeção e cálculo da conta de energia
- [ ] Testes das operações do banco
