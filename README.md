# Análise de Repetições em Planilhas Excel

Este projeto é uma ferramenta de análise rápida para identificar e alertar sobre identificadores que se repetem excessivamente em uma planilha Excel. Ele é ideal para auditar arquivos de dados e garantir que não haja entradas duplicadas ou anomalias que possam afetar a análise ou o processamento.

## Funcionalidades

  * **Leitura de Planilhas**: Lê dados diretamente de um arquivo Excel (`.xlsx` ou `.xls`) e de uma aba (`sheet`) específica.
  * **Extração de Identificadores**: Extrai o primeiro identificador de uma coluna que contém dados separados por `|` (pipe).
  * **Contagem de Repetições**: Conta a frequência de cada identificador.
  * **Detecção de Anomalias**: Identifica e lista os identificadores que ultrapassam um limite de 12 repetições.
  * **Exibição de Resultados**: Imprime um relatório claro no console, mostrando quais identificadores estão acima do limite e sua contagem exata.

-----

## Tecnologias Utilizadas

  * **Python**: A base de todo o projeto.
  * **Pandas**: A biblioteca essencial para manipulação e análise de dados em Python.
  * **openpyxl**: Necessária para que o Pandas possa ler arquivos `.xlsx`.

-----

## Como Usar

### Pré-requisitos

Certifique-se de que o **Python** e as bibliotecas **Pandas** e **openpyxl** estão instaladas. Se não estiverem, você pode instalá-las com o seguinte comando:

```sh
pip install pandas openpyxl
```

### Configuração

1.  **Ajuste o código**: Edite a função `identificar_repeticoes` no script.
2.  **Caminho do arquivo e nome da aba**: Substitua `r"xpto"` pelo caminho do seu arquivo Excel e `"new sheet"` pelo nome da aba que você quer analisar.

<!-- end list -->

```python
identificar_repeticoes(r"caminho/para/seu/arquivo.xlsx", "Nome da Sua Aba")
```

### Execução

Basta rodar o script diretamente no terminal:

```sh
python nome_do_seu_script.py
```

O script fará a análise e exibirá os resultados diretamente no seu console.

-----

## ✍️ Licença

Este projeto está sob a licença **MIT**. Sinta-se à vontade para usar, modificar e distribuir o código como quiser.
