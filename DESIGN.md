# PulseDark Design System — Engenharia Reversa e Especificação Técnica

> **Classificação:** Documentação Oficial de Engenharia Reversa & Design System  
> **Papel:** Staff Product Designer, Especialista em UX/UI, Design Systems e Arquitetura SaaS/Enterprise  
> **Fontes Visuais Analisadas:**
> 1. *Referência 1 (Dashboard de Compras):* Dashboard Dark High-Contrast/Cyberpunk BI com painel Hero em gradiente esmeralda, KPIs com ícones circulares neon e dual-encoding (Verde/Vermelho).
> 2. *Referência 2 (Análise de Delivery):* Dashboard Dark Slate Cockpit com borda externa neon cyan, navegação segmented pill (Overview/Análises), trilho lateral de filtros e matriz 2x5 de KPIs.
>
> **Convenção de Precisão Documental:**  
> - `[Observado]`: Propriedade, componente, cor ou dimensão diretamente identificada e extraída dos screenshots.  
> - `[Inferência Fundamentada]`: Decisão arquitetural, regra de proporção, estado de componente ou token CSS extrapolado com base em boas práticas de design systems enterprise e consistência com os elementos observados.

---

## Sumário Executivo & Decisões Estruturais (Design Decisions)

### Por que unificar as duas referências visuais?
As interfaces fornecidas representam dois padrões complementares de dashboards executivos analíticos em modo escuro:
- A **Referência 1 (Compras)** destaca-se pelo uso de superfícies escuras com iluminação dramática, KPIs de alta expressividade com ícones semânticos, destaque para painel de impacto ("Hero Panel" em gradiente verde esmeralda com sparkline integrada) e visualização comparativa (Custo Padrão vs. Custo Real).
- A **Referência 2 (Delivery)** destaca-se pelo rigor métrico: estrutura de tela tipo cockpit fechado com moldura externa neon cyan, painel lateral dedicado para filtros temporais e categóricos, navegação por abas estilo *Segmented Pill* e uma matriz densa de 10 KPI cards combinada com gráficos de distribuição monocromáticos.

O **PulseDark Design System** consolida ambos os universos em uma fundação única e escalável:
1. **Base Neutra Escura Unificada (Obsidian/Slate):** Elimina o tom avermelhado do fundo da Ref. 1 em favor de uma escala cinza-azulado/grafite profunda (`#0B0E14` a `#1B2028`), garantindo contraste neutro que não distorce a leitura de gráficos de nenhuma cor.
2. **Sistema Multi-Acento Semântico:** 
   - *Primary Accent:* **Electric Cyan (`#00D2FF`)** — Usado para navegação ativa, foco, bordas principais e gráficos de frequência/volume (origem: Ref. 2).
   - *Success/Hero Accent:* **Neon Emerald (`#00FF66` / `#0A5E2E`)** — Usado para savings, metas superadas, painéis heroicos e ícones de compra/entrega (origem: Ref. 1).
   - *Danger/Variance Accent:* **Vibrant Coral/Crimson (`#FF3B30` / `#E53E3E`)** — Usado para atrasos, custos sem contrato e divergências (origem: Ref. 1).
3. **Padrão Dual de Filtros:** Suporte a filtros rápidos no Header (Ref. 1) e filtro estendido via Sidebar/Rail lateral esquerdo (Ref. 2).

---

## 1. Identidade Visual e Fundamentos (Design Tokens)

### 1.1 Paleta de Cores

```
+---------------------------------------------------------------------------------------+
| Nível / Papel           | Token CSS                    | HEX       | RGB             | Origem / Aplicação        |
+---------------------------------------------------------------------------------------+
| Canvas Background       | --color-bg-canvas            | #0B0E14   | rgb(11, 14, 20) | Base da viewport          |
| Shell Container         | --color-bg-shell             | #10141D   | rgb(16, 20, 29) | Container moldurado       |
| Surface Card Base       | --color-surface-base         | #161B24   | rgb(22, 27, 36) | Cards de métricas/gráficos|
| Surface Card Elevated   | --color-surface-elevated     | #1E2532   | rgb(30, 37, 50) | Hover, dropdowns, inputs  |
| Surface Hero Emerald    | --color-surface-hero-from    | #0A5E2E   | rgb(10, 94, 46) | Topo do Hero Card (Ref.1) |
| Surface Hero Emerald End| --color-surface-hero-to      | #06391B   | rgb(6, 57, 27)  | Fundo do Hero Card (Ref.1)|
|                         |                              |           |                 |                           |
| Border Subtly Dark      | --color-border-subtle        | #263040   | rgb(38, 48, 64) | Divisores e inputs        |
| Border Cockpit Shell    | --color-border-shell         | #00D2FF   | rgb(0, 210, 255)| Moldura externa cyan      |
|                         |                              |           |                 |                           |
| Accent Primary (Cyan)   | --color-primary-500          | #00D2FF   | rgb(0, 210, 255)| Tabs ativas, barras cyan  |
| Accent Primary Hover    | --color-primary-400          | #38DDF8   | rgb(56, 221, 248| Estado hover interativo   |
| Accent Primary Glow     | --color-primary-glow         | rgba(0,210,255,0.25)        | Efeito neon / focus ring  |
|                         |                              |           |                 |                           |
| Semantic Success (Neon) | --color-semantic-success     | #00FF66   | rgb(0, 255, 102)| Ícones, savings, positivo |
| Semantic Success Dark   | --color-semantic-success-dim | #0D7A3E   | rgb(13, 122, 62)| Gráficos e contraste      |
| Semantic Danger (Coral) | --color-semantic-danger      | #FF3838   | rgb(255, 56, 56)| Atrasos, sem contrato     |
| Semantic Warning        | --color-semantic-warning     | #FFB800   | rgb(255, 184, 0)| Alertas moderados          |
| Semantic Info           | --color-semantic-info        | #38BDF8   | rgb(56, 189, 248| Mensagens informativas    |
|                         |                              |           |                 |                           |
| Text Primary            | --color-text-primary         | #FFFFFF   | rgb(255,255,255)| Títulos, valores de KPIs  |
| Text Secondary          | --color-text-secondary       | #94A3B8   | rgb(148,163,184)| Rótulos de métricas/eixos |
| Text Tertiary / Disabled| --color-text-tertiary        | #64748B   | rgb(100,116,139)| Placeholders e legendas dim|
+---------------------------------------------------------------------------------------+
```

