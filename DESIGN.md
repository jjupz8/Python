# Design System Specification — Apex Admin DS
**Versão:** 1.0.0  
**Status:** Aprovado para Produção  
**Autoria:** Senior UI/UX Designer & Design System Architect  
**Escopo:** Interfaces Administrativas, Analytics e Dashboards Operacionais  

---

## Sumário Executivo

O **Apex Admin Design System** é uma especificação abrangente desenvolvida para unificar a inteligência analítica de alta densidade da Referência 01 (*Zomato Food Delivery Dashboard*) com a modularidade visual e sofisticação ergonômica da Referência 02 (*Dashboard User Panel Vector*).

Este documento é a única fonte da verdade (*Single Source of Truth - SSOT*) para designers, desenvolvedores front-end e engenheiros de produto. Ele fornece fundações visuais, padrões arquiteturais, tokens de design, uma biblioteca de componentes com especificações de estados e regras estritas de responsividade e acessibilidade (WCAG 2.1 AA).

---

# Documento 01 — Visual Analysis (Análise Visual das Referências)

### 1.1 Análise Individual da Referência 01: Zomato Food Delivery Dashboard
*Referência do arquivo:* `media_1795045539966_e0ffe201.jpg`

```
+-------------------------------------------------------------------------------------------------------+
| [BRAND SIDEBAR - CORAL RED] | [TOP KPI DECK: 3 Cards com Accent Tabs]       | [RANKING HORIZONTAL BAR]|
| - Mascote / Ilustração 3D   | - Total Quantity: 15K                         | - Total Quantity by Food|
| - Logo Zomato Delivery      | - Average Quantity: 5.50                      |   (Samosa, Butter Chic.)|
|                             | - Transaction: 3K                             |   Escala 0K - 2K        |
| [FILTER PANEL INTEGRADO]    +-----------------------------------------------+                         |
| - Month (Select)            | [BARRA VERTICAL]         | [FUNIL COMPARATIVO]|                         |
| - Member Type (Select)      | Total Quantity by Month  | Payment_method     |                         |
| - Payment Method (Select)   | Jan - Apr (Yellow/Coral) | UPI, COD, Card     |                         |
| - Food Type (Select)        +--------------------------+--------------------+-------------------------+
| - Restaurant Type (Select)  | [LINE CHART]             | [DONUT CHART]      | [DATA TABLE - MATRIX]   |
|                             | Transaction by Year/Month| Deliver_status     | Type x Member Type      |
|                             | Pontos destacados e tags | Delivered vs Canc. | Colunas: Gold, Reg, Tot |
+-------------------------------------------------------------------------------------------------------+
```

#### A. Identidade Estética e Atmosfera
- **Linguagem Visual:** Dashboard analítico e operacional de alta densidade informativa (*dense reporting*). Estilo moderno, dinâmico e vibrante, focado em tomada de decisão rápida e controle de métricas diárias.
- **Hierarquia Visual:** Clara hierarquização em três faixas horizontais de conteúdo, com uma coluna lateral de controle dedicada e fixa.
- **Paleta de Cores Dominante:**
  - *Primária de Marca:* Rosa Vibrante (`#EC4899` / `#DB2777`), trazendo energia, personalidade e distinção visual.
  - *Acentos Secundários:* Roxo Imperial (`#8B5CF6`), Amarelo Dourado (`#EAB308`) e Laranja Tangerina (`#F97316`), criando uma harmonia cromática acolhedora e moderna.
  - *Superfície dos Cards:* Branco puro (`#FFFFFF`) com bordas suaves e elevações discretas.
  - *Fundo da Interface:* Neutro Lavanda suave (`#FAF7FD`), garantindo contraste sem fadiga ocular.

#### B. Componentes e Estrutura de Apresentação
- **Barra Lateral Monolítica de Filtros:** A barra lateral funciona simultaneamente como âncora de branding e como *Painel de Filtros Globais* (*Filter Panel*). Cada filtro é composto por um label em branco e um select input com fundo translúcido/borda fina branca e chevron indicador.
- **Deck de KPIs com "Accent Tabs":** Os cards de topo (Total Quantity, Average Quantity, Transaction) possuem um detalhe de design característico: uma aba/borda decorativa em amarelo suave na extremidade esquerda/superior, conferindo ritmo visual e distinção sobre cards analíticos comuns.
- **Diversidade de Visualização de Dados (DataViz):**
  - *Ranking Horizontal Bar Chart:* Ordenação decrescente de itens mais vendidos (Samosa: 2427) com degradê cromático decrescente de intensidade (do coral forte ao pêssego claro).
  - *Funil / Barra Bipolada:* Comparativo percentual de métodos de pagamento (UPI vs. COD vs. Card) evidenciando limites (100% até 16.1%).
  - *Donut Chart:* Proporção de entregas (94.25% Delivered vs. 5.75% Cancelled) com anel de espessura média e cores de alto contraste.
  - *Line Chart com Data Markers:* Evolução temporal com labels diretos sobre os nós numéricos (626, 792, 765, 563), eliminando a necessidade de interpolação visual com o eixo Y.
  - *Tabela Matricial com Scroll:* Apresentação tabular de categorias x tipos de clientes (Gold vs. Regular) com linha de totalização destacada.

---

### 1.2 Análise Individual da Referência 02: Dashboard User Panel Vector
*Referência do arquivo:* `media_1795045539911_6ea76cb8.jpg`

```
+-------------------------------------------------------------------------------------------------------+
| [HEADER BAR: "LOREM IPSUM" Verde] [DASHBOARD USER PANEL - Header Superior com Dropdown]               |
+-----------------------------+-------------------------------------------------------------------------+
| [DARK SIDEBAR - #1E293B]    | [AREA CHART CARTESIANO]                       | [WIDGET RELÓGIO] 13:00  |
| - Header Verde Marca        | Grid quadriculado com curva preenchida em     | Amarelo vibrante        |
| - Avatar Usuário (Laranja)  | amarelo e linha de tendência em laranja.      +-------------------------+
|   com Status Online Verde   |                                               | [WIDGET CLIMA] 27°C     |
| - "USERNAME"                +-----------------------+-----------------------+ Verde Lima              |
| - Menu:                     | [SPARKLINE CARD]      | [SPEEDOMETER GAUGE]   +-------------------------+
|   * Dashboard (Active Dot)  | $ 1,561 com mini-área | Arco de 75,3%         | [METRIC CARD LARANJA]   |
|   * Chart                   +-----------------------+-----------------------+ 1,072 M com (+)         |
|   * Apps                    | [CIRCULAR PROGRESS]   | [VERTICAL TIMELINE]   +-------------------------+
|   * Form                    | Anel de 64,5%         | Linha conectora com   | [PROGRESS BARS STACK]   |
|   * Email                   |                       | nós coloridos         | 3 barras (Am, Vd, Lj)   |
|   * Setting                 |                       | (Atividades/Logs)     +-------------------------+
| - Campo Busca Pill Search   |                       |                       | [MINI GAUGES COMPARISON]|
| - "Sign Out" com Ícone      |                       |                       | 3 semi-círculos (70/48) |
+-------------------------------------------------------------------------------------------------------+
```

