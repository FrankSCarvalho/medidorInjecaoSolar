# Medidor de Injeção Solar

Aplicativo em Python com Tkinter para controlar a energia injetada na rede elétrica pelas placas solares e o consumo da casa, calculando a diferença para estimar quanto será pago na conta de luz.

## Como funciona

Você registra a data, o consumo e a injeção. O programa calcula o resultado (injeção menos consumo) e guarda a leitura. As leituras salvas aparecem numa tabela na tela principal.

- Resultado positivo: você injetou mais do que consumiu.
- Resultado negativo: você consumiu mais do que injetou.

## Tecnologias

- Python
- Tkinter (interface gráfica)
- TinyDB (banco de dados em arquivo JSON, `db.json`)

## Arquivos

- `appui.py` — a janela do programa: campos de Data, Consumo e Injeção, botões e tabela de leituras.
- `banco.py` — funções para inserir e listar as leituras no banco.

## Como rodar

```bash
pip install tinydb
python appui.py
```

## Estado do projeto

O que já funciona:

- [x] Janela principal com campos e tabela
- [x] Salvar leitura com cálculo do resultado
- [x] Listar as leituras salvas ao abrir o programa

O que falta:

- [ ] Botão Atualizar
- [ ] Botão Excluir
- [ ] Botão Limpar
- [ ] Atualizar a tabela logo depois de salvar, sem precisar reabrir o programa