### 1.2 Tipografia

- **Família Tipográfica Primária:** `Inter`, `-apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif` [Inferência Fundamentada: alta legibilidade técnica em densidade alta de dados].
- **Família Tipográfica de Apoio (Display / Números de KPI):** `"JetBrains Mono"`, `"Roboto Mono"`, `monospace` para tabular data e números alinhados.
- **Hierarquia Tipográfica:**

```css
/* Escala Tipográfica */
--font-size-xs:    0.6875rem; /* 11px - Labels de eixos, sub-legendas (Ref. 1 e 2) */
--font-size-sm:    0.75rem;   /* 12px - Labels de KPI cards e inputs */
--font-size-md:    0.875rem;  /* 14px - Itens de menu, inputs, textos corridos */
--font-size-lg:    1.000rem;  /* 16px - Títulos de cards de gráficos */
--font-size-xl:    1.250rem;  /* 20px - Título de página / Header do dashboard */
--font-size-2xl:   1.500rem;  /* 24px - Valores de KPIs padrão (Ref. 2) */
--font-size-3xl:   1.875rem;  /* 30px - Valor do Hero KPI (Savings - Ref. 1) */

/* Pesos */
--font-weight-regular: 400;   /* Eixos, dados auxiliares */
--font-weight-medium:  500;   /* Labels de inputs, botões inativos */
--font-weight-semibold:600;   /* Títulos de widgets, abas ativas */
--font-weight-bold:    700;   /* Números de KPIs, valores em destaque */

/* Altura de Linha */
--line-height-tight:   1.15;  /* Valores numéricos grandes */
--line-height-normal:  1.40;  /* Rótulos e formulários */
--line-height-relaxed: 1.60;  /* Textos de documentação/apoio */

/* Espaçamento entre letras */
--letter-spacing-tight: -0.02em; /* Títulos grandes e números */
--letter-spacing-normal: 0.00em;
--letter-spacing-wide:  0.05em;  /* Uppercase em headers pequenos */
```

### 1.3 Escala de Espaçamento e Dimensões (Spacing Tokens)

Sistema baseado na grade modular de **4px / 8px**:

```css
--spacing-2xs: 4px;   /* Gaps internos entre ícone e texto */
--spacing-xs:  8px;   /* Padding interno de inputs e botões compactos */
--spacing-sm:  12px;  /* Padding vertical de cards densos */
--spacing-md:  16px;  /* Gutter padrão entre cards e padding de containers */
--spacing-lg:  20px;  /* Margem entre blocos do dashboard */
--spacing-xl:  24px;  /* Espaçamento do container principal */
--spacing-2xl: 32px;  /* Separação de seções principais */
```

### 1.4 Formas, Bordas e Elevação (Shape & Elevation)

- **Border Radius:**
  - `radius-sm (4px)`: Caixas de seleção, caixas do gráfico waffle/pictograma [Observado na Ref. 2].
  - `radius-md (6px - 8px)`: Inputs, selects, cards de métricas padrão [Observado na Ref. 1 e 2].
  - `radius-lg (12px - 14px)`: Cards maiores de gráficos e Hero Card verde [Observado na Ref. 1].
  - `radius-xl (18px - 20px)`: Moldura externa geral (Cockpit Shell) e botões *Segmented Pills* [Observado na Ref. 2].
  - `radius-full (9999px)`: Badges, cápsulas e círculos de ícones de KPIs [Observado na Ref. 1].