#### A. Identidade Estética e Atmosfera
- **Linguagem Visual:** Dashboard executivo / de perfil modular (*modular utility dashboard*), com influência de design vetorial limpo, flat moderno e micro-interações ergonômicas.
- **Hierarquia Visual:** Foco em monitoramento de status em tempo real, combinando widgets de utilidade imediata (relógio, previsão do tempo) com indicadores de performance em cartões de formatos proporcionais.
- **Paleta de Cores Dominante:**
  - *Sidebar Estrutural:* Roxo Noturno Profundo (`#1E1035` / `#2D164D`), transmitindo sofisticação, estabilidade e contraste superior.
  - *Canvas Geral:* Neutro Lavanda suave (`#FAF7FD`), trazendo acolhimento, leveza e quebrando a frieza técnica comum de softwares corporativos.
  - *Cores de Destaque Semântico e Visual:*
    - Rosa Vibrante (`#EC4899` / `#DB2777`): Branding primário, botões de ação e destaques principais.
    - Roxo / Violeta (`#8B5CF6` / `#7C3AED`): Status de sistema, indicadores de dados e elementos elevados.
    - Amarelo Canário / Dourado (`#EAB308` / `#F59E0B`): Widget de relógio e arcos de progresso.
    - Laranja Tangerina (`#F97316` / `#EA580C`): Avatar, cartões de alta ênfase numérica e gauge de velocidade.

#### B. Componentes e Estrutura de Apresentação
- **Navegação com Avatar de Usuário:** A sidebar integra o perfil do usuário como elemento de primeiro nível, incluindo um avatar com badge de status online verde vivo, seguido por itens de navegação com ícones de traço limpo e indicador ativo tipo "bullet" branco.
- **Widgets de Cartão Sólido Colorido:** Ao contrário da abordagem corporativa convencional (que usa apenas cards brancos), a Referência 02 utiliza blocos funcionais com cor de fundo chapada (Relógio Amarelo, Clima Verde, Métrica Laranja), excelentes para chamar atenção em centrais de comando ou painéis operacionais.
- **Indicadores de Progresso Ricos em Forma:**
  - *Speedometer / Semi-Circle Gauge:* Indicador de arco único centralizado com percentual em destaque (75,3%).
  - *Circular Ring Chart:* Círculo aberto com espessura refinada indicando 64,5%.
  - *Timeline Vertical de Eventos:* Sequência de marcos ou logs de auditoria com linha guia e marcadores de estado coloridos (verde para sucesso, amarelo para atenção).
  - *Stack de Barras de Progresso e Tri-Gauges:* Conjuntos condensados para comparação instantânea de metas departamentais.

---

### 1.3 Matriz Comparativa: Recorrentes vs. Específicos

| Dimensão de Análise | Referência 01 (Zomato Analytics) | Referência 02 (Modular Panel) | Padrão Recorrente / Convergente |
| :--- | :--- | :--- | :--- |
| **Arquitetura Geral** | Sidebar Lateral Fixa + Grid de Cards | Sidebar Lateral Fixa + Topbar + Grid | Estrutura clássica de dashboard em "L" (Sidebar + Header + Canvas). |
| **Sidebar Color Mode** | Vermelho Coral Vibrante (Brand-centric) | Slate Navy Escuro (Content-centric) | Elemento de navegação visualmente contrastante com o canvas principal. |
| **Tratamento de Cards** | Superfície Branca + Accent Tabs amarelas | Superfície Branca + Cards Sólidos Coloridos | Cartões individuais com bordas arredondadas e divisões bem definidas. |
| **Arredondamento** | Médio (`12px` a `16px`) | Médio a Alto (`10px` a `16px`, pills `9999px`) | Linguagem moderna com raios suaves, sem cantos retos agressivos. |
| **Tipografia** | Sem serifa, forte peso numérico tabular | Sem serifa, geométrica, estilo editorial clean | Uso mandatório de tipografia Sans-Serif com ênfase em hierarquia numérica. |
| **Filtros e Controles** | Sidebar dedicada para filtros em lote | Search pill na sidebar, sem filtros visíveis | Necessidade de controle de busca rápido e filtros contextuais. |
| **Data Visualization** | Foco em distribuição, volumes e matriz | Foco em taxas percentuais, metas e tempo | Necessidade de suportar tanto gráficos lineares/barras quanto gauges/anéis. |

---

### 1.4 Resolução de Divergências e Proposta de Unificação

Para criar um Design System coeso, profissional e escalável, resolvemos as divergências fundamentais com critérios técnicos de usabilidade:

1. **Divergência de Sidebar (Coral Vibrante vs. Dark Slate Navy):**
   - *Problema:* Uma sidebar 100% coral pode causar saturação e cansaço visual; por outro lado, uma sidebar puramente neutra carece de calor e identidade moderna.
   - *Solução Unificada:* Adotamos o **Roxo Noturno Profundo (`#1E1035` / `#2D164D`)** como o tema padrão da barra lateral (*Standard Enterprise*), integrando a cor **Rosa Vibrante (`#EC4899` / `#DB2777`)** como a cor de marca, destaque ativo e botões primários, com acentos em **Roxo Imperial (`#8B5CF6`)**, **Amarelo Dourado (`#EAB308`)** e **Laranja Tangerina (`#F97316`)**.
2. **Divergência de Cor de Fundo (Cinza Frio vs. Bege Areia):**
   - *Problema:* Fundos frios industriais não combinam com a atmosfera calorosa de gastronomia e restaurantes.
   - *Solução Unificada:* Padronizamos o fundo da aplicação em um **Neutro Lavanda Suave Calibrado (`#FAF7FD`)**, garantindo contraste WCAG AAA para cards brancos (`#FFFFFF`) e permitindo que as cores vibrantes de dados (rosa, roxo, amarelo e laranja) sobressaiam com máxima fidelidade.
3. **Unificação dos Cards (Brancos com Abas vs. Cards Sólidos Coloridos):**
   - *Solução Unificada:* O card base será sempre **Branco Puro (`#FFFFFF`)** com borda ultra-sutil de 1px e sombra de elevação. Introduzimos dois modificadores formais:
     - `Card--accent-tab`: Recebe o chanfro/borda sutil colorido superior ou lateral nas cores da paleta: Rosa (`#EC4899`), Roxo (`#8B5CF6`), Amarelo (`#EAB308`) e Laranja (`#F97316`).
     - `Card--solid-highlight`: Variação com preenchimento colorido sólido (Amarelo Âmbar, Laranja Tangerina, Roxo ou Rosa).

---

# Documento 02 — Visual Foundation (Fundações Visuais)

### 2.1 Paleta de Cores e Tokens Semânticos

A paleta foi calculada para atingir índices de contraste superiores a 4.5:1 (WCAG AA) para textos normais e 3:1 para elementos de interface e gráficos.

#### A. Cores Institucionais e Estruturais (Brand & Neutral)

