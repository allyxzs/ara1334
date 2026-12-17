<p align="center"><img src="assets/demo.gif" alt="Demo do ARA 1334" width="720"></p>

<p align="center"><img src="assets/logo.svg" alt="Logo do ARA 1334" width="120"></p>

# ARA 1334 — Ateliê de Literatura

**Uma mesa de escrita salmão que transforma uma inspiração literária em plano de projeto — só na sua máquina.**

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![CI](https://github.com/allyxzs/ara1334/actions/workflows/ci.yml/badge.svg)

## O que faz

O ARA 1334 cria projetos inspirados em literatura. Informe uma inspiração (obra, autor e/ou tema), uma forma (conto, romance curto, peça, ensaio ou coletânea), um tom, restrições e um número de dias, e ele dispõe de forma determinística:

- 5 ideias de título construídas a partir do seu tema
- Uma estrutura (capítulos/cenas/seções/peças) com a função narrativa de cada unidade e sua meta de palavras — as metas somam exatamente o total da forma
- Um prompt de escrita para cada dia, em fases explorar → rascunhar → aprofundar → revisar → polir, com datas, metas de palavras e minutos de sessão
- Uma checklist de revisão, incluindo transformar (não copiar) a inspiração

A página web é uma mesa de escrita salmão escura: folhas pautadas sobrepostas mostram o título de trabalho, a estrutura e o prompt de hoje, e o formulário regenera o plano inteiro na tela. Interface completa em inglês (padrão), português e espanhol, com seletor visível e preferência salva.

## Interface

![ARA 1334](assets/print.png)

## Gráfico gerado pelo próprio código

Metas diárias de palavras (barras) e progresso acumulado (linha) do projeto demo:

![gráfico](assets/grafico.svg)

## Como rodar

Sem dependências externas — só a biblioteca padrão do Python 3.

```bash
./bin/ara1334 demo                          # demo offline determinística (data fixa 2026-12-17)
./bin/ara1334 demo --lang pt                # também: --lang es
./bin/ara1334 create exemplo/projeto.json   # plano a partir do seu JSON
./bin/ara1334 grafico assets/grafico.svg
./bin/ara1334 serve                         # http://127.0.0.1:13340
make check
```

Entrada de exemplo (`exemplo/projeto.json`):

```json
{"inspiration": {"work": "Dom Casmurro", "author": "Machado de Assis",
                 "theme": "jealousy and unreliable memory in a coastal town"},
 "form": "novella", "tone": "melancholic",
 "constraints": ["first-person narrator", "letters as documents"],
 "days": 14, "session_minutes": 45, "start_date": "2026-12-17"}
```

Formas: `short_story` conto (6.000 palavras), `novella` romance curto (30.000), `play` peça (12.000), `essay` ensaio (5.000), `collection` coletânea (18.000). Tons: `lyrical`, `ironic`, `dark`, `hopeful`, `playful`, `melancholic`. Dias: 1–90. Entrada inválida falha com erro claro nomeando o campo e os valores aceitos.

## Saída da demo (real)

```text
ARA 1334 — Literature Atelier (demo, 2026-12-17)
Inspired by: Dom Casmurro · Machado de Assis · novella · melancholic · 14 days (2026-12-17 → 2026-12-30) · 30000 words · ~2143 words/day
Constraints: first-person narrator; letters as documents; no chapter over 4,500 words

Title ideas:
  · The Last Jealousy and unreliable memory of the Season
  · The Jealousy and unreliable memory Papers
  · What the jealousy and unreliable memory Kept
  · An Inventory of jealousy and unreliable memory
  · Notes on jealousy and unreliable memory

Structure:
  1. Chapter 1 — Opening hook — 3177 words
     Opening hook — a concrete image that poses the central question
  2. Chapter 2 — Inciting incident — 3529 words
     Inciting incident — the event that breaks the ordinary world
  3. Chapter 3 — Escalation — 3882 words
     Escalation — each choice raises the cost of the theme
  4. Chapter 4 — Midpoint turn — 4235 words
     Midpoint turn — new information reverses what seemed true
  5. Chapter 5 — Complication — 4059 words
     Complication — the constraint bites and options narrow
  6. Chapter 6 — Crisis — 4412 words
     Crisis — the hardest choice, with no clean way out
  … (daily prompts for 14 days + revision checklist)
```

## API (só local, 127.0.0.1:13340)

| Rota | Descrição |
|---|---|
| `GET /api/health` | `{"ok": true, "agente": "ara1334", "porta": 13340}` |
| `GET /api/demo` | Plano demo em JSON (aceita `?lang=pt` / `?lang=es`) |
| `POST /api/create` | JSON do projeto (mesmo formato do exemplo, mais `"lang"` opcional) → plano completo; `400` com `error` claro em entrada inválida |

## Testes

```bash
make test    # unittest: núcleo, todas as formas, validação, servidor, página trilíngue + READMEs
make check   # testes + diff do gráfico (byte a byte) + demo + create no exemplo
```

## Privacidade

Local e privado por desenho: o servidor escuta só em `127.0.0.1:13340`, sem requisições externas, sem CDN, sem telemetria e sem dependências. Seus temas, restrições e planos nunca saem da sua máquina.

## Limites honestos

O plano é gerado por regras locais a partir das suas entradas. Ele **não** escreve a obra, não lê o livro inspirador por você nem substitui leitura e edição humanas — os prompts são andaime, e a escrita (e o juízo) são seus. Ao se inspirar em literatura existente, transforme em vez de copiar e respeite direitos autorais: citações mínimas e atribuídas, e confira a situação de direitos de obras recentes antes de publicar qualquer derivado.

## Licença

MIT — Copyright (c) 2026 allyxzs. Veja [LICENSE](LICENSE).