- **Sombras & Efeitos de Luz (Dark Elevation):**
  - `shadow-sm`: `0 2px 4px rgba(0, 0, 0, 0.4)`
  - `shadow-md`: `0 4px 12px rgba(0, 0, 0, 0.5)`
  - `shadow-card`: `0 4px 16px -2px rgba(0, 0, 0, 0.6), inset 0 1px 0 0 rgba(255, 255, 255, 0.05)` (borda interna sutil para relevo óptico).
  - `glow-cyan`: `0 0 14px rgba(0, 210, 255, 0.35)` (usado na borda externa do cockpit e na aba ativa).
  - `glow-emerald`: `0 0 12px rgba(0, 255, 102, 0.30)` (usado nos ícones de compra/entrega da Ref. 1).

---

## 2. Arquitetura e Grid System

### 2.1 Especificações da Grid

As imagens revelam duas abordagens de composição visual:
1. **Layout Cockpit Contido (Ref. 2):** Resolução base 1440px x 900px, envolvida por uma borda arredondada (`2px solid #00D2FF`, `border-radius: 18px`).
2. **Layout Split Assimétrico (Ref. 1):** Grid 70/30, onde 70% da largura comporta os módulos operacionais e 30% à direita é reservado para o painel executivo prioritário ("Hero Panel").

```
+-------------------------------------------------------------------------------------------------------+
|  HEADER (64px)                                                                                        |
|  [Logo / Título: "Análise de Delivery / Compras"]                    [Tabs: Overview | Análise 1 | 2] |
+-------------------------------------------------------------------------------------------------------+
|  SIDEBAR FILTROS |  ÁREA PRINCIPAL DE CONTEÚDO (Grid de 12 Colunas)                                   |
|  (200px - 220px) |  +-------------------------------------------------------------------------------+ |
|                  |  | ROW 1: MATRIZ DE KPIS (Cards de 2 ou 3 colunas)                              | |
|  • Date Range    |  | [ KPI 1 ] [ KPI 2 ] [ KPI 3 ] [ KPI 4 ] [ KPI 5 ]                             | |
|  • Área Entrega  |  +-------------------------------------------------------------------------------+ |
|  • Tipo Entrega  |  | ROW 2: MATRIZ DE KPIS LINHA 2 (Opcional - Ref. 2)                             | |
|  • Segmento      |  | [ KPI 6 ] [ KPI 7 ] [ KPI 8 ] [ KPI 9 ] [ KPI 10]                            | |
|                  |  +-------------------------------------------------------------------------------+ |
|                  |  | ROW 3: VISUALIZAÇÕES ANALÍTICAS                                               | |
|                  |  | +-----------------------------------+ +-------------------------------------+ | |
|                  |  | | Bar Chart Vertical (6 colunas)    | | Bar Chart Semanal (6 colunas)       | | |
|                  |  | +-----------------------------------+ +-------------------------------------+ | |
|                  |  | ROW 4: SEGMENTAÇÃO E DEMOGRAFIA                                               | |
|                  |  | +-----------------+ +-----------------------+ +-----------------------------+ | |
|                  |  | | Donut (4 cols)  | | Waffle Gênero (4 cols)| | Bar Horizontal (4 cols)     | | |
|                  |  | +-----------------+ +-----------------------+ +-----------------------------+ | |
+-------------------------------------------------------------------------------------------------------+
```

### 2.2 Breakpoints Responsivos

- **Desktop Extra-Wide (`>= 1600px`):** Layout total de 12 colunas com gutters de 20px. Sidebar fixa em 240px. Visualização completa de matriz de 10 KPIs em 2 linhas de 5 cards.
- **Desktop Standard (`1280px - 1599px`):** Resolução nativa das referências. Gutters de 16px. Sidebar de 200px. Matriz de KPIs ajustada para 5 colunas fluidas (`minmax(180px, 1fr)`).
- **Notebook / Laptop Compacto (`1024px - 1279px`):** Sidebar recolhível em *Drawer* ou *Top Filter Bar*. KPIs reorganizam-se em 4 colunas (linha 1: 4 cards, linha 2: 4 cards, linha 3: 2 cards expandidos).
- **Tablet (`768px - 1023px`):** Gráficos que dividiam linha (6 colunas) passam a ocupar 12 colunas (empilhados). KPIs em 2 colunas.
- **Mobile (`< 768px`):** Grid de coluna única (`1fr`). Sidebar converte-se em Bottom Sheet / Modal de filtros. KPIs em carousel horizontal ou cartões empilhados.

---

## 3. Estrutura de Navegação e Menus

### 3.1 Sidebar / Rail de Filtros Lateral (Extraído da Ref. 2)
- **Posição:** Fixa à esquerda ou acoplada ao conteúdo interno.
- **Largura Estimada:** 190px a 220px [Observado: proporcionalmente ~15% da largura total da tela na Ref. 2].
- **Composição dos Controles:**
  - **Header do Filtro:** Label superior em cinza (`#94A3B8`, 11px, weight 500).
  - **Date Inputs (De / Até):** Dois campos compactos com ícone de calendário à direita (`height: 32px`, `background: #1B2028`, `border: 1px solid #2F3846`, `border-radius: 6px`).
  - **Filtros Categóricos (Dropdowns):**
    - "Área de Entrega" -> Exibe seleção ("Todos") com chevron para baixo.
    - "Tipo de Entrega" -> Exibe seleção ("Todos").
    - "Segmento" -> Exibe seleção ("Todos").