| Token Semântico | HEX Estimado | RGB Estimado | Aplicação e Finalidade |
| :--- | :--- | :--- | :--- |
| `color.brand.primary` | `#EC4899` | `rgb(236, 72, 153)` | Rosa vibrante: identidade primária, botões de ação, marca e destaques principais. |
| `color.brand.primary-hover` | `#DB2777` | `rgb(219, 39, 119)` | Rosa escuro para estado hover de componentes primários. |
| `color.brand.primary-subtle` | `#FCE7F3` | `rgb(252, 231, 243)` | Fundo de badges ativas, foco suave e seleções leves em rosa. |
| `color.brand.secondary` | `#1E1035` | `rgb(30, 16, 53)` | Roxo Noturno Profundo: fundo da Sidebar dark, cabeçalhos de alta ênfase. |
| `color.brand.secondary-surface`| `#2D164D` | `rgb(45, 22, 77)` | Superfície violeta elevada dentro da sidebar, inputs escuros. |
| `color.surface.canvas` | `#FAF7FD` | `rgb(250, 247, 253)` | Neutro Lavanda Suave: fundo principal da aplicação. |
| `color.surface.card` | `#FFFFFF` | `rgb(255, 255, 255)` | Fundo dos cards de dados, modais, dropdowns e tabelas. |
| `color.surface.muted` | `#F5EEFB` | `rgb(245, 238, 251)` | Fundo de cabeçalhos de tabelas, inputs neutros e áreas inativas. |

#### B. Cores de Suporte e Acentos Multifuncionais (Rosa, Roxo, Amarelo e Laranja)

| Token Semântico | HEX Estimado | RGB Estimado | Aplicação e Finalidade |
| :--- | :--- | :--- | :--- |
| `color.accent.pink` | `#EC4899` | `rgb(236, 72, 153)` | Rosa vibrante: botões principais, chamadas de ação e tabs de destaque. |
| `color.accent.purple` | `#8B5CF6` | `rgb(139, 92, 246)` | Roxo / Violeta: status de pedidos mesa/salão, métricas secundárias e badges. |
| `color.accent.purple-subtle` | `#EDE9FE` | `rgb(237, 233, 254)` | Fundo sutil para chips e tags roxas. |
| `color.accent.yellow` | `#EAB308` | `rgb(234, 179, 8)` | Amarelo Dourado: Accent tab, widget de relógio, alertas e fatias de dados. |
| `color.accent.yellow-subtle` | `#FEF9C3` | `rgb(254, 249, 195)` | Fundo sutil de cartões de aviso ou abas amarelas. |
| `color.accent.orange` | `#F97316` | `rgb(249, 115, 22)` | Laranja Tangerina: avatar, balcão, velocímetro e indicadores numéricos. |
| `color.accent.orange-subtle` | `#FFEDD5` | `rgb(255, 237, 213)` | Fundo sutil para elementos de atenção e tags laranjas. |

#### C. Cores de Texto e Tipografia

| Token Semântico | HEX Estimado | RGB Estimado | Taxa de Contraste | Aplicação Principal |
| :--- | :--- | :--- | :--- | :--- |
| `color.text.primary` | `#1E1035` | `rgb(30, 16, 53)` | ~15:1 no branco | Títulos principais, valores de KPIs, números grandes em roxo escuro. |
| `color.text.secondary` | `#584B68` | `rgb(88, 75, 104)` | ~7.5:1 no branco | Rótulos de cards, subtítulos de gráficos, descrições. |
| `color.text.tertiary` | `#9B8EA9` | `rgb(155, 142, 169)` | ~3.5:1 no branco | Placeholders, eixos de gráficos, textos desabilitados. |
| `color.text.inverse` | `#FFFFFF` | `rgb(255, 255, 255)` | ~16:1 no roxo | Textos na sidebar escura, dentro de botões primários. |

#### D. Cores Semânticas de Estado (Feedback)

| Token Semântico | HEX Estimado | RGB Estimado | Aplicação |
| :--- | :--- | :--- | :--- |
| `color.feedback.success` | `#10B981` | `rgb(16, 185, 129)` | Metas atingidas, transações concluídas, clientes com opt-in. |
| `color.feedback.warning` | `#F59E0B` | `rgb(245, 158, 11)` | Atenção operacional, cancelamentos parciais, latência (Amarelo/Âmbar). |
| `color.feedback.danger` | `#E11D48` | `rgb(225, 29, 72)` | Falhas no sistema, transações rejeitadas, pedidos cancelados. |
| `color.feedback.info` | `#8B5CF6` | `rgb(139, 92, 246)` | Dicas, dados neutros em progresso, avisos do sistema (Roxo). |

#### E. Paleta Categórica para Visualização de Dados (DataViz Palette - Rosa, Roxo, Amarelo e Laranja)

Cores calculadas para máxima harmonia visual entre as séries de gráficos (Donut, Barras e Linhas):

```
Série 01 (Rosa Vibrante)    : #EC4899 (Pink 500)
Série 02 (Roxo Imperial)    : #8B5CF6 (Purple / Violet 500)
Série 03 (Amarelo Dourado)  : #EAB308 (Yellow 500)
Série 04 (Laranja Tangerina): #F97316 (Orange 500)
Série 05 (Fúcsia Magenta)   : #D946EF (Fuchsia 500)
Série 06 (Âmbar Suave)      : #FBBF24 (Amber 400)
```

---

### 2.2 Sistema Tipográfico

O sistema utiliza a família tipográfica **`Plus Jakarta Sans`** (ou **`Inter`** como fallback universal). Ambas oferecem alta legibilidade em telas de baixa e alta densidade de pixels, com excelente desenho de numerais tabulares para dashboards operacionais.

```css
/* Configuração essencial de renderização */
font-family: 'Plus Jakarta Sans', 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
font-feature-settings: "cv02", "cv03", "cv04", "cv11", "tnum"; /* Números tabulares monospaçados para métricas */
```

#### Escala Tipográfica Padronizada

| Nível / Token | Tamanho (px / rem) | Peso (Weight) | Altura de Linha | Espaçamento (Tracking) | Uso Recomendado |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `font.display.lg` | `36px` / `2.25rem` | Bold (700) | `44px` / 1.22 | `-0.025em` | KPIs comemorativos, números de impacto de tela cheia. |
| `font.display.md` | `28px` / `1.75rem` | Bold (700) | `36px` / 1.28 | `-0.02em` | Valores principais de KPI (ex.: "15K", "1,072 M", "13:00"). |
| `font.heading.xl` | `22px` / `1.375rem`| SemiBold (600)| `28px` / 1.27 | `-0.015em` | Título do painel ("FOOD DELIVERY DASHBOARD"). |
| `font.heading.lg` | `18px` / `1.125rem`| SemiBold (600)| `24px` / 1.33 | `-0.01em` | Títulos de Cards de gráficos ("Total Quantity by Food"). |
| `font.heading.md` | `15px` / `0.9375rem`| Medium (500) | `20px` / 1.33 | `0.00em` | Subtítulos de seções, cabeçalhos de tabelas, menus. |
| `font.body.md` | `14px` / `0.875rem` | Regular (400) | `20px` / 1.42 | `0.00em` | Textos corridos, linhas de tabelas, opções de select. |
| `font.body.sm` | `12px` / `0.75rem`  | Medium (500) | `16px` / 1.33 | `+0.01em` | Labels de eixos de gráficos, tags, status, datas ("FRIDAY, 17").|
| `font.caption` | `11px` / `0.6875rem`| Regular (400) | `14px` / 1.27 | `+0.02em` | Legendas técnicas, tooltips auxiliares, notas de rodapé.|

---

### 2.3 Espaçamento e Grid Espacial (Escala de 8pt)

