# Design system interno (ferramenta escura)

Design system padrão para peça interna quando a skill não tiver outra identidade definida: documento executivo, painel, página da operação. Saiu de uma plataforma interna de agência em uso real. Tokens prontos em `../codigo/tokens-interno.css`; troque a cor `brand` pela cor de destaque da sua empresa e mantenha o resto.

## Princípios
- **Escuro primeiro.** Tudo sobre `bg-page` com cards em `surface-100`. Não existe tema claro.
- **Vermelho com propósito.** `brand` só em botão primário, aba ativa, item ativo, barra de progresso e linha "Hoje". Se tudo for vermelho, nada é urgente.
- **Status por cor e por texto.** Toda cor de status vem com rótulo ("Alta", "vence hoje").
- **Gradientes sutis, sem sombra.** Card = gradiente diagonal `surface-100` → `surface-100-tint`, borda 1px `border`. Sombra só no hover do card de agente (`shadow-glow`) e em popover.
- **Densidade de ferramenta.** Texto base 13px, controles 40px de altura, gap de 12px entre cards.

## Voz
- Português do Brasil, direto e operacional ("Nova tarefa", "Registrar andamento").
- Título de página e de modal em CAIXA ALTA (`display-xl`, `display-md`).
- Metadados separados por ponto médio: "6 abertas · 4 atrasadas · entrega 10/11".
- Datas curtas `dd/mm`; em campo `dd/mm/aaaa`.

## Cores (só escuro)
| Grupo | Token | Valor |
|---|---|---|
| Fundo | bg-page / bg-page-start / bg-page-end / bg-sidebar | #090909 / #030303 / #100505 / #080808 |
| Superfície | surface-100 / surface-100-tint / surface-200 / surface-300 | #111111 / #1c0e0f / #1b1b1b / #242424 |
| Borda | border / border-strong | #292929 / #3c3c3c |
| Texto | text-primary / text-secondary / text-tertiary | #f5f3f1 (17,9:1) / #a6a3a1 (7,9:1) / #8d8987 (5,7:1) |
| Marca | brand / brand-hover / brand-text / brand-surface | #df1018 / #e31b23 / #ff5a60 / #2b1012 |
| Marca | brand-tint / brand-border | rgba(223,16,24,.14) / rgba(255,90,96,.28) |
| Card | card-hover-end | #601318 |
| Gantt | gantt-done / gantt-pending | #92343a / #f29ea3 |
| Sucesso | success / success-check / success-tint | #34d399 / #66caa5 / rgba(52,211,153,.14) |
| Alerta | warning / warning-surface | #f5a35c / #2a1f12 |
| Perigo | danger-check | #ff6559 |
| Info | info / info-tint | #60a5fa / rgba(96,165,250,.14) |
| Outros | pending / overlay | #ffb32c / rgba(0,0,0,.6) |
| Avatar (só pessoa, nunca status) | violet / pink / cyan / purple | #a78bfa / #f472b6 / #22d3ee / #c084fc |

Regras de cor:
- Texto vermelho sobre escuro usa `brand-text` (#ff5a60), nunca `brand` (#df1018 fica abaixo de 4,5:1).
- Pill de status: texto na cor do status sobre o tint correspondente.
- KPI colorido: em andamento `info`, feito `success`, atrasado `brand-text`, bloqueado `warning`.

## Tipografia
Uma família: **Inter**. Título em 800 e caixa alta com tracking levemente negativo; resto 400 a 700.

| Token | Tamanho / linha | Peso | Uso |
|---|---|---|---|
| display-xl | 36/40, -0,5px | 800 | título da página |
| display-md | 24/30 | 800 | modal, drawer |
| kpi | 22/28 | 700 | número grande |
| heading-lg / heading | 20/26 / 18/24 | 700 | título de painel |
| title-lg / title | 17 / 14 | 600-700 | título de card e linha |
| body-lg / body / body-sm / caption | 14 / 13 / 12 / 11 | 400 | texto |
| overline | 10, caixa alta | 600-700 | rótulo ("SETORES") |

## Espaço, raio, sombra
- Grade de 4px: `space-1` a `space-8` (4 a 40px). Sidebar 240px; header 80px com borda inferior; conteúdo com margem de 40px.
- Raio: xs 4 (tag, barra) · sm 6 · md 8 (controle) · lg 10 (card) · xl 12 (painel) · 2xl 16 (modal) · full 999 (avatar, pill).
- Sombra: `shadow-glow` 0 12px 32px vermelho (hover de card de agente) · `shadow-popover` 0 16px 40px preto.

## Ícones e logo
- Ícone de setor, projeto e agente = emoji estilo Twemoji em tile de 32-44px (`radius-md`/`radius-xl`) sobre `surface-200` ou `brand-surface`. Ícone de interface = glifo monocromático `text-primary` em botão 32px.
- Logo: a marca da empresa em versão para fundo escuro (ex.: quadrado na cor `brand` com a sigla em `text-primary` + o nome ao lado), sempre sobre fundo escuro.

## Componentes
Button, Input, Tabs, Tag, Avatar, ProgressBar, StatCard, TaskCard, AgentCard, SidebarNav, GanttBar. Classes com prefixo `ds-` (as básicas estão em `tokens-interno.css`).