### 3.2 Header / Topbar
- **Altura Estimada:** 56px a 64px.
- **Estrutura (Dois Padrões Suportados):**
  - **Padrão Cockpit Delivery (Ref. 2):**
    - Alinhamento à Esquerda: Título da Página ("Análise de Delivery") em H1 (`font-size: 20px`, `font-weight: 600`, `color: #FFFFFF`).
    - Alinhamento à Direita: Grupo de Abas Segmentadas (*Segmented Pills*).
  - **Padrão Command Center Compras (Ref. 1):**
    - Alinhamento à Esquerda: Logo corporativo com tipografia tecnológica e Título ("DASHBOARD DE COMPRAS").
    - Alinhamento à Direita: Filtros rápidos horizontais em linha (Ano, Comprador, TemContrato) com labels superiores.

### 3.3 Navegação por Abas (Segmented Pill Tabs - Ref. 2)
Componente de alta relevância extraído da Ref. 2:
- **Container:** Fundo transparente ou cápsula sutil escura (`#1B2028`), `border-radius: 20px`, `padding: 4px`, gap de 8px entre opções.
- **Item Ativo ("Overview"):** Fundo sólido Electric Cyan (`#00D2FF`), texto em alto contraste (Branco ou Azul Profundo `#0B0E14`, `font-weight: 600`), cantos totalmente arredondados (`border-radius: 16px`), `padding: 6px 18px`.
- **Item Inativo ("Análise 1", "Análise 2"):** Fundo cinza escuro neutro (`#374151`), texto em cinza claro (`#E2E8F0`), `padding: 6px 18px`, transição suave no hover.

---

## 4. Componentes da Interface (UI Component Library)

### 4.1 Matriz de Componentes e Estados (Component States Matrix)

```
+--------------------------------------------------------------------------------------------------------------------------+
| Componente       | Default               | Hover                 | Active / Focused      | Disabled        | Loading     |
+--------------------------------------------------------------------------------------------------------------------------+
| Pill Tab Inativo | bg: #374151; txt: #FFF| bg: #4B5563; txt: #FFF| bg: #00D2FF; txt: #000| opac: 0.4; cur: -| Skeleton bar|
| Pill Tab Ativo   | bg: #00D2FF; txt: #000| bg: #38DDF8; txt: #000| box-shadow: neon glow | -               | Skeleton bar|
| Dropdown Select  | bg: #1B2028; bd: #2F38| bg: #222934; bd: #404E| bd: #00D2FF; glow cyan| opac: 0.5       | Shimmer box |
| Date Input       | bg: #1B2028; bd: #2F38| bg: #222934; bd: #404E| bd: #00D2FF; glow cyan| opac: 0.5       | Shimmer box |
| KPI Card Base    | bg: #161B24; bd: #2630| bg: #1B222E; y: -2px  | scale: 0.99           | -               | Pulse loader|
| Hero Card (Verde)| gradiente esmeralda   | brilho radial sutil   | -                     | -               | Pulse loader|
| Barra de Gráfico | fill: #00D2FF; 100%   | fill: #38DDF8; y-scale| tooltip ativo         | opac: 0.25      | Zero height |
+--------------------------------------------------------------------------------------------------------------------------+
```

### 4.2 Catálogo Detalhado de Componentes

#### A. KPI Card Padrão (Minimal Metric Card - Ref. 2)
- **Análise Visual [Observado]:** Card retangular compacto, sem ícone, priorizando valor numérico e label explicativo.
- **Dimensões Estimadas [Pixel-Level]:** Largura: 160px - 220px (flexível via grid); Altura: 76px - 84px; Padding: `12px 16px`.
- **Composição Visual:**
  - Valor Numérico: `font-size: 20px - 22px`, `font-weight: 700`, cor branca (`#FFFFFF`), centralizado ou alinhado à esquerda.
  - Rótulo Semântico: `font-size: 11px - 12px`, `font-weight: 500`, cor secundária (`#94A3B8`), margem superior de 4px.
- **Superfície:** `background-color: #161B24`, `border-radius: 8px`, `border: 1px solid rgba(255, 255, 255, 0.04)`.

#### B. KPI Card com Ícone Circulado Neon (Ref. 1)
- **Análise Visual [Observado]:** Utilizado para métricas operacionais com ícones vetoriais com glow verde neon.
- **Dimensões Estimadas:** Largura: 180px - 240px; Altura: 88px; Padding: `14px 18px`.
- **Composição:**
  - Lado Esquerdo: Badge circular vazado com ícone vazado em neon green (`#00FF66`). Diâmetro: 40px; Borda: 1.5px sólida neon com glow sutil.
  - Lado Direito: Stack vertical contendo o valor grande (`24px`, bold `#FFF`) e label (`12px`, `#94A3B8`).