Todo o layout é baseado no modelo de caixa modular de 8 pontos, utilizando subdivisões de 4 pontos exclusivamente para ajustes de densidade fina (como padding interno de botões e badges).

```
[4px]   space.0.5  -> Micro-espaçamentos (ícone + label, separador fino)
[8px]   space.1    -> Espaçamento compacto interno (badges, tags, botões compactos)
[12px]  space.1.5  -> Padding de inputs de filtro, margem interna de lista
[16px]  space.2    -> Padding padrão de cards compactos, gaps entre botões
[20px]  space.2.5  -> Padding padrão de cards de gráficos grandes
[24px]  space.3    -> Gutter padrão entre colunas do dashboard
[32px]  space.4    -> Espaçamento entre seções principais verticais
[48px]  space.6    -> Separações macro de layout
```

---

### 2.4 Raios de Borda (Border Radius)

A identidade visual equilibra a elegância contida da Ref 01 com o dinamismo suave da Ref 02:

| Token | Valor em Pixels | Aplicação |
| :--- | :--- | :--- |
| `radius.xs` | `4px` | Checkboxes, tags microscópicas, barras de progresso finas. |
| `radius.sm` | `6px` | Botões secundários, itens de menu dropdown, inputs comuns. |
| `radius.md` | `10px` | Inputs de filtro da sidebar, badges médias. |
| `radius.lg` | `14px` | Cards padrão do dashboard (KPIs, tabelas, gráficos). |
| `radius.xl` | `20px` | Modais, painéis flutuantes, cards destacados. |
| `radius.full` | `9999px` | Avatares circulares, pills de busca, status dots, badges pill. |

---

### 2.5 Sombras e Profundidade (Elevation System)

Para evitar sombras pesadas e ultrapassadas, o Design System emprega elevações compostas por múltiplas camadas translúcidas de difusão de luz ambiente:

```css
/* Elevação 0: Elemento alinhado ao plano */
--shadow-0: none;

/* Elevação 1: Cards comuns de dados em repouso */
--shadow-1: 0 1px 3px 0 rgba(15, 23, 42, 0.05), 0 1px 2px -1px rgba(15, 23, 42, 0.05);

/* Elevação 2: Cards com hover ativo, menus dropdown abertos */
--shadow-2: 0 4px 6px -1px rgba(15, 23, 42, 0.07), 0 2px 4px -2px rgba(15, 23, 42, 0.05);

/* Elevação 3: Cards flutuantes, gavetas laterais de filtro (Filter Drawer) */
--shadow-3: 0 10px 15px -3px rgba(15, 23, 42, 0.08), 0 4px 6px -4px rgba(15, 23, 42, 0.04);

/* Elevação 4: Modais centrais, popups críticos de confirmação */
--shadow-4: 0 20px 25px -5px rgba(15, 23, 42, 0.10), 0 8px 10px -6px rgba(15, 23, 42, 0.05);
```

---

# Documento 03 — Layout Architecture (Arquitetura de Layout)

### 3.1 Anatomia da Estrutura Geral

A composição do dashboard administrativo é organizada em um modelo de **3 Zonas Estruturais Fixas**:

```
+---------------------------------------------------------------------------------------------------+
| 1. SIDEBAR (260px)      | 2. TOPBAR HEADER (Altura: 64px, Sticky)                                 |
|                         +-------------------------------------------------------------------------+
| [Logo + Identificação]  | 3. MAIN CONTENT CANVAS (Fundo: #F8FAFC, Rolagem Independente)           |
| [Perfil / Avatar Box]   |   +-----------------------------------------------------------------+   |
| [Navegação de Módulos]  |   | LINHA 01: KPI Deck Superior (Colunas flexíveis / Grid 12)       |   |
| [Painel de Filtros /    |   +-----------------------------------------------------------------+   |
|  Busca Rápida]          |   | LINHA 02: Gráficos Primários (Tendências, Funil, Rankings)      |   |
|                         |   +-----------------------------------------------------------------+   |
| [Footer / Sign Out]     |   | LINHA 03: Indicadores Circulares / Linhas / Tabelas Operacionais|   |
+-------------------------+---+-----------------------------------------------------------------+---+
```

### 3.2 O Grid Responsivo de 12 Colunas

O container principal é regido por um grid CSS de 12 colunas fracionárias simétricas:
- **Gutter entre colunas:** `20px` (Desktop intermediário) a `24px` (Monitores Widescreen).
- **Row Gap entre linhas de cards:** `24px`.
- **Margem externa do canvas:** `24px` em todas as bordas (Top, Right, Bottom, Left).
- **Comportamento Modular de Distribuição:**
  - *KPI Cards:* Ocupam 4 colunas cada (em telas largas de 3 cards) ou 3 colunas cada (em 4 cards).
  - *Gráficos de Distribuição:* Ocupam 4 colunas cada (Divisão balanceada de 3 blocos).
  - *Tabelas e Gráficos Comparativos:* Ocupam 6 colunas (Divisão 50/50) ou 8 colunas para tabelas complexas + 4 colunas para medidores radiais.

### 3.3 Barra Lateral (Sidebar) — Especificação Técnica
- **Largura Aberta (Desktop Default):** `260px`.
- **Largura Recolhida (Icon-Rail Mode):** `80px`.
- **Comportamento Mobile:** Oculta por padrão; transforma-se em um Drawer flutuante com overlay escuro (`rgba(15, 23, 42, 0.6)`), acionado por botão hamburger no header.
- **Zonas Internas da Sidebar:**
  1. *Header de Marca (Altura 72px):* Contém o logotipo e nome do produto, com botão de recolhimento no canto superior direito (inspirado no botão "X" da Ref 02).
  2. *User Profile Box (Opcional, altura ~80px):* Avatar circular de 44px com indicador de status online (ponto verde de 10px posicionado a 45° no canto inferior direito) e rótulo do cargo/nome.
  3. *Navegação de Páginas:* Lista vertical de links com ícone à esquerda de 20px, texto alinhado e indicador ativo (cápsula sutil de fundo ou marcador bullet circular na borda direita, como na Ref 02).
  4. *Painel de Filtros Integrados (Herança Ref 01):* Seção colapsável contendo campos de filtro rápido (`Month`, `Segment`, `Status`) com rótulos compactos de 12px.
  5. *Footer da Sidebar:* Campo de busca estilo pílula arredondada (`radius.full`) e botão "Sign Out" fixado na extremidade inferior.

### 3.4 Cabeçalho Superior (Header / Topbar)
- **Altura Fixa:** `64px`.
- **Posicionamento:** `position: sticky; top: 0; z-index: 40;` com superfície em `#FFFFFF` e borda inferior `1px solid #E2E8F0`.
- **Conteúdo da Barra:**
  - *Esquerda:* Botão de alternância da sidebar (expandir/recolher) + Breadcrumbs com indicador da página atual.
  - *Centro:* Título dinâmico da tela ou barra de pesquisa universal contextual.
  - *Direita:* Controles rápidos de utilidade — seletor de período global, sininho de notificações com badge numérico vermelho e menu dropdown de perfil do operador.

---

# Documento 04 — Component Library (Biblioteca de Componentes UI)

A biblioteca padroniza cada componente com propriedades exatas, permitindo reprodução fiel sem ambiguidades.

