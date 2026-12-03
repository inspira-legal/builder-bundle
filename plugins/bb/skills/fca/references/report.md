# The FCA report

This is the format of `.bb/<slug>/fca.md`. Keep the sections in this order, the tables with
these columns, and each cause in this block. The template below is the report bb writes.

```
# FCA: <assunto>
<data> · <autor> · status: rascunho | validado | em acompanhamento | encerrado

**Em 3 linhas.** Fato (com número). Causa raiz principal. Ação principal + quando checamos.

## 1. Fato
Métrica: <definição> · fonte <query/relatório> · versão <catálogo, data da extração>

| O quê | Quanto | Quando | Onde | Como | Fonte |
|---|---|---|---|---|---|
<uma linha por leitura do número, se houver mais de uma (ex.: com e sem semanas excluídas)>

<Ruído ou desvio? e ressalva de materialidade, se couber>

## 2. Causas
<Ishikawa ou estratificação, só se foi usado e mudou a conclusão>

### C1: <causa raiz em uma frase> · confirmada|hipótese
1. Por que <fato>? <resposta>
2. Por que <resposta 1>? <resposta>
…
- Evidência: <dado/fonte>
- Teste de eliminação: <sem C1, o fato ocorreria? por quê>

### C2: …
<Priorização das causas, se houver mais de uma>

## 3. Plano de ação
| # | Causa | Tipo | O quê | Quem | Quando | Onde | Como | Quanto |
|---|---|---|---|---|---|---|---|---|

## 4. Resultado
- Métrica: <indicador> · base <x> → alvo <y>
- Checagem: <data>, por <quem>
- Eficácia: <critério de resolvido / de reabrir>

## Premissas e lacunas
<o que é hipótese, que dado faltou, o que precisa de confirmação>
```

The "why" of 5W2H is the **Causa** column, so the plan has no separate column for it.

## Several Fatos in one case

One case with several Fatos (one client with five problems) is one report: a block per Fato
(FCA 1, FCA 2), causes numbered inside each block (C1.1, C1.2), and one consolidated plan at
the end that lists each action once. A later deviation on the same subject is another block
in the same file.

## The reader

Write for whoever acts on it. Leadership reads the three lines and the plan. The person who
executes reads the chains of porquês. When the report goes to a wider audience, the three
lines carry the story on their own.