#### C. Hero KPI Container com Visualização Integrada (Ref. 1 - "Savings")
- **Análise Visual [Observado]:** Painel dominante ocupando toda a altura direita da aplicação.
- **Fundo:** Gradiente linear vertical contínuo de verde esmeralda fechado para verde floresta profundo (`linear-gradient(180deg, #0A5E2E 0%, #06391B 100%)`).
- **Header do Hero:**
  - Valor Principal: "Q$ 18.602.723,20" em H1 (`26px - 30px`, bold, `#FFFFFF`).
  - Indicador de Percentual: "6,2%" alinhado à direita superior.
  - Sub-label: "Savings" em caixa alta/baixa.
- **Gráficos Integrados no Hero Card:**
  - Sparkline / Linha de Área preenchida no terço superior (indicando evolução e pico crítico).
  - Barras horizontais de Savings por Fornecedor (com barra de progresso verde fluorescente no topo).
  - Barras horizontais de Savings por Matéria-Prima (barras brancas com valores alinhados à direita).
- **Border Radius:** `14px`, com bordas suaves e sem linhas duras de divisão interna.

#### D. Controles de Formulário e Filtros
- **Select Dropdown (Ano / Comprador / Área):**
  - Altura: 32px a 36px.
  - Tipografia do Valor: 12px, cor `#F1F5F9`.
  - Ícone de Chevron: Vetor SVG de 12px, cor `#94A3B8`, alinhado à direita com padding de 8px.
  - Borda: `1px solid #2F3846`; Raio: `6px`.
- **Date Range Input:**
  - Display em formato `DD/MM/AAAA` com ícone de calendário de 14px posicionado à direita.

---

## 5. Dashboard e Visualização de Dados (Data Visualization System)

### 5.1 Tipologia de Gráficos e Regras de Renderização

#### 1. Gráficos de Barras Verticais (Vertical Bar Charts - Ref. 2)
- **Casos de Uso:** Distribuição por Faixa Etária ("Clientes por Faixa Etária") e Volume Semanal ("Total Pedidos por Dia da Semana").
- **Especificações Visuais [Observado]:**
  - Cor das Barras: `Solid Electric Cyan (#00D2FF)`.
  - Data Labels: Valores numéricos estampados no topo ou internamente na barra (`font-size: 11px`, bold branco `#FFF` ou cyan claro).
  - Rótulos dos Eixos X: Exibição dupla categorizada (ex: `18 - 20 | 6%`, `Dom`, `Seg`, `Ter`) em cinza (`#94A3B8`, 11px).
  - Linhas de Grade (Gridlines): Ocultas ou extremamente sutis (`rgba(255, 255, 255, 0.04)`), valorizando a limpeza da informação.

#### 2. Gráficos de Barras Horizontais (Horizontal Bar Charts - Ref. 1 e 2)
- **Casos de Uso:** Rankings por Segmento ("Fast Food, Pizzaria, Churrascaria...") e Ranking de Fornecedores / Matérias-Primas.
- **Especificações Visuais [Observado]:**
  - Rótulo da Categoria: Alinhado à esquerda do gráfico ou acima de cada barra.
  - Barra Preenchida: Altura de 16px - 20px, cantos levemente arredondados (`radius: 3px`).
  - Valor no Fim da Barra: Estampado na extremidade direita (`6,0 Mil`, `Q$ 15,1 Mi`).
  - Cor das Barras:
    - No tema Delivery: `#00D2FF` sobre fundo cinza escuro.
    - No tema Savings Hero: `#FFFFFF` ou `#E2E8F0` sobre o fundo verde gradiente.

#### 3. Gráficos de Rosca e Pizza (Donut / Pie Charts - Ref. 1 e 2)
- **Casos de Uso:** Proporção Contratual ("Custo Real Fornecedor: Com Contrato vs Sem Contrato") e Tipo de Dia ("Fim de Semana vs Dia de Semana").
- **Especificações Visuais [Observado]:**
  - Donut com Espessura Generosa (Ring Width: ~28% do raio externo).
  - Semântica de Cores:
    - *Ref. 1 (Contratos):* Verde Neon (`#00FF66` - 78,12%) vs Vermelho Coral (`#FF3838` - 21,88%).
    - *Ref. 2 (Dia):* Electric Cyan (`#00D2FF` - 69,96%) vs Menta/Teal (`#00FFA3` - 30,04%).
  - Legendas: Pontos circulares de 8px seguidos do nome da série e percentual.

#### 4. Gráfico Waffle / Pictograma de Proporção Demográfica (Ref. 2)
- **Casos de Uso:** "Clientes por Gênero" (Masculino 52,38%, Feminino 35,12%, Não Informado 12,50%).
- **Especificações Visuais [Observado]:**
  - Matriz linear de 10 blocos quadrados vazados (`width: 14px`, `height: 14px`, `border: 1.5px solid #00D2FF`, `border-radius: 2px`).
  - Representação decimal aproximada: Blocos preenchidos integralmente ou com opacidade proporcional para comunicar parcelas de 10%.
  - Rótulo superior: Nome do Gênero e percentual exato em tipografia branca nítida.