### 4.1 Componentes Estruturais

#### Componente: Card Base (`Card`)
- **Finalidade:** Bloco universal de agrupamento visual de informações.
- **Dimensões:** Altura auto-ajustável pelo conteúdo; largura definida pelas colunas do grid.
- **Preenchimento e Borda:** `background: #FFFFFF; border: 1px solid #E2E8F0; border-radius: 14px; box-shadow: var(--shadow-1);`.
- **Padding:** `20px` (Interno padrão).
- **Variantes Oficiais:**
  - `Card--default`: Branco puro limpo.
  - `Card--accent-tab`: Recebe uma faixa colorida decorativa na borda esquerda (`border-left: 5px solid var(--color-accent-amber);`) ou superior, remetendo aos cards da Ref 01.
  - `Card--solid-highlight`: Fundo totalmente preenchido em cores temáticas (Amarelo `#F59E0B`, Laranja `#EA580C`, Verde `#65A30D`), com textos em `#FFFFFF` ou `#0F172A` para cards de alarme ou clima/relógio (Ref 02).

---

### 4.2 Componentes de Indicadores e Métricas

#### Componente: KPI Metric Card
- **Finalidade:** Exibir métricas quantitativas de alta relevância instantânea (Ref 01: "Total Quantity", "Average Quantity", "Transaction").
- **Anatomia Visual:**
  - *Header do Card:* Título da métrica (`font.body.sm`, cor `#475569`, peso 500, uppercase ou title-case).
  - *Corpo do Card:* Valor numérico em destaque (`font.display.md` - 28px/32px, bold, cor primária `#E11D48` ou `#0F172A`).
  - *Ícone Decorativo / Auxiliar:* Alinhado à direita do valor principal (dimensão recomendada: 36x36px a 44x44px).
  - *Footer de Tendência (Opcional):* Badge de comparação percentual (ex: `+12.4% vs mês anterior`).
- **Estados:**
  - *Default:* Fundo branco, elevação 1.
  - *Hover:* Sombra elevada para `--shadow-2`, transição suave de `transform: translateY(-2px);` em 200ms.
  - *Loading:* Placeholder skeleton animado com efeito shimmer cobrindo o título e o número.

```
+------------------------------------------------------+
| Total Quantity                                       |
|                                                      |
|   15K               [ ÍCONE 3D / VECTOR 40x40px ]    |
|                                                      |
|   +8.5% este mês                                     |
+------------------------------------------------------+
```

#### Componente: Semi-Circle Speedometer Gauge
- **Finalidade:** Demonstrar aproveitamento de capacidade, meta atingida ou índice de satisfação (Ref 02: `75,3%`).
- **Anatomia Visual:**
  - Arco de fundo (Track): Cinza claro (`#E2E8F0`), espessura de traço `14px`, ângulo de 180°.
  - Arco ativo (Progress): Laranja vibrante (`#EA580C`) ou Coral (`#E11D48`), com extremidades arredondadas (`stroke-linecap: round`).
  - Label Central: Valor numérico em `font.heading.xl` (bold) + rótulo descritivo abaixo em `font.caption`.

#### Componente: Circular Ring Progress
- **Finalidade:** Exibição percentual compacta (Ref 02: `64,5%`).
- **Anatomia Visual:** Anel SVG de 270° ou 360°, diâmetro de `120px`, espessura do stroke `12px`, preenchimento ativo em Amarelo Dourado (`#F59E0B`).

#### Componente: Utility Widget Cards (Relógio, Clima e Destaque)
- **Finalidade:** Apresentar informações contextuais e utilitárias de suporte (Ref 02).
- **Variante Relógio:** Fundo `#F59E0B` (Amarelo Âmbar), texto do horário em `32px` Bold `#0F172A`, data abaixo em `12px` Medium.
- **Variante Clima:** Fundo `#65A30D` (Verde Lima), ícone de nuvem estilizado em traço branco/claro de 32px e temperatura em `24px` Bold.
- **Variante Métrica com Ação:** Fundo `#EA580C` (Laranja), botão de ação rápida circular no topo direito com ícone `(+)`.

---

### 4.3 Componentes de Visualização de Dados (DataViz)

#### Componente: Horizontal Ranking Bar Chart
- **Finalidade:** Comparar itens de uma categoria com nomes longos (Ref 01: "Total Quantity by Food").
- **Especificações:**
  - *Rótulo da Categoria:* Alinhado à esquerda, largura máxima reservada de `110px`, tipografia `font.body.sm`, com truncamento por reticências se necessário.
  - *Trilho da Barra:* Altura fixa da barra: `14px` a `18px`, raio de curvatura `radius.xs` (4px).
  - *Degradê Cromático de Ranking:* O primeiro item recebe a cor cheia (`#E11D48`), com atenuação gradual calculada para os itens subsequentes até atingir `#FECDD3` nos menores valores.
  - *Valor Numérico:* Posicionado à direita de cada barra, em texto legível `font.body.sm` Bold (`#0F172A`).
  - *Eixo X Inferior:* Linha base sutil com marcações de escala (`0K`, `1K`, `2K`).

#### Componente: Bidirectional Funnel Bar Chart
- **Finalidade:** Apresentação comparativa em formato de funil simétrico horizontal (Ref 01: "Payment_method").
- **Especificações:** Barras centralizadas horizontalmente indicando o volume decrescente de cada modalidade (ex: UPI > COD > Card), acompanhadas de cotas de porcentagem superior (100%) e inferior (16.1%).

#### Componente: Donut Chart com Rótulos de Proporção
- **Finalidade:** Relação parte-todo (Ref 01: "Deliver_status").
- **Especificações:**
  - *Diâmetro Externo:* `160px`.
  - *Diâmetro Interno (Cutout):* `100px` (Espessura do anel: `30px`).
  - *Cores:* Fatias em Vermelho Coral (`#E11D48`) e Amarelo Dourado (`#F59E0B`).
  - *Callout Labels:* Linhas conectoras apontando diretamente para as fatias com a porcentagem calculada (ex: `94.25%` e `5.75%`), acompanhadas por legenda lateral com pontos indicadores.

#### Componente: Line Chart com Marcadores Numéricos
- **Finalidade:** Exibição temporal contínua (Ref 01: "Transaction by Year and Month").
- **Especificações:**
  - *Linha Principal:* Espessura de `3px`, cor `#E11D48`.
  - *Marcadores de Dados:* Círculos de `8px` com preenchimento em `#F59E0B` e borda de `2px` branca.
  - *Floating Data Badges:* Cada marcador possui uma etiqueta numérica estática diretamente acima do ponto (ex: `626`, `792`), permitindo leitura sem hover.
  - *Eixos:* Linhas de grade cinza translúcidas (`#F1F5F9`) no eixo Y e rótulos mensais no eixo X.

#### Componente: Data Table Matricial
- **Finalidade:** Exibir cruzamentos multidimensionais densos (Ref 01: "Transaction by Food Type & Member Type").
- **Especificações:**
  - *Cabeçalho da Tabela:* Fundo cinza suave (`#F8FAFC`), altura da linha `40px`, tipografia `font.body.sm` SemiBold em cor `#E11D48`.
  - *Linhas de Dados:* Altura `36px` a `40px`, borda inferior de `1px solid #F1F5F9`. Alinhamento numérico à direita.
  - *Linha de Totalização:* Fundo destacado levemente, tipografia `Bold`, borda superior dupla ou reforçada de `2px solid #E2E8F0`.
  - *Barra de Rolagem Customizada:* Barra de rolagem discreta de 6px com raio arredondado para navegação vertical e horizontal suave.

