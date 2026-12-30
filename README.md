# LabOS · Laboratório de interfaces

Abra janelas, organize notas e explore um sistema de arquivos virtual.

[Abrir demonstração](https://trenkiz17.github.io/portifolio/apps/LabOS/) · [Baixar ZIP](https://github.com/trenkiz17/LabOS/archive/refs/heads/main.zip) · [Portfólio](https://trenkiz17.github.io/portifolio/)

![Tela inicial de LabOS](painel.webp)

## Teste rápido

Extraia o ZIP e abra `index.html` no navegador. Salve uma nota, minimize o editor e abra Arquivos. Reabra a nota e exporte uma cópia em TXT.

Use o lançador para abrir Notas, Arquivos, Cálculo e Tarefas. A barra inferior restaura janelas minimizadas. A calculadora executa operações em sequência. Notas e tarefas são salvas em localStorage. O desktop é simulado e não acessa arquivos do sistema operacional.


## Estrutura

- `app.js` contém as regras da aplicação e eventos da interface.
- `ui.js` e `ui.css` oferecem funções visuais, formatação e tema.
- `index.html` reúne os controles da tela. Use **Imprimir / PDF** para abrir o diálogo de impressão.

A demonstração é individual e usa dados fictícios. Utilize exemplos sem dados pessoais. O armazenamento do navegador, quando usado, depende da origem e das configurações locais. Limpar os dados do site apaga esses registros.

Projeto educacional de [Leonardo Barbosa Silva](https://github.com/trenkiz17).

## Teste de interface

Com Python 3.11 ou superior e um ambiente virtual, execute na raiz do projeto. O teste usa uma sessão descartável do Chromium.

```sh
python -m pip install playwright
python -m playwright install chromium
python test_ui.py
```
