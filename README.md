# Resumo de reuniões do Gemini → Gmail + ClickUp

Automação para o **Claude** (tarefa agendada) que faz o pós-reunião sozinha:

1. Lê os e-mails de **Anotações do Gemini** (Google Meet) que chegam no seu Gmail.
2. Abre a ata no Google Docs (resumo + próximas etapas + transcrição).
3. Classifica a reunião: **cliente**, **time** ou **interna** — e pula as **1:1**.
4. Cria um **rascunho de e-mail** com o resumo (você revisa e envia).
5. Em reuniões de cliente e de time, cria **tarefas no ClickUp** com responsável e prazo, consolidando vários itens da mesma pessoa numa tarefa com checklist.
6. Marca o e-mail com um label para nunca processar de novo.
7. Toda sexta, apaga rascunhos de resumo antigos.

Não tem servidor nem código rodando: é um prompt que o Claude executa nos horários que você escolher, usando **as suas** conexões.

---

## Pré-requisitos

- Plano do Claude com **tarefas agendadas**.
- Conectores ligados no Claude, cada um na **sua** conta:
  - **Gmail**
  - **Google Drive**
  - **ClickUp**
- **Anotações do Gemini** ativadas no Google Meet (é o que envia o e-mail de `gemini-notes@google.com` com o link da ata).
- ClickUp organizado com **uma lista por cliente dentro de uma pasta**, mais uma lista geral para as reuniões de time (detalhes em [`docs/encontrar-ids.md`](docs/encontrar-ids.md)).

> A automação espera o Gemini em **português** (assunto `Anotações: "..." em DD de mês de AAAA`, seção "Próximas etapas"). Em outro idioma, ajuste esses textos em `prompt/resumo-reunioes.md`.

---

## Como configurar

### 1. Preencha seus dados

```bash
cp config.example.env config.env
# edite config.env com seus dados
```

Onde achar cada ID: [`docs/encontrar-ids.md`](docs/encontrar-ids.md).

### 2. Gere o prompt

```bash
python scripts/montar_prompt.py
```

Isso cria `prompt.final.md` com seus dados no lugar dos `{{CAMPOS}}`. O script avisa se faltar algum campo ou se algum ainda estiver com valor de exemplo. Não precisa instalar nada além do Python 3.

> Sem Python? Abra `prompt/resumo-reunioes.md`, troque cada `{{CAMPO}}` pelo valor correspondente à mão e use o resultado.

### 3. Crie a tarefa agendada no Claude

Numa conversa no Claude com Gmail, Google Drive e ClickUp ligados, peça:

> Crie uma tarefa agendada chamada "Resumo de reuniões Gemini", que roda todos os dias às 9h, 12h, 15h e 18h (horário de Brasília), com os conectores Gmail, Google Drive e ClickUp, usando exatamente este prompt: *(cole o conteúdo de `prompt.final.md`)*

Se mudar os horários, mantenha `HORA_PRIMEIRA_RODADA` e `HORA_ULTIMA_RODADA` do config iguais à primeira e à última rodada.

### 4. Teste

Faça (ou espere) uma reunião com o Gemini ligado e rode a tarefa manualmente uma vez. Confira:
- o rascunho `[Resumo IA] ...` no Gmail;
- as tarefas na lista do cliente no ClickUp;
- o label aplicado no e-mail do Gemini.

---

## Regras de funcionamento

| Situação | O que acontece |
|---|---|
| Reunião com só 2 convidados (1:1) | Só aplica o label. Sem resumo, sem tarefa. |
| Título contém `PALAVRA_CHAVE_TIME` (ex: "Squad") | Resumo + tarefas na lista geral. |
| Título/participante bate com uma lista de cliente | Resumo + tarefas na lista do cliente. |
| Qualquer outra | Reunião interna: só resumo. |
| Responsável é do cliente | Fica só no resumo, não vira tarefa. |
| Responsável não identificado | Tarefa vai para `RESPONSAVEL_PADRAO_EMAIL`. |
| Rodadas antes da última do dia | Tarefa vence hoje. |
| Última rodada do dia | Tarefa vence no próximo dia útil. |
| Primeira rodada do dia | Varre o dia anterior inteiro (rede de segurança). |
| Última rodada de sexta | Apaga rascunhos de resumo mais velhos que `DIAS_RETENCAO_RASCUNHOS`. |

O e-mail **nunca é enviado** sozinho — sempre fica como rascunho para você revisar.

---

## Estrutura

```
prompt/resumo-reunioes.md   modelo do prompt com {{CAMPOS}}
config.example.env          exemplo de configuração
scripts/montar_prompt.py    monta o prompt final a partir do config.env
docs/encontrar-ids.md       onde achar label do Gmail e IDs do ClickUp
```

`config.env` e `prompt.final.md` ficam fora do Git para seus dados não irem para o repositório.