#### Componente: Vertical Activity Timeline
- **Finalidade:** Registro cronológico de auditoria, eventos de usuários ou histórico de status (Ref 02).
- **Especificações:**
  - Linha vertical conectora contínua de `2px solid #E2E8F0`.
  - Nós circulares de `12px` posicionados no centro da linha, com preenchimentos semânticos (Verde `#65A30D` para sucesso, Amarelo `#F59E0B` para pendência).
  - Título do evento em `font.heading.md` (Medium) e texto explicativo abaixo em `font.body.sm` (cor `#64748B`).

---

### 4.4 Componentes de Interação e Formulários

#### Componente: Select Dropdown (Estilo Sidebar Ref 01)
- **Finalidade:** Filtragem categórica rápida.
- **Especificações:**
  - *Altura:* `38px`.
  - *Fundo:* Translúcido na sidebar (`rgba(255, 255, 255, 0.12)`) ou Branco `#FFFFFF` em superfície clara.
  - *Borda:* `1px solid rgba(255, 255, 255, 0.3)` na sidebar; `1px solid #CBD5E1` no canvas.
  - *Raio:* `radius.sm` (6px).
  - *Tipografia:* Texto de seleção em branco (na sidebar escura/coral) ou `#0F172A` (no light mode).
  - *Ícone Indicador:* Chevron apontando para baixo com rotação animada de 180° ao abrir.

#### Componente: Pill Search Input (Estilo Sidebar Ref 02)
- **Finalidade:** Pesquisa rápida dentro de menus ou telas.
- **Especificações:**
  - *Formato:* Altura de `36px`, raio totalmente arredondado (`radius.full` - 9999px).
  - *Fundo:* Cinza suave escurecido (`rgba(255, 255, 255, 0.15)`) com texto claro e ícone de lupa no lado direito.

#### Componente: Botão Padrão (`Button`)
- **Variante Primária:** Fundo Coral `#E11D48`, texto branco, sombra suave, padding horizontal `16px`, altura `40px`, raio `8px`.
- **Variante Secundária:** Fundo branco, borda `1px solid #CBD5E1`, texto `#334155`.
- **Variante Ghost / Ícone:** Fundo transparente, hover com preenchimento sutil `rgba(15, 23, 42, 0.04)`.
- **Estados:**
  - *Hover:* Escurecimento de 8% da cor base.
  - *Active:* `transform: scale(0.98);`.
  - *Focus-visible:* Anel de foco duplo (`box-shadow: 0 0 0 2px #FFFFFF, 0 0 0 4px #E11D48;`).
  - *Disabled:* Opacidade de 50%, cursor `not-allowed`.

---

# Documento 05 — Design Tokens (Catálogo & Implementação)

### 5.1 Tabela de Mapeamento de Tokens

| Categoria | Token Name | Valor CSS / Hex | Descrição de Uso |
| :--- | :--- | :--- | :--- |
| **Color** | `--color-brand-primary` | `#EC4899` | Rosa Vibrante: destaque primário e botões. |
| **Color** | `--color-brand-primary-hover` | `#DB2777` | Rosa escuro para hover primário. |
| **Color** | `--color-brand-secondary` | `#1E1035` | Roxo Noturno Profundo: navegação lateral. |
| **Color** | `--color-brand-secondary-surface` | `#2D164D` | Superfície violeta elevada da sidebar. |
| **Color** | `--color-surface-canvas` | `#FAF7FD` | Neutro Lavanda Suave: fundo estrutural. |
| **Color** | `--color-surface-card` | `#FFFFFF` | Superfície de cartões de gráficos e tabelas. |
| **Color** | `--color-accent-pink` | `#EC4899` | Rosa para KPIs de destaque e CTAs. |
| **Color** | `--color-accent-purple` | `#8B5CF6` | Roxo / Violeta para indicadores e badges. |
| **Color** | `--color-accent-yellow` | `#EAB308` | Amarelo dourado decorativo e de alerta. |
| **Color** | `--color-accent-orange` | `#F97316` | Laranja para gauges e destaques de ação. |
| **Color** | `--color-border-subtle` | `#F3E8FF` | Divisores internos de tabelas. |
| **Color** | `--color-border-default` | `#E9D5FF` | Bordas suaves de cards e divisores. |
| **Color** | `--color-border-focus` | `#EC4899` | Contorno de foco rosa em campos editáveis. |
| **Spacing** | `--space-1` | `4px` | Ajustes finos de alinhamento. |
| **Spacing** | `--space-2` | `8px` | Gap interno de componentes pequenos. |
| **Spacing** | `--space-3` | `12px` | Padding interno de inputs e selects. |
| **Spacing** | `--space-4` | `16px` | Espaçamento padrão de cards compactos. |
| **Spacing** | `--space-5` | `20px` | Padding padrão de cards de visualização. |
| **Spacing** | `--space-6` | `24px` | Gutter entre colunas de grid. |
| **Spacing** | `--space-8` | `32px` | Separação entre blocos funcionais verticais.|
| **Radius** | `--radius-sm` | `6px` | Contorno para inputs e dropdowns. |
| **Radius** | `--radius-md` | `10px` | Contorno para botões médios e tags. |
| **Radius** | `--radius-lg` | `14px` | Contorno padrão para todos os cards. |
| **Radius** | `--radius-full`| `9999px` | Elementos circulares e pills. |
| **Elevation**| `--shadow-card` | `0 1px 3px rgba(30,16,53,0.06)` | Sombra sutil de repouso para cartões. |
| **Elevation**| `--shadow-dropdown`| `0 10px 15px -3px rgba(30,16,53,0.08)` | Sombra de elementos suspensos. |

---

### 5.2 Implementação em CSS Custom Properties (`:root`)