#### 5. Gráfico de Área Escalonada / Step Area & Linha Mista (Ref. 1)
- **Casos de Uso:** "Custo Padrão e Custo Real por Ano e Mês".
- **Especificações Visuais [Observado]:**
  - Duas séries temporais (Janeiro a Novembro).
  - Série de Custo Real: Linha com preenchimento em tom âmbar/marrom escuro translúcido com pontos de dados vermelhos.
  - Série de Custo Padrão: Degrau com borda verde neon contornando os limites de tolerância.
  - Eixo Y com marcadores de escala monetária resumida (`Q$ 20 Mi`, `Q$ 40 Mi`, `Q$ 60 Mi`).

---

## 6. Responsividade e Comportamento Adaptativo

### 6.1 Regras de Transformação do Layout

```
+--------------------------------------------------------------------------------------------+
| Dispositivo   | Largura Viewport | Sidebar / Filtros   | KPIs Grid         | Gráficos      |
+--------------------------------------------------------------------------------------------+
| Extra Wide    | >= 1600px        | Fixa (240px)        | 5 cols x 2 linhas | 2 ou 3 por row|
| Desktop Std   | 1280px - 1599px  | Fixa (200px)        | 5 cols fluidas    | 2 por row     |
| Laptop        | 1024px - 1279px  | Top Bar ou Colapsada| 4 cols (wrap)     | 2 por row     |
| Tablet        | 768px - 1023px   | Off-canvas Drawer   | 2 cols (wrap)     | 1 col (stack) |
| Mobile        | < 768px          | Bottom Sheet Modal  | 1 col / Scroll H. | 1 col (stack) |
+--------------------------------------------------------------------------------------------+
```

### 6.2 Comportamento Específico de Gráficos e Tabelas
1. **Gráficos de Barras com Eixo Temporal / Categorias Numerosas:**
   - Em telas `< 1024px`, o eixo horizontal ativa *scroll* horizontal suave com indicação visual de continuidade (*fade gradient* nas bordas).
2. **Hero Card Lateral (Ref. 1):**
   - Em Desktop (`>= 1280px`), posiciona-se como coluna direita fixa (30% de largura).
   - Em resolução inferior (`< 1280px`), o Hero Card move-se para o topo do conteúdo principal, assumindo largura total (100%) antes dos gráficos secundários.

---

## 7. Organização dos Design Tokens em Código CSS

O bloco abaixo consolida a totalidade dos tokens semânticos e primitivos, pronto para ser importado diretamente no arquivo base de estilos (`tokens.css` ou `:root`):

```css
/* ==========================================================================
   PULSEDARK DESIGN SYSTEM — DESIGN TOKENS
   Arquitetura de Variáveis CSS Semânticas e Primitivas
   ========================================================================== */

:root {
  /* --- PALETA PRIMITIVA: OBSIDIAN & SLATE (Superfícies) --- */
  --neutral-950: #07090E;
  --neutral-900: #0B0E14; /* Background Canvas Base */
  --neutral-850: #10141D; /* Shell Container */
  --neutral-800: #161B24; /* Card Base Surface */
  --neutral-750: #1B2028; /* Inputs, Dropdowns & Elevated Cards */
  --neutral-700: #263040; /* Bordas Primárias e Divisores */
  --neutral-600: #374151; /* Inactive Pill Tabs & Hover */
  --neutral-500: #64748B; /* Text Tertiary & Placeholders */
  --neutral-400: #94A3B8; /* Text Secondary & Eixos */
  --neutral-200: #E2E8F0; /* Text Inactive Highlight */
  --neutral-50:  #FFFFFF; /* Text Primary & Valores Máximos */

  /* --- PALETA PRIMITIVA: ELECTRIC CYAN (Ref. 2) --- */
  --cyan-500:    #00D2FF; /* Active Tabs, Borda Shell, Barras Principais */
  --cyan-400:    #38DDF8; /* Hover States */
  --cyan-600:    #00A3C7; /* Active Pressed */
  --cyan-glow:   rgba(0, 210, 255, 0.25);

  /* --- PALETA PRIMITIVA: EMERALD / NEON GREEN (Ref. 1) --- */
  --emerald-400: #10E760;
  --emerald-500: #00FF66; /* Ícones KPI Neon & Donut Positivo */
  --emerald-800: #0A5E2E; /* Início do Gradiente Hero */
  --emerald-950: #06391B; /* Fim do Gradiente Hero */
  --emerald-glow:rgba(0, 255, 102, 0.30);

  /* --- PALETA PRIMITIVA: CORAL / DANGER (Ref. 1) --- */
  --coral-500:   #FF3838; /* Atrasos, Divergências, Sem Contrato */
  --coral-600:   #E53E3E;
  --coral-glow:  rgba(255, 56, 56, 0.25);

  /* --- TOKENS SEMÂNTICOS DE COR --- */
  --color-bg-canvas:            var(--neutral-900);
  --color-bg-shell:             var(--neutral-850);
  --color-surface-card:         var(--neutral-800);
  --color-surface-elevated:     var(--neutral-750);
  --color-surface-hover:        var(--neutral-700);
  
  --color-border-subtle:        var(--neutral-700);
  --color-border-shell:         var(--cyan-500);
  --color-border-focus:         var(--cyan-500);

  --color-text-primary:         var(--neutral-50);
  --color-text-secondary:       var(--neutral-400);
  --color-text-tertiary:        var(--neutral-500);

  --color-accent-primary:       var(--cyan-500);
  --color-accent-success:       var(--emerald-500);
  --color-accent-danger:        var(--coral-500);

  /* --- TOKENS DE ESPAÇAMENTO --- */
  --space-2xs: 4px;
  --space-xs:  8px;
  --space-sm:  12px;
  --space-md:  16px;
  --space-lg:  20px;
  --space-xl:  24px;
  --space-2xl: 32px;

  /* --- TOKENS DE RAIO DE BORDA (RADIUS) --- */
  --radius-xs:   2px;
  --radius-sm:   4px;
  --radius-md:   6px;
  --radius-lg:   8px;
  --radius-xl:   14px;
  --radius-2xl:  18px;
  --radius-pill: 9999px;

  /* --- SOMBRAS E EFEITOS DE PROFUNDIDADE --- */
  --shadow-card:       0 4px 16px -2px rgba(0, 0, 0, 0.65);
  --shadow-elevated:   0 8px 24px -4px rgba(0, 0, 0, 0.80);
  --glow-cyan-border:  0 0 16px var(--cyan-glow);
  --glow-neon-icon:    0 0 12px var(--emerald-glow);

  /* --- TIPOGRAFIA --- */
  --font-family-sans: "Inter", -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
  --font-family-mono: "JetBrains Mono", "SF Mono", Menlo, Consolas, monospace;

  --text-h1-size:   1.375rem; /* 22px */
  --text-h1-weight: 700;
  --text-h2-size:   1.125rem; /* 18px */
  --text-h2-weight: 600;
  --text-kpi-size:  1.500rem; /* 24px */
  --text-kpi-weight:700;
  --text-body-size: 0.875rem; /* 14px */
  --text-aux-size:  0.6875rem;/* 11px */

  /* --- TRANSIÇÕES --- */
  --transition-fast: 150ms cubic-bezier(0.4, 0, 0.2, 1);
  --transition-norm: 250ms cubic-bezier(0.4, 0, 0.2, 1);

  /* --- Z-INDEX LAYER STACK --- */
  --z-base:       1;
  --z-sticky:     50;
  --z-dropdown:   100;
  --z-modal:      500;
  --z-tooltip:    1000;
}
```

