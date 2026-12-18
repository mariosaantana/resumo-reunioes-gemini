# Onde achar cada ID do config

O jeito mais rápido é pedir ao próprio Claude, já com os conectores ligados. Abaixo, o que pedir para cada campo.

## Gmail — `LABEL_PROCESSADO_ID`

1. No Gmail, crie o label com o nome que você colocou em `LABEL_PROCESSADO_NOME` (padrão: `IA/Processado`).
2. No Claude, com o conector do Gmail ligado, peça:
   > Liste meus labels do Gmail com nome e ID.
3. Copie o ID do label criado (algo como `Label_7`).

O ID é usado porque o filtro `-label:` da busca do Gmail nem sempre é confiável; a automação confere o `labelIds` de cada thread.

## ClickUp — `CLICKUP_SPACE_CLIENTES_ID` e `CLICKUP_PASTA_CLIENTES_ID`

A automação espera esta estrutura no ClickUp:

```
Space (ex: Operação)
└── Pasta de clientes (ex: Clientes)
    ├── Lista "Cliente A"
    ├── Lista "Cliente B"
    └── ...
Lista geral (ex: "geral") — recebe as tarefas das reuniões de time
```

No Claude, com o conector do ClickUp ligado, peça:
> Mostre a hierarquia do meu workspace do ClickUp com os IDs dos spaces e das pastas.

Ou pela URL: abrindo a pasta no navegador, o ID aparece na URL (`.../f/<ID_DA_PASTA>/...`); o do space aparece ao abrir o space (`.../s/<ID_DO_SPACE>/...`).

`CLICKUP_LISTA_GERAL_NOME` é só o nome da lista — a automação procura o ID sozinha.

## Membros do time

Não precisa configurar. A automação compara o nome do responsável em "Próximas etapas" do Gemini com os membros do seu workspace do ClickUp. Quem não for encontrado vira tarefa de `RESPONSAVEL_PADRAO_EMAIL`.