```css
:root {
  /* Brand & Core Surfaces (Tons de Rosa e Roxo) */
  --color-brand-primary: #EC4899;
  --color-brand-primary-hover: #DB2777;
  --color-brand-primary-subtle: #FCE7F3;
  --color-brand-secondary: #1E1035;
  --color-brand-secondary-surface: #2D164D;
  
  --color-surface-canvas: #FAF7FD;
  --color-surface-card: #FFFFFF;
  --color-surface-muted: #F5EEFB;

  /* Accent & Multipurpose Colors (Rosa, Roxo, Amarelo e Laranja) */
  --color-accent-pink: #EC4899;
  --color-accent-pink-subtle: #FCE7F3;
  --color-accent-purple: #8B5CF6;
  --color-accent-purple-subtle: #EDE9FE;
  --color-accent-yellow: #EAB308;
  --color-accent-yellow-subtle: #FEF9C3;
  --color-accent-orange: #F97316;
  --color-accent-orange-subtle: #FFEDD5;

  /* Typography Colors */
  --color-text-primary: #1E1035;
  --color-text-secondary: #584B68;
  --color-text-tertiary: #9B8EA9;
  --color-text-inverse: #FFFFFF;

  /* Borders & Dividers */
  --color-border-subtle: #F3E8FF;
  --color-border-default: #E9D5FF;
  --color-border-strong: #D8B4FE;

  /* Semantic Feedback */
  --color-feedback-success: #10B981;
  --color-feedback-warning: #F59E0B;
  --color-feedback-danger: #E11D48;
  --color-feedback-info: #8B5CF6;

  /* DataViz Palette (Rosa, Roxo, Amarelo e Laranja) */
  --dataviz-series-1: #EC4899;
  --dataviz-series-2: #8B5CF6;
  --dataviz-series-3: #EAB308;
  --dataviz-series-4: #F97316;
  --dataviz-series-5: #D946EF;
  --dataviz-series-6: #FBBF24;

  /* Typography Scales */
  --font-family-base: 'Plus Jakarta Sans', 'Inter', -apple-system, sans-serif;
  --font-size-display-lg: 2.25rem; /* 36px */
  --font-size-display-md: 1.75rem; /* 28px */
  --font-size-heading-xl: 1.375rem; /* 22px */
  --font-size-heading-lg: 1.125rem; /* 18px */
  --font-size-heading-md: 0.9375rem; /* 15px */
  --font-size-body-md: 0.875rem; /* 14px */
  --font-size-body-sm: 0.75rem; /* 12px */
  --font-size-caption: 0.6875rem; /* 11px */

  /* Spacing Scale (8pt Grid System) */
  --space-0-5: 4px;
  --space-1: 8px;
  --space-1-5: 12px;
  --space-2: 16px;
  --space-2-5: 20px;
  --space-3: 24px;
  --space-4: 32px;
  --space-6: 48px;

  /* Radii */
  --radius-xs: 4px;
  --radius-sm: 6px;
  --radius-md: 10px;
  --radius-lg: 14px;
  --radius-xl: 20px;
  --radius-full: 9999px;

  /* Shadows */
  --shadow-1: 0 1px 3px 0 rgba(15, 23, 42, 0.05), 0 1px 2px -1px rgba(15, 23, 42, 0.05);
  --shadow-2: 0 4px 6px -1px rgba(15, 23, 42, 0.07), 0 2px 4px -2px rgba(15, 23, 42, 0.05);
  --shadow-3: 0 10px 15px -3px rgba(15, 23, 42, 0.08), 0 4px 6px -4px rgba(15, 23, 42, 0.04);
  --shadow-4: 0 20px 25px -5px rgba(15, 23, 42, 0.10), 0 8px 10px -6px rgba(15, 23, 42, 0.05);

  /* Layout Constants */
  --sidebar-width-expanded: 260px;
  --sidebar-width-collapsed: 80px;
  --topbar-height: 64px;
  --grid-gutter: 24px;
  
  /* Z-Index Hierarchy */
  --z-index-base: 1;
  --z-index-card: 10;
  --z-index-sticky: 30;
  --z-index-topbar: 40;
  --z-index-sidebar: 50;
  --z-index-modal: 100;
  --z-index-toast: 150;
}
```

---

### 5.3 Estrutura JSON dos Tokens (W3C Design Tokens Community Group Format)

```json
{
  "color": {
    "brand": {
      "primary": { "value": "#EC4899", "type": "color" },
      "primary-hover": { "value": "#DB2777", "type": "color" },
      "secondary": { "value": "#1E1035", "type": "color" },
      "secondary-surface": { "value": "#2D164D", "type": "color" }
    },
    "surface": {
      "canvas": { "value": "#FAF7FD", "type": "color" },
      "card": { "value": "#FFFFFF", "type": "color" },
      "muted": { "value": "#F5EEFB", "type": "color" }
    },
    "accent": {
      "pink": { "value": "#EC4899", "type": "color" },
      "purple": { "value": "#8B5CF6", "type": "color" },
      "yellow": { "value": "#EAB308", "type": "color" },
      "orange": { "value": "#F97316", "type": "color" }
    },
    "text": {
      "primary": { "value": "#1E1035", "type": "color" },
      "secondary": { "value": "#584B68", "type": "color" },
      "tertiary": { "value": "#9B8EA9", "type": "color" },
      "inverse": { "value": "#FFFFFF", "type": "color" }
    }
  },
  "spacing": {
    "xs": { "value": "4px", "type": "dimension" },
    "sm": { "value": "8px", "type": "dimension" },
    "md": { "value": "16px", "type": "dimension" },
    "lg": { "value": "24px", "type": "dimension" },
    "xl": { "value": "32px", "type": "dimension" }
  },
  "borderRadius": {
    "sm": { "value": "6px", "type": "dimension" },
    "md": { "value": "10px", "type": "dimension" },
    "lg": { "value": "14px", "type": "dimension" },
    "pill": { "value": "9999px", "type": "dimension" }
  }
}
```

---

# Documento 06 — Responsive Guidelines (Diretrizes de Responsividade)

### 6.1 Breakpoints do Sistema

| Breakpoint | Faixa de Resolução | Dispositivos Alvo | Comportamento Estrutural |
| :--- | :--- | :--- | :--- |
| **`xs` (Mobile)** | `< 640px` | Smartphones verticais | Coluna única (100% width). Sidebar oculta em Drawer off-canvas. |
| **`sm` (Large Mobile)** | `640px - 767px` | Smartphones horizontais | Grid de 2 colunas para KPIs. Tabelas ganham scroll horizontal forçado. |
| **`md` (Tablet)** | `768px - 1023px` | Tablets e iPads verticais | Sidebar em modo recolhido (ícones, 80px). Grid de 2 a 3 colunas. |
| **`lg` (Desktop)** | `1024px - 1439px`| Laptops e Monitores padrão | Sidebar expandida (260px). Grid completo de 12 colunas operando. |
| **`xl` (Widescreen)** | `≥ 1440px` | Monitores QHD/4K Ultrawide| Layout fluido com espaçamentos otimizados de 24px entre cards. |

---

### 6.2 Comportamento e Reorganização dos Componentes

#### 1. Reorganização do Deck de KPIs
- **Desktop (`lg` / `xl`):** 3 ou 4 cards distribuídos horizontalmente lado a lado (`grid-column: span 4;` ou `span 3;`).
- **Tablet (`md`):** Grid de 2 colunas x 2 linhas, mantendo visual balanceado.
- **Mobile (`xs`):** Empilhamento vertical total (`grid-column: span 12;`), com altura de card reduzida para otimizar espaço de tela.

#### 2. Tabelas de Dados e Matrizes
- **Desktop:** Tabela completa com todas as colunas visíveis (`Type`, `Gold`, `Regular`, `Total`), sem necessidade de paginação agressiva.
- **Tablet & Mobile:** A tabela recebe o invólucro `.table-responsive` com `overflow-x: auto;` e sombra sutil de indicação de rolagem horizontal (*scroll affordance*). Em telas menores que 480px, as linhas da tabela podem ser alternativamente convertidas em mini-cards empilhados (*Card List Pattern*).

#### 3. Adaptação dos Gráficos (DataViz)
- **Gráficos de Linha e Área:** O eixo horizontal (tempo) reduz a densidade de rótulos (ex: exibindo apenas meses alternados ou trimestres em mobile) para prevenir sobreposição de textos.
- **Gauges e Donut Charts:** Mantêm proporção mantendo diâmetro fixo ou escalando via SVG `viewBox="0 0 100 100" preserveAspectRatio="xMidYMid meet"`.