---

## 8. Guidelines de UX/UI e Acessibilidade (Dark Mode & Enterprise)

### 8.1 Acessibilidade e Contraste WCAG em Modo Escuro
- **Contraste de Texto:** O texto primário em `#FFFFFF` sobre as superfícies de cards `#161B24` atinge uma taxa de contraste superior a **14.8:1**, ultrapassando folgadamente o nível **WCAG AAA** (mínimo 7:1).
- **Legibilidade de Rótulos Secundários:** O tom de cinza selecionado (`#94A3B8`) sobre o fundo de card atinge **5.8:1**, em total conformidade com o nível **WCAG AA** para textos de qualquer tamanho.
- **Prevenção de Fadiga Visual (Halation Effect):**
  - Nunca utilize fundos 100% pretos puros (`#000000`) em conjunto com áreas maciças de texto branco 100%. A base grafite adotada (`#0B0E14`) ameniza o efeito de *halation* (vibração de contorno em pessoas com astigmatismo).
  - Luzes de neon (como a borda cyan e o brilho dos ícones) devem ser renderizadas através de propriedades de contorno (*outline*) ou opacidades calibradas (`alpha <= 0.35`), jamais em áreas maciças que concorram visualmente com os números dos dados.

### 8.2 Densidade de Dados vs. Carga Cognitiva
1. **Regra de Agrupamento Semântico:** Indicadores de volume e valores monetários devem ser visualmente agrupados. Na Ref. 2, observa-se com clareza: linha 1 dedicada a quantidades absolutas (Restaurantes, Entregadores, Pedidos, Clientes, Valor Total) e linha 2 dedicada a decomposição de tarifas (Taxa Entrega, Serviço, Gorjeta, Reembolso).
2. **Formatação Padronizada de Números Grandes:**
   - Valores na casa dos milhões devem utilizar abreviações padronizadas e sem ambiguidades (`Mi` ou `M`, ex: `R$ 6,0 Mil`, `Q$ 18,6 Mi`).
   - Símbolos de moeda devem manter alinhamento consistente, preferencialmente precedendo o valor com espaço simples não-quebrável (`Q$ 282 Mi`, `R$ 687.412,65`).

---

## 9. Arquitetura Modular do Dashboard Administrativo

O modelo abaixo apresenta a estrutura HTML/CSS canônica replicável para novos módulos administrativos desenvolvidos sob o **PulseDark Design System**:

```html
<!-- Estrutura Canônica de Módulo PulseDark -->
<div class="cockpit-shell">
  <!-- Topbar / Header -->
  <header class="dashboard-header">
    <div class="header-branding">
      <h1 class="header-title">Análise de Performance Operacional</h1>
    </div>
    <nav class="segmented-pill-nav" role="tablist">
      <button class="pill-tab active" role="tab" aria-selected="true">Overview</button>
      <button class="pill-tab" role="tab" aria-selected="false">Detalhamento</button>
      <button class="pill-tab" role="tab" aria-selected="false">Auditoria</button>
    </nav>
  </header>

  <!-- Corpo Principal com Filtros + Grid de Conteúdo -->
  <div class="dashboard-body">
    <!-- Trilho de Filtros Lateral -->
    <aside class="filter-rail">
      <div class="filter-group">
        <label class="filter-label">Período</label>
        <div class="input-date-wrapper">
          <input type="text" class="input-control" value="01/01/2026" />
          <span class="icon-calendar"></span>
        </div>
      </div>
      <div class="filter-group">
        <label class="filter-label">Região / Unidade</label>
        <select class="select-control">
          <option>Todas as Regiões</option>
        </select>
      </div>
    </aside>

    <!-- Área de Conteúdo Grid 12 Colunas -->
    <main class="content-grid">
      <!-- Seção Matriz de KPIs (10 Cards em 2 Linhas) -->
      <section class="kpi-matrix-section">
        <article class="kpi-card">
          <span class="kpi-value">72.439</span>
          <span class="kpi-label">Total de Pedidos</span>
        </article>
        <!-- Demais cards de KPI... -->
      </section>

      <!-- Seção de Visualizações Analíticas -->
      <section class="charts-section">
        <article class="chart-card col-span-6">
          <h2 class="chart-title">Distribuição por Faixa Etária</h2>
          <div class="chart-canvas-container">
            <!-- Gráfico de Barras Cyan -->
          </div>
        </article>
        <article class="chart-card col-span-6">
          <h2 class="chart-title">Pedidos por Dia da Semana</h2>
          <div class="chart-canvas-container">
            <!-- Gráfico Semanal -->
          </div>
        </article>
        <article class="chart-card col-span-4">
          <h2 class="chart-title">Proporção por Período</h2>
          <!-- Donut Chart -->
        </article>
        <article class="chart-card col-span-4">
          <h2 class="chart-title">Distribuição Demográfica</h2>
          <!-- Waffle Chart de Gênero -->
        </article>
        <article class="chart-card col-span-4">
          <h2 class="chart-title">Clientes por Segmento</h2>
          <!-- Barra Horizontal -->
        </article>
      </section>
    </main>
  </div>
</div>
```

---

## 10. Especificação Detalhada em Nível de Pixel (Pixel-Level Analysis)

Esta seção compara as duas referências visuais em nível sub-pixel e detalha as proporções exatas inferidas:

| Elemento / Propriedade | Referência 1 (Compras) | Referência 2 (Delivery) | Decisão Unificada no Design System |
| :--- | :--- | :--- | :--- |
| **Borda do Cockpit Shell** | Sem borda externa unificada | Contorno Cyan Neon de 2px com raio de 18px-20px | **Adotado como container opcional `cockpit-shell`** |
| **Altura da Barra Superior** | ~52px | ~58px | **Padronizado em 60px** |
| **Padding Geral da Tela** | ~16px | ~20px | **Padronizado em 20px (`--space-lg`)** |
| **Altura dos Cards de KPI** | ~88px (com ícone circular) | ~78px (apenas texto/número) | **Suporte a variante compacta (78px) e expandida (88px)** |
| **Gap entre Cards** | 12px horizontal / 14px vertical | 14px horizontal / 16px vertical | **Padronizado em 16px (`--space-md`)** |
| **Espessura de Linhas de Donut** | Raio interno ~50% do total | Raio interno ~55% do total | **Padronizado em 52% (Donut Ring Moderno)** |
| **Borda de Inputs e Selects** | 1px cinza escuro translúcido | 1px sólido `#2F3846` | **Padronizado em 1px sólido `#263040`** |
| **Raio de Borda de Cards** | 10px a 12px | 8px | **Padronizado em 8px para KPIs e 12px para painéis** |

---

## 11. Diretrizes para Engenharia e Implementação Técnica

1. **Framework Agnostic:** Os tokens definidos na seção 7 podem ser utilizados nativamente com Tailwind CSS (`tailwind.config.js`), Styled Components, CSS Modules ou SASS.
2. **Bibliotecas de Visualização Recomendadas:**
   - **Apache ECharts** ou **Chart.js** configurados com as cores do token:
     - Primária: `#00D2FF`
     - Secundária: `#00FFA3` / `#00FF66`
     - Perigo/Atraso: `#FF3838`
   - Configurar o fundo dos gráficos sempre como `transparent` para herdar o background do card (`var(--color-surface-card)`).
3. **Escalabilidade:** Toda nova tela administrativa deve herdar obrigatoriamente a estrutura `cockpit-shell`, respeitando a hierarquia tipográfica e o grid de 12 colunas sem declarar valores de cor ou espaçamento *hardcoded*.