---

# Documento 07 — Implementation Guidelines (Diretrizes de Implementação)

### 7.1 Padrão de Nomenclatura e Arquitetura de Código (BEM)

Recomenda-se a adoção de uma arquitetura modular orientada a blocos, elementos e modificadores (BEM) ou utilitários semânticos:

```
/* Estrutura de Nomenclatura */
.apex-card                      /* Bloco */
.apex-card__header              /* Elemento */
.apex-card__body                /* Elemento */
.apex-card__footer              /* Elemento */
.apex-card--accent-amber        /* Modificador de aba lateral */
.apex-card--solid-highlight     /* Modificador de fundo preenchido */

.apex-kpi                       /* Bloco de métrica */
.apex-kpi__title                /* Elemento */
.apex-kpi__value                /* Elemento */
.apex-kpi__icon                 /* Elemento */
```

---

### 7.2 Snippets de Implementação Pronta (HTML & CSS)

#### Exemplo 01: KPI Card com Aba de Destaque Âmbar (Inspirado na Ref 01)

```html
<div class="apex-card apex-card--kpi apex-card--accent-amber">
  <div class="apex-kpi__header">
    <span class="apex-kpi__label">Total Quantity</span>
  </div>
  <div class="apex-kpi__content">
    <span class="apex-kpi__value">15K</span>
    <div class="apex-kpi__icon-container">
      <svg class="apex-icon" width="36" height="36" viewBox="0 0 24 24" fill="none" stroke="currentColor">
        <path d="M21 16V8a2 2 0 0 0-1-1.73l-7-4a2 2 0 0 0-2 0l-7 4A2 2 0 0 0 3 8v8a2 2 0 0 0 1 1.73l7 4a2 2 0 0 0 2 0l7-4A2 2 0 0 0 21 16z"></path>
        <polyline points="3.27 6.96 12 12.01 20.73 6.96"></polyline>
        <line x1="12" y1="22.08" x2="12" y2="12"></line>
      </svg>
    </div>
  </div>
  <div class="apex-kpi__footer">
    <span class="apex-badge apex-badge--success">+12.5%</span>
    <span class="apex-text-muted">vs. mês anterior</span>
  </div>
</div>
```

```css
.apex-card--kpi {
  position: relative;
  background-color: var(--color-surface-card);
  border: 1px solid var(--color-border-default);
  border-radius: var(--radius-lg);
  padding: var(--space-2-5);
  box-shadow: var(--shadow-1);
  display: flex;
  flex-direction: column;
  gap: var(--space-1-5);
  overflow: hidden;
  transition: transform 0.2s ease, box-shadow 0.2s ease;
}

.apex-card--kpi:hover {
  transform: translateY(-2px);
  box-shadow: var(--shadow-2);
}

/* Accent Tab Decorativa inspirada na Ref 01 */
.apex-card--accent-amber::before {
  content: "";
  position: absolute;
  top: 0;
  left: 0;
  width: 6px;
  height: 100%;
  background-color: var(--color-accent-amber);
  border-top-left-radius: var(--radius-lg);
  border-bottom-left-radius: var(--radius-lg);
}

.apex-kpi__label {
  font-size: var(--font-size-body-sm);
  font-weight: 600;
  color: var(--color-text-secondary);
  text-transform: uppercase;
  letter-spacing: 0.04em;
}

.apex-kpi__content {
  display: flex;
  align-items: center;
  justify-content: space-between;
}

.apex-kpi__value {
  font-size: var(--font-size-display-md);
  font-weight: 700;
  color: var(--color-brand-primary);
  font-feature-settings: "tnum";
}

.apex-kpi__icon-container {
  display: flex;
  align-items: center;
  justify-content: center;
  width: 48px;
  height: 48px;
  border-radius: var(--radius-md);
  background-color: var(--color-surface-muted);
  color: var(--color-brand-primary);
}
```

---

#### Exemplo 02: Widget Sólido de Utilidade (Relógio / Clima - Inspirado na Ref 02)

```html
<div class="apex-card-widget apex-card-widget--amber">
  <div class="apex-card-widget__time">13:00</div>
  <div class="apex-card-widget__date">FRIDAY, 17 SEPTEMBER</div>
</div>
```

```css
.apex-card-widget--amber {
  background-color: var(--color-accent-amber);
  color: var(--color-brand-secondary);
  border-radius: var(--radius-lg);
  padding: var(--space-2-5);
  display: flex;
  flex-direction: column;
  justify-content: center;
  align-items: center;
  text-align: center;
  box-shadow: var(--shadow-1);
}

.apex-card-widget__time {
  font-size: var(--font-size-display-lg);
  font-weight: 700;
  line-height: 1.1;
  letter-spacing: -0.02em;
}

.apex-card-widget__date {
  font-size: var(--font-size-body-sm);
  font-weight: 600;
  letter-spacing: 0.08em;
  margin-top: var(--space-1);
  opacity: 0.85;
}
```

---

### 7.3 Acessibilidade e Inclusão (Diretrizes WCAG 2.1 Nível AA)

1. **Relação de Contraste:**
   - Todos os textos principais (`--color-text-primary`) atingem contraste mínimo de **14:1** contra o fundo de card branco.
   - Textos secundários e rótulos de eixos de gráficos atingem o patamar mínimo de **4.5:1**.
2. **Navegação por Teclado e Foco Visível:**
   - Nenhum elemento interativo pode ter a propriedade `outline: none;` sem a declaração de um estilo substituto explícito (`:focus-visible`).
   - Todos os dropdowns e filtros da sidebar devem suportar navegação via teclas `Tab`, `ArrowDown`, `ArrowUp`, `Enter` e `Escape`.
3. **Não dependência exclusiva de cor em DataViz:**
   - Cada fatia de gráfico ou barra não deve depender unicamente da cor para identificação: legendas diretas, padrões visuais ou labels numéricos explícitos devem acompanhar os dados (como visto nos marcadores numéricos do gráfico de linhas da Ref 01).
4. **Área de Toque Mínima (Touch Targets):**
   - Todos os botões, links de menu e acionadores de filtro devem ter uma área mínima de clique de **44 × 44 pixels** em ambientes tablet e mobile.

---

### 7.4 Checklist para Designers e Desenvolvedores

Antes de publicar qualquer nova tela administrativa no ecossistema:

- [ ] Todos os títulos e números utilizam fontes com suporte a `tabular-nums` (`font-feature-settings: "tnum"`).
- [ ] O espaçamento entre os cards segue rigorosamente o grid de 24px (`var(--space-6)`).
- [ ] Os cards brancos utilizam `--shadow-1` em repouso e `--shadow-2` no estado hover.
- [ ] Nenhum componente possui raio de curvatura fora da escala padronizada (`6px`, `10px`, `14px`, `9999px`).
- [ ] Gráficos utilizam as séries padronizadas da paleta categórica de DataViz (`--dataviz-series-1` até `6`).
- [ ] Todas as tabelas possuem tratamento para scroll horizontal em telas inferiores a 1024px.
- [ ] A sidebar suporta retração ergonômica sem quebra de rótulos textuais.

---
*Fim da Especificação do Design System — Apex Admin DS.*
