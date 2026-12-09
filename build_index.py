import json

with open('clientes.json', 'r', encoding='utf-8') as f:
    clientes = json.load(f)

with open('pedidos.json', 'r', encoding='utf-8') as f:
    pedidos = json.load(f)

clientes_json_str = json.dumps(clientes, ensure_ascii=False)
pedidos_json_str = json.dumps(pedidos, ensure_ascii=False)

html_content = f'''<!DOCTYPE html>
<html lang="pt-BR" class="dark">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=5.0" />
  <title>PulseDark Gourmet — Resumo do Restaurante & Gestão de Clientes</title>

  <!-- Google Fonts: Inter & JetBrains Mono -->
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&family=JetBrains+Mono:wght@400;500;600;700&display=swap" rel="stylesheet" />

  <!-- Tailwind CSS v4 CDN -->
  <script src="https://cdn.jsdelivr.net/npm/@tailwindcss/browser@4"></script>

  <!-- PulseDark Design System Tokens (DESIGN.md) & High-Density Styles -->
  <style>
    :root {{
      --neutral-950: #07090E;
      --neutral-900: #0B0E14; /* Canvas Background */
      --neutral-850: #10141D; /* Shell Container */
      --neutral-800: #161B24; /* Card Base Surface */
      --neutral-750: #1B2028; /* Inputs, Dropdowns & Elevated Cards */
      --neutral-700: #263040; /* Bordas e divisores */
      --neutral-600: #374151; /* Inactive pill tabs */
      --neutral-500: #64748B; /* Text tertiary */
      --neutral-400: #94A3B8; /* Text secondary */
      --neutral-200: #E2E8F0; /* Text highlight */
      --neutral-50:  #FFFFFF; /* Text primary */

      --cyan-500: #00D2FF;
      --cyan-400: #38DDF8;
      --cyan-600: #00A3C7;
      --cyan-glow: rgba(0, 210, 255, 0.28);

      --emerald-400: #10E760;
      --emerald-500: #00FF66;
      --emerald-800: #0A5E2E;
      --emerald-950: #06391B;
      --emerald-glow: rgba(0, 255, 102, 0.32);

      --coral-500: #FF3838;
      --coral-glow: rgba(255, 56, 56, 0.28);
    }}

    body {{
      background-color: var(--neutral-900);
      color: var(--neutral-50);
      font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
      min-height: 100vh;
      overflow-x: hidden;
    }}

    .font-mono-code {{
      font-family: 'JetBrains Mono', monospace;
    }}

    /* Cockpit Shell - DESIGN.md Section 1.4 & 2.1 */
    .cockpit-shell {{
      background-color: var(--neutral-850);
      border: 2px solid var(--cyan-500);
      border-radius: 20px;
      box-shadow: 0 0 24px var(--cyan-glow), 0 20px 45px -15px rgba(0, 0, 0, 0.85);
      position: relative;
    }}

    @media (max-width: 640px) {{
      .cockpit-shell {{
        border-width: 1.5px;
        border-radius: 14px;
        box-shadow: 0 0 16px var(--cyan-glow);
      }}
    }}

    /* PulseDark Custom Cards */
    .pulse-card {{
      background-color: var(--neutral-800);
      border: 1px solid var(--neutral-700);
      border-radius: 12px;
      box-shadow: 0 4px 16px -2px rgba(0, 0, 0, 0.65), inset 0 1px 0 0 rgba(255, 255, 255, 0.05);
      transition: all 0.2s cubic-bezier(0.4, 0, 0.2, 1);
    }}
    .pulse-card:hover {{
      border-color: rgba(0, 210, 255, 0.35);
    }}

    /* Hero Emerald Card - DESIGN.md Section 4.2 C */
    .hero-emerald-card {{
      background: linear-gradient(180deg, #0A5E2E 0%, #06391B 100%);
      border: 1px solid rgba(0, 255, 102, 0.3);
      border-radius: 14px;
      box-shadow: 0 8px 24px -4px rgba(6, 57, 27, 0.7), 0 0 18px var(--emerald-glow);
    }}

    /* Segmented Pill Tabs - DESIGN.md Section 3.3 */
    .segmented-pill-container {{
      background: rgba(27, 32, 40, 0.9);
      backdrop-filter: blur(8px);
      border: 1px solid var(--neutral-700);
      border-radius: 9999px;
      padding: 4px;
      display: inline-flex;
      gap: 4px;
    }}

    .pill-tab {{
      border-radius: 9999px;
      padding: 7px 18px;
      font-size: 0.8125rem;
      font-weight: 500;
      color: var(--neutral-400);
      background: transparent;
      transition: all 0.2s ease;
      cursor: pointer;
      display: inline-flex;
      align-items: center;
      gap: 8px;
      white-space: nowrap;
    }}

    .pill-tab:hover:not(.active) {{
      color: #FFFFFF;
      background: rgba(55, 65, 81, 0.5);
    }}

    .pill-tab.active {{
      background: var(--cyan-500);
      color: #07090E;
      font-weight: 700;
      box-shadow: 0 0 14px var(--cyan-glow);
    }}

    /* High Density Inputs */
    .input-control {{
      background-color: var(--neutral-750);
      border: 1px solid var(--neutral-700);
      color: #FFFFFF;
      border-radius: 8px;
      padding: 7px 12px;
      font-size: 0.8125rem;
      transition: all 0.2s ease;
      outline: none;
      width: 100%;
    }}
    .input-control:focus {{
      border-color: var(--cyan-500);
      box-shadow: 0 0 10px var(--cyan-glow);
    }}
    .input-control::placeholder {{
      color: var(--neutral-500);
    }}

    /* Neon Icons */
    .neon-circle-icon {{
      width: 38px;
      height: 38px;
      border-radius: 9999px;
      display: flex;
      align-items: center;
      justify-content: center;
      border: 1.5px solid var(--emerald-500);
      box-shadow: 0 0 12px var(--emerald-glow);
      color: var(--emerald-500);
      background: rgba(0, 255, 102, 0.08);
      flex-shrink: 0;
    }}

    .neon-circle-cyan {{
      width: 38px;
      height: 38px;
      border-radius: 9999px;
      display: flex;
      align-items: center;
      justify-content: center;
      border: 1.5px solid var(--cyan-500);
      box-shadow: 0 0 12px var(--cyan-glow);
      color: var(--cyan-500);
      background: rgba(0, 210, 255, 0.08);
      flex-shrink: 0;
    }}

    /* Custom Scrollbar */
    ::-webkit-scrollbar {{
      width: 7px;
      height: 7px;
    }}
    ::-webkit-scrollbar-track {{
      background: var(--neutral-900);
    }}
    ::-webkit-scrollbar-thumb {{
      background: var(--neutral-700);
      border-radius: 4px;
    }}
    ::-webkit-scrollbar-thumb:hover {{
      background: var(--cyan-500);
    }}

    /* Modal Backdrop */
    .modal-backdrop {{
      background: rgba(7, 9, 14, 0.88);
      backdrop-filter: blur(8px);
    }}
  </style>
</head>
<body class="p-2 sm:p-4 lg:p-6 flex flex-col justify-start items-center">

  <!-- AVISO DE PROTOCOLO FILE:// VS LOCALHOST -->
  <div id="banner-file-protocol" class="hidden w-full max-w-[1520px] mb-2 p-2.5 rounded-xl bg-[#1B2028] border border-[#FFB800]/50 text-xs text-[#E2E8F0] flex flex-col sm:flex-row items-start sm:items-center justify-between gap-2 shadow-lg">
    <div class="flex items-center gap-2">
      <span class="text-base text-[#FFB800]">⚠️</span>
      <span>
        Você está abrindo como <strong class="text-white font-mono-code">file://</strong>. Para que o navegador grave <strong>em tempo real</strong> no arquivo <code class="text-[#00D2FF]">clientes.json</code> no seu disco:
      </span>
    </div>
    <div class="flex items-center gap-2 shrink-0">
      <a href="http://localhost:8000" target="_blank" class="px-3 py-1 bg-[#00D2FF] text-[#07090E] font-bold rounded-lg hover:bg-[#38DDF8] transition flex items-center gap-1">
        <span>Abrir http://localhost:8000</span> ↗
      </a>
      <button onclick="conectarArquivoDisco()" class="px-3 py-1 bg-[#263040] hover:bg-[#374151] text-white rounded-lg transition border border-[#64748B]/50">
        Conectar clientes.json
      </button>
    </div>
  </div>

  <!-- COCKPIT SHELL (PulseDark Shell Container) -->
  <div class="cockpit-shell w-full max-w-[1520px] flex flex-col min-h-[92vh]">

    <!-- HEADER / TOPBAR -->
    <header class="py-3 px-4 sm:px-6 border-b border-[#263040] flex flex-col md:flex-row items-center justify-between gap-3 bg-[#10141D]/95 rounded-t-[18px]">
      
      <!-- Brand & Title -->
      <div class="flex items-center gap-3 w-full md:w-auto justify-between md:justify-start">
        <div class="flex items-center gap-2.5">
          <div class="w-9 h-9 rounded-xl bg-gradient-to-br from-[#00D2FF]/20 to-[#00FF66]/20 border border-[#00D2FF]/50 flex items-center justify-center shadow-[0_0_12px_rgba(0,210,255,0.3)] shrink-0">
            <svg class="w-5 h-5 text-[#00D2FF]" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" d="M12 6V4m0 2a2 2 0 100 4m0-4a2 2 0 110 4m-6 8a2 2 0 100-4m0 4a2 2 0 110-4m0 4v2m0-6V4m6 6v10m6-2a2 2 0 100-4m0 4a2 2 0 110-4m0 4v2m0-6V4" />
            </svg>
          </div>
          <div>
            <div class="flex items-center gap-2">
              <h1 class="text-base sm:text-lg font-bold tracking-tight text-white flex items-center gap-1.5">
                PULSEDARK <span class="text-[#00D2FF] font-light">GOURMET</span>
              </h1>
              <!-- Badge de Status da Conexão com os Arquivos -->
              <span id="header-sync-status" class="text-[10px] font-mono-code px-2 py-0.5 rounded-full bg-[#161B24] border border-[#263040] text-[#94A3B8] flex items-center gap-1.5 cursor-pointer" onclick="sincronizarComServidor(true)">
                <span class="w-2 h-2 rounded-full bg-[#FFB800] animate-pulse"></span>
                <span>Verificando conexão...</span>
              </span>
            </div>
            <p class="text-[11px] text-[#94A3B8]">Painel de Controle do Restaurante</p>
          </div>
        </div>

        <!-- Botões de Ação Rápida Mobile -->
        <div class="flex md:hidden items-center gap-2">
          <button onclick="salvarParaArquivoLocal()" title="Baixar clientes.json" class="p-1.5 rounded-lg bg-[#1B2028] border border-[#263040] text-[#00FF66]">
            <svg class="w-4 h-4" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" d="M8 7H5a2 2 0 00-2 2v9a2 2 0 002 2h14a2 2 0 002-2V9a2 2 0 00-2-2h-3m-1 4l-3 3m0 0l-3-3m3 3V4"/></svg>
          </button>
        </div>
      </div>

      <!-- Segmented Pill Navigation: APENAS AS 2 TELAS DE SPEC.MD -->
      <nav class="segmented-pill-container w-full sm:w-auto justify-center" role="tablist">
        <!-- Tela 1: Resumo do Restaurante (Tela Inicial) -->
        <button id="tab-btn-resumo" onclick="switchScreen('resumo')" class="pill-tab active" role="tab">
          <svg class="w-4 h-4" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24">
            <path stroke-linecap="round" stroke-linejoin="round" d="M4 6a2 2 0 012-2h2a2 2 0 012 2v2a2 2 0 01-2 2H6a2 2 0 01-2-2V6zM14 6a2 2 0 012-2h2a2 2 0 012 2v2a2 2 0 01-2 2h-2a2 2 0 01-2-2V6zM4 16a2 2 0 012-2h2a2 2 0 012 2v2a2 2 0 01-2 2H6a2 2 0 01-2-2v-2zM14 16a2 2 0 012-2h2a2 2 0 012 2v2a2 2 0 01-2 2h-2a2 2 0 01-2-2v-2z" />
          </svg>
          <span>Resumo do Restaurante</span>
        </button>

        <!-- Tela 2: Gestão de Clientes -->
        <button id="tab-btn-clientes" onclick="switchScreen('clientes')" class="pill-tab" role="tab">
          <svg class="w-4 h-4" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24">
            <path stroke-linecap="round" stroke-linejoin="round" d="M17 20h5v-2a3 3 0 00-5.356-1.857M17 20H7m10 0v-2c0-.656-.126-1.283-.356-1.857M7 20H2v-2a3 3 0 015.356-1.857M7 20v-2c0-.656.126-1.283.356-1.857m0 0a5.002 5.002 0 019.288 0M15 7a3 3 0 11-6 0 3 3 0 016 0zm6 3a2 2 0 11-4 0 2 2 0 014 0zM7 10a2 2 0 11-4 0 2 2 0 014 0z" />
          </svg>
          <span>Gestão de Clientes</span>
          <span id="nav-badge-total-clientes" class="ml-1 text-[10px] font-mono-code px-1.5 py-0.5 rounded-full bg-[#161B24] text-white">0</span>
        </button>
      </nav>

      <!-- Desktop Quick Actions -->
      <div class="hidden md:flex items-center gap-2">
        <button onclick="conectarArquivoDisco()" title="Conectar arquivo clientes.json do computador" class="px-2.5 py-1.5 text-xs font-medium rounded-lg bg-[#1B2028] hover:bg-[#263040] border border-[#263040] text-[#00D2FF] hover:border-[#00D2FF] flex items-center gap-1.5 transition">
          <svg class="w-3.5 h-3.5" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" d="M3 7v10a2 2 0 002 2h14a2 2 0 002-2V9a2 2 0 00-2-2h-6l-2-2H5a2 2 0 00-2 2z"/></svg>
          Conectar Arquivo
        </button>

        <button onclick="salvarParaArquivoLocal()" title="Gravar/Baixar clientes.json atualizado" class="px-2.5 py-1.5 text-xs font-medium rounded-lg bg-[#1B2028] hover:bg-[#263040] border border-[#263040] text-[#00FF66] hover:border-[#00FF66] flex items-center gap-1.5 transition">
          <svg class="w-3.5 h-3.5" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" d="M8 7H5a2 2 0 00-2 2v9a2 2 0 002 2h14a2 2 0 002-2V9a2 2 0 00-2-2h-3m-1 4l-3 3m0 0l-3-3m3 3V4"/></svg>
          Gravar clientes.json
        </button>

        <button onclick="sincronizarComServidor(true)" title="Forçar recarga dos arquivos clientes.json e pedidos.json do disco" class="px-2.5 py-1.5 text-xs font-medium rounded-lg bg-[#1B2028] hover:bg-[#263040] border border-[#263040] text-[#94A3B8] hover:text-white flex items-center gap-1.5 transition">
          <svg class="w-3.5 h-3.5" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" d="M4 4v5h.582m15.356 2A8.001 8.001 0 004.582 9m0 0H9m11 11v-5h-.581m0 0a8.003 8.003 0 01-15.357-2m15.357 2H15"/></svg>
          Sync
        </button>
      </div>

    </header>

    <!-- CORPO PRINCIPAL COM CONTEÚDO DAS TELAS -->
    <main class="flex-1 p-3 sm:p-5 lg:p-7 overflow-y-auto">

      <!-- ========================================================================= -->
      <!-- TELA 1: RESUMO DO RESTAURANTE (TELA INICIAL REQUISITADA EM SPEC.MD)       -->
      <!-- ========================================================================= -->
      <section id="screen-resumo" class="space-y-5 sm:space-y-6">
        
        <!-- MATRIZ DE KPIS PRINCIPAIS (ALTA DENSIDADE, 4 CARDS) -->
        <div class="grid grid-cols-2 lg:grid-cols-4 gap-3 sm:gap-4">
          
          <!-- KPI 1: Número de Pedidos -->
          <div class="pulse-card p-3 sm:p-4 flex items-center justify-between">
            <div class="min-w-0">
              <span class="text-[11px] sm:text-xs font-medium text-[#94A3B8] block truncate">Número de Pedidos</span>
              <span id="resumo-kpi-pedidos" class="text-xl sm:text-2xl font-bold font-mono-code text-white block">0</span>
              <span class="text-[10px] text-[#00FF66] font-medium flex items-center gap-0.5 mt-0.5">
                <svg class="w-3 h-3 shrink-0" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" d="M5 10l7-7m0 0l7 7m-7-7v18"/></svg>
                Base pedidos.json
              </span>
            </div>
            <div class="neon-circle-cyan">
              <svg class="w-4 h-4 sm:w-5 sm:h-5" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24">
                <path stroke-linecap="round" stroke-linejoin="round" d="M16 11V7a4 4 0 00-8 0v4M5 9h14l1 12H4L5 9z" />
              </svg>
            </div>
          </div>

          <!-- KPI 2: Total de Clientes Cadastrados -->
          <div class="pulse-card p-3 sm:p-4 flex items-center justify-between">
            <div class="min-w-0">
              <span class="text-[11px] sm:text-xs font-medium text-[#94A3B8] block truncate">Clientes Cadastrados</span>
              <span id="resumo-kpi-clientes" class="text-xl sm:text-2xl font-bold font-mono-code text-white block">0</span>
              <span class="text-[10px] text-[#00D2FF] font-medium flex items-center gap-0.5 mt-0.5">
                <svg class="w-3 h-3 shrink-0" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" d="M5 13l4 4L19 7"/></svg>
                Base clientes.json
              </span>
            </div>
            <div class="neon-circle-icon">
              <svg class="w-4 h-4 sm:w-5 sm:h-5" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24">
                <path stroke-linecap="round" stroke-linejoin="round" d="M12 4.354a4 4 0 110 5.292M15 21H3v-1a6 6 0 0112 0v1zm0 0h6v-1a6 6 0 00-9-5.197M13 7a4 4 0 11-8 0 4 4 0 018 0z" />
              </svg>
            </div>
          </div>

          <!-- KPI 3: Ticket Médio -->
          <div class="pulse-card p-3 sm:p-4 flex items-center justify-between">
            <div class="min-w-0">
              <span class="text-[11px] sm:text-xs font-medium text-[#94A3B8] block truncate">Ticket Médio</span>
              <span id="resumo-kpi-ticket" class="text-xl sm:text-2xl font-bold font-mono-code text-[#00D2FF] block">R$ 0,00</span>
              <span class="text-[10px] text-[#94A3B8] block mt-0.5 truncate">Média por pedido</span>
            </div>
            <div class="neon-circle-cyan">
              <svg class="w-4 h-4 sm:w-5 sm:h-5" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24">
                <path stroke-linecap="round" stroke-linejoin="round" d="M12 8c-1.657 0-3 .895-3 2s1.343 2 3 2 3 .895 3 2-1.343 2-3 2m0-8c1.11 0 2.08.402 2.599 1M12 8V7m0 1v8m0 0v1m0-1c-1.11 0-2.08-.402-2.599-1M21 12a9 9 0 11-18 0 9 9 0 0118 0z" />
              </svg>
            </div>
          </div>

          <!-- KPI 4: Faturamento Total -->
          <div class="pulse-card p-3 sm:p-4 flex items-center justify-between">
            <div class="min-w-0">
              <span class="text-[11px] sm:text-xs font-medium text-[#94A3B8] block truncate">Faturamento Total</span>
              <span id="resumo-kpi-faturamento" class="text-xl sm:text-2xl font-bold font-mono-code text-[#00FF66] block">R$ 0,00</span>
              <span id="resumo-kpi-itens-vendidos" class="text-[10px] text-[#94A3B8] block mt-0.5 truncate">0 itens vendidos</span>
            </div>
            <div class="neon-circle-icon">
              <svg class="w-4 h-4 sm:w-5 sm:h-5" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24">
                <path stroke-linecap="round" stroke-linejoin="round" d="M9 19v-6a2 2 0 00-2-2H5a2 2 0 00-2 2v6a2 2 0 002 2h2a2 2 0 002-2zm0 0V9a2 2 0 012-2h2a2 2 0 012 2v10m-6 0a2 2 0 002 2h2a2 2 0 002-2m0 0V5a2 2 0 012-2h2a2 2 0 012 2v14a2 2 0 01-2 2h-2a2 2 0 01-2-2z" />
              </svg>
            </div>
          </div>

        </div>

        <!-- SEÇÃO CENTRAL: HERO CARD + DISTRIBUIÇÃO MODALIDADES + UNIDADES -->
        <div class="grid grid-cols-1 lg:grid-cols-12 gap-4 sm:gap-5">
          
          <!-- Hero Card: Performance Financeira & Executiva -->
          <div class="hero-emerald-card lg:col-span-4 p-4 sm:p-5 flex flex-col justify-between text-white relative overflow-hidden">
            <div>
              <div class="flex items-center justify-between mb-3">
                <span class="text-[10px] font-bold tracking-wider uppercase text-emerald-300 bg-black/30 px-2 py-0.5 rounded">
                  Relatório Executivo
                </span>
                <span id="hero-pedidos-count-badge" class="px-2 py-0.5 rounded-full text-xs font-bold font-mono-code bg-[#00FF66] text-[#06391B]">
                  160 Pedidos
                </span>
              </div>
              <h3 class="text-sm font-semibold text-emerald-100">Desempenho Geral de Vendas</h3>
              <div class="mt-2">
                <span id="hero-faturamento-destaque" class="text-2xl sm:text-3xl font-extrabold font-mono-code text-white block">R$ 13.455,70</span>
                <p class="text-xs text-emerald-200/90 mt-1 leading-relaxed">
                  Consolidado das 4 unidades em operação (Barra da Tijuca, Tijuca, Copacabana e Centro).
                </p>
              </div>
            </div>

            <div class="mt-4 pt-3 border-t border-emerald-400/25 space-y-2 text-xs">
              <div class="flex justify-between text-emerald-200">
                <span>Taxa de Atendimento / Serviço:</span>
                <span id="hero-total-taxas" class="font-mono-code font-bold text-white">R$ 0,00</span>
              </div>
              <div class="flex justify-between text-emerald-200">
                <span>Média de Itens por Pedido:</span>
                <span id="hero-media-itens" class="font-mono-code font-bold text-white">0 un</span>
              </div>
              <div class="pt-2 flex justify-between items-center">
                <span class="text-[11px] text-emerald-300">Status Operacional</span>
                <span class="inline-flex items-center gap-1 text-[11px] font-bold text-[#00FF66]">
                  <span class="w-2 h-2 rounded-full bg-[#00FF66] animate-pulse"></span>
                  ATIVO
                </span>
              </div>
            </div>
          </div>

          <!-- Card: Modalidade de Atendimento -->
          <div class="pulse-card lg:col-span-4 p-4 sm:p-5 flex flex-col justify-between">
            <div>
              <div class="flex items-center justify-between mb-3">
                <h3 class="text-xs sm:text-sm font-semibold text-white flex items-center gap-2">
                  <span class="w-2 h-2 rounded-full bg-[#00D2FF]"></span>
                  Tipo de Atendimento
                </h3>
                <span class="text-[11px] text-[#94A3B8]">Mesa / Delivery / Balcão</span>
              </div>

              <!-- Barras de Tipos -->
              <div id="modalidades-bars-container" class="space-y-3 mt-3">
                <!-- Gerado dinamicamente via JS -->
              </div>
            </div>

            <div class="pt-3 border-t border-[#263040] text-[11px] text-[#94A3B8] flex justify-between items-center mt-3">
              <span>Canais operando normalmente</span>
              <span class="text-[#00D2FF] font-mono-code font-bold">100% integrados</span>
            </div>
          </div>

          <!-- Card: Desempenho por Unidade -->
          <div class="pulse-card lg:col-span-4 p-4 sm:p-5 flex flex-col justify-between">
            <div>
              <div class="flex items-center justify-between mb-3">
                <h3 class="text-xs sm:text-sm font-semibold text-white flex items-center gap-2">
                  <span class="w-2 h-2 rounded-full bg-[#00FF66]"></span>
                  Vendas por Unidade
                </h3>
                <span class="text-[11px] text-[#94A3B8]">Volume de Pedidos</span>
              </div>

              <!-- Barras de Unidades -->
              <div id="unidades-bars-container" class="space-y-2.5 mt-2">
                <!-- Gerado dinamicamente via JS -->
              </div>
            </div>

            <div class="pt-3 border-t border-[#263040] text-[11px] text-[#94A3B8] flex justify-between items-center mt-3">
              <span>Unidades Ativas</span>
              <span id="resumo-total-unidades-count" class="text-[#00FF66] font-mono-code font-bold">4 Unidades</span>
            </div>
          </div>

        </div>

        <!-- SEÇÃO INFERIOR: TOP ITENS MAIS PEDIDOS + TOP CLIENTES + ÚLTIMOS PEDIDOS -->
        <div class="grid grid-cols-1 lg:grid-cols-12 gap-4 sm:gap-5">
          
          <!-- Top Itens Mais Vendidos -->
          <div class="pulse-card lg:col-span-6 p-4 sm:p-5">
            <div class="flex items-center justify-between mb-3">
              <div>
                <h3 class="text-xs sm:text-sm font-semibold text-white">Pratos & Itens Mais Pedidos</h3>
                <p class="text-[11px] text-[#94A3B8]">Ranking por quantidade de unidades vendidas</p>
              </div>
              <span class="text-[10px] font-mono-code px-2 py-0.5 rounded bg-[#1B2028] text-[#00D2FF] border border-[#263040]">
                TOP 6
              </span>
            </div>

            <div id="top-itens-container" class="space-y-2.5">
              <!-- Gerado via JS -->
            </div>
          </div>

          <!-- Top Clientes Mais Assíduos -->
          <div class="pulse-card lg:col-span-6 p-4 sm:p-5">
            <div class="flex items-center justify-between mb-3">
              <div>
                <h3 class="text-xs sm:text-sm font-semibold text-white">Clientes Mais Assíduos</h3>
                <p class="text-[11px] text-[#94A3B8]">Clientes com maior número de pedidos e consumo</p>
              </div>
              <button onclick="switchScreen('clientes')" class="text-xs text-[#00D2FF] hover:underline flex items-center gap-1">
                Ver todos
                <svg class="w-3.5 h-3.5" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" d="M9 5l7 7-7 7"/></svg>
              </button>
            </div>

            <div id="top-clientes-container" class="space-y-2">
              <!-- Gerado via JS -->
            </div>
          </div>

        </div>

        <!-- TABELA DE PEDIDOS RECENTES -->
        <div class="pulse-card p-4 sm:p-5">
          <div class="flex flex-col sm:flex-row items-start sm:items-center justify-between gap-2 mb-3">
            <div>
              <h3 class="text-xs sm:text-sm font-semibold text-white">Histórico de Pedidos Recentes</h3>
              <p class="text-[11px] text-[#94A3B8]">Últimos pedidos registrados no sistema do restaurante</p>
            </div>
            <span class="text-[11px] font-mono-code text-[#94A3B8]">
              Mostrando os 6 mais recentes
            </span>
          </div>

          <div class="overflow-x-auto -mx-4 sm:mx-0">
            <table class="w-full text-left text-xs min-w-[640px]">
              <thead class="border-b border-[#263040] text-[#94A3B8] bg-[#161B24]">
                <tr>
                  <th class="py-2.5 px-3">#ID</th>
                  <th class="py-2.5 px-3">Cliente</th>
                  <th class="py-2.5 px-3">Unidade</th>
                  <th class="py-2.5 px-3">Tipo</th>
                  <th class="py-2.5 px-3">Itens</th>
                  <th class="py-2.5 px-3">Total</th>
                  <th class="py-2.5 px-3">Data/Hora</th>
                </tr>
              </thead>
              <tbody id="resumo-pedidos-tbody" class="divide-y divide-[#263040]/50 text-[#E2E8F0]">
                <!-- Preenchido via JS -->
              </tbody>
            </table>
          </div>
        </div>

      </section>


      <!-- ========================================================================= -->
      <!-- TELA 2: GESTÃO DE CLIENTES (TELA ÚNICA REQUISITADA EM SPEC.MD)            -->
      <!-- ========================================================================= -->
      <section id="screen-clientes" class="space-y-4 hidden">

        <!-- BARRA SUPERIOR: TÍTULO + AÇÃO PRINCIPAL "ADICIONAR CLIENTE" -->
        <div class="flex flex-col sm:flex-row items-start sm:items-center justify-between gap-3 bg-[#161B24] p-3 sm:p-4 rounded-xl border border-[#263040]">
          <div>
            <div class="flex items-center gap-2">
              <h2 class="text-base sm:text-lg font-bold text-white">Gestão de Clientes</h2>
              <span id="clientes-count-badge" class="px-2 py-0.5 text-xs font-mono-code rounded-full bg-[#00D2FF]/20 text-[#00D2FF] border border-[#00D2FF]/30">0</span>
            </div>
            <p class="text-xs text-[#94A3B8]">Pesquise clientes por Nome, Telefone ou CPF, adicione novos ou visualize pedidos.</p>
          </div>

          <!-- Botão para Adicionar Cliente -->
          <div class="flex items-center gap-2 w-full sm:w-auto">
            <button onclick="abrirModalAdicionarCliente()" class="w-full sm:w-auto px-4 py-2 text-xs font-bold rounded-lg bg-[#00D2FF] hover:bg-[#38DDF8] text-[#07090E] flex items-center justify-center gap-1.5 transition shadow-[0_0_14px_rgba(0,210,255,0.35)] shrink-0">
              <svg class="w-4 h-4" fill="none" stroke="currentColor" stroke-width="2.5" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" d="M12 4v16m8-8H4"/></svg>
              Adicionar Novo Cliente
            </button>
          </div>
        </div>

        <!-- BARRA DE FILTROS E BUSCA POR NOME, TELEFONE OU CPF -->
        <div class="pulse-card p-3 sm:p-4 space-y-3">
          
          <div class="grid grid-cols-1 md:grid-cols-12 gap-3">
            
            <!-- Campo de Busca Obrigatório: Nome, Telefone ou CPF -->
            <div class="md:col-span-5 relative">
              <label class="block text-[11px] font-semibold text-[#94A3B8] mb-1">
                Buscar por Nome, Telefone ou CPF <span class="text-[#00D2FF]">*</span>
              </label>
              <div class="relative">
                <input 
                  type="text" 
                  id="clientes-search-input" 
                  placeholder="Ex: Mariana, 824256, 98765 ou Copacabana..." 
                  oninput="aplicarFiltrosClientes()"
                  class="input-control pr-8"
                />
                <span class="absolute right-2.5 top-2.5 text-[#64748B]">
                  <svg class="w-4 h-4" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" d="M21 21l-6-6m2-5a7 7 0 11-14 0 7 7 0 0114 0z"/></svg>
                </span>
              </div>
            </div>

            <!-- Filtro Secundário: Bairro -->
            <div class="md:col-span-3">
              <label class="block text-[11px] font-semibold text-[#94A3B8] mb-1">Bairro / Região</label>
              <select id="clientes-filter-bairro" onchange="aplicarFiltrosClientes()" class="input-control">
                <option value="">Todos os Bairros</option>
              </select>
            </div>

            <!-- Filtro Secundário: Pedidos Realizados -->
            <div class="md:col-span-2">
              <label class="block text-[11px] font-semibold text-[#94A3B8] mb-1">Histórico</label>
              <select id="clientes-filter-pedidos" onchange="aplicarFiltrosClientes()" class="input-control">
                <option value="todos">Todos</option>
                <option value="com_pedidos">Com Pedidos</option>
                <option value="sem_pedidos">Sem Pedidos</option>
              </select>
            </div>

            <!-- Filtro Secundário: Promoções (WhatsApp) -->
            <div class="md:col-span-2">
              <label class="block text-[11px] font-semibold text-[#94A3B8] mb-1">Promoções</label>
              <select id="clientes-filter-promocoes" onchange="aplicarFiltrosClientes()" class="input-control">
                <option value="todos">Todos</option>
                <option value="sim">Sim (Opt-in)</option>
                <option value="nao">Não</option>
              </select>
            </div>

          </div>

          <!-- Linha de Resumo de Filtros e Botão Limpar -->
          <div class="flex items-center justify-between text-xs pt-1 border-t border-[#263040]/70">
            <span class="text-[#94A3B8]">
              Mostrando <strong id="clientes-filtro-contador" class="text-white font-mono-code">0</strong> cliente(s)
            </span>
            <button onclick="limparFiltrosClientes()" class="text-xs text-[#00D2FF] hover:underline flex items-center gap-1">
              <svg class="w-3.5 h-3.5" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" d="M4 4v5h.582m15.356 2A8.001 8.001 0 004.582 9m0 0H9m11 11v-5h-.581m0 0a8.003 8.003 0 01-15.357-2m15.357 2H15"/></svg>
              Limpar filtros
            </button>
          </div>

        </div>

        <!-- TABELA ÚNICA DE CLIENTES -->
        <div class="pulse-card overflow-hidden">
          
          <div class="overflow-x-auto -mx-2 sm:mx-0">
            <table class="w-full text-left text-xs min-w-[760px]">
              <thead class="bg-[#1B2028] border-b border-[#263040] text-[#94A3B8]">
                <tr>
                  <th class="py-3 px-3 font-semibold">#</th>
                  <th class="py-3 px-3 font-semibold">Cliente</th>
                  <th class="py-3 px-3 font-semibold">CPF</th>
                  <th class="py-3 px-3 font-semibold">Telefone / WhatsApp</th>
                  <th class="py-3 px-3 font-semibold">Bairro</th>
                  <th class="py-3 px-3 font-semibold">Pedidos & Consumo</th>
                  <th class="py-3 px-3 font-semibold">Promoções</th>
                  <th class="py-3 px-3 font-semibold">Cadastrado Em</th>
                  <th class="py-3 px-3 font-semibold text-right">Ações</th>
                </tr>
              </thead>
              <tbody id="clientes-table-tbody" class="divide-y divide-[#263040]/60 text-[#E2E8F0]">
                <!-- Preenchido dinamicamente via JS -->
              </tbody>
            </table>
          </div>

          <!-- Empty State -->
          <div id="clientes-empty-state" class="py-12 px-4 text-center hidden">
            <div class="w-12 h-12 mx-auto mb-3 rounded-full bg-[#1B2028] border border-[#263040] flex items-center justify-center text-[#64748B]">
              <svg class="w-6 h-6" fill="none" stroke="currentColor" stroke-width="1.5" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" d="M21 21l-6-6m2-5a7 7 0 11-14 0 7 7 0 0114 0z"/></svg>
            </div>
            <h4 class="text-sm font-semibold text-white">Nenhum cliente encontrado</h4>
            <p class="text-xs text-[#94A3B8] max-w-sm mx-auto mt-1">Verifique o termo digitado ou limpe os filtros para restaurar a lista.</p>
            <button onclick="limparFiltrosClientes()" class="mt-3 px-3 py-1.5 text-xs rounded-lg bg-[#00D2FF]/10 text-[#00D2FF] border border-[#00D2FF]/30 hover:bg-[#00D2FF]/20 transition">
              Limpar Filtros
            </button>
          </div>

          <!-- Rodapé da Tabela -->
          <div class="p-3 border-t border-[#263040] bg-[#161B24] flex flex-wrap items-center justify-between text-xs text-[#94A3B8] gap-2">
            <div>
              Total da base: <span id="clientes-total-base" class="font-mono-code text-white">0</span> clientes
            </div>
            <div class="text-[11px] text-[#64748B]">
              Gravação direta em <code class="text-[#00D2FF]">clientes.json</code>
            </div>
          </div>

        </div>

      </section>

    </main>

    <!-- FOOTER DO COCKPIT -->
    <footer class="py-2.5 px-4 sm:px-6 border-t border-[#263040] flex flex-col sm:flex-row items-center justify-between text-[11px] text-[#64748B] bg-[#10141D]/90 rounded-b-[18px] gap-1">
      <div class="flex items-center gap-2">
        <span class="w-2 h-2 rounded-full bg-[#00FF66] shadow-[0_0_8px_#00FF66]"></span>
        <span>PulseDark Gourmet • Sistema Restaurante v3.0</span>
      </div>
      <div class="font-mono-code text-center sm:text-right">
        Base Sincronizada: 70 Clientes • 160 Pedidos
      </div>
    </footer>

  </div>


  <!-- ========================================================================= -->
  <!-- MODAL: VISUALIZAR CLIENTE & HISTÓRICO DE PEDIDOS                         -->
  <!-- ========================================================================= -->
  <div id="modal-visualizar" class="fixed inset-0 z-50 modal-backdrop hidden flex items-center justify-center p-3 sm:p-4">
    <div class="pulse-card w-full max-w-2xl max-h-[90vh] overflow-y-auto bg-[#161B24] border-2 border-[#00D2FF] shadow-[0_0_30px_rgba(0,210,255,0.25)] rounded-2xl p-4 sm:p-6">
      
      <!-- Cabeçalho do Perfil -->
      <div class="flex items-start justify-between pb-4 border-b border-[#263040] gap-3">
        <div class="flex items-center gap-3">
          <div id="vis-avatar" class="w-12 h-12 rounded-xl bg-gradient-to-br from-[#00D2FF]/20 to-[#00FF66]/20 border border-[#00D2FF] text-[#00D2FF] flex items-center justify-center font-bold text-base shadow-[0_0_12px_rgba(0,210,255,0.3)] shrink-0">
            --
          </div>
          <div>
            <h3 id="vis-nome" class="text-base sm:text-lg font-bold text-white leading-tight">Nome do Cliente</h3>
            <div class="flex flex-wrap items-center gap-2 mt-1">
              <span id="vis-cpf" class="text-xs font-mono-code text-[#00D2FF]">000.000.000-00</span>
              <span class="text-[#64748B]">•</span>
              <span id="vis-bairro" class="text-xs text-[#94A3B8]">Bairro</span>
              <span class="text-[#64748B]">•</span>
              <span id="vis-promo-badge" class="text-[10px] px-1.5 py-0.2 rounded font-semibold bg-[#00FF66]/20 text-[#00FF66]">
                Opt-in
              </span>
            </div>
          </div>
        </div>
        <button onclick="fecharModalVisualizar()" class="text-[#94A3B8] hover:text-white p-1 text-base">✕</button>
      </div>

      <!-- Métricas do Cliente -->
      <div class="grid grid-cols-3 gap-2.5 my-4">
        <div class="p-2.5 rounded-lg bg-[#1B2028] border border-[#263040] text-center">
          <span class="text-[10px] text-[#94A3B8] block">Total de Pedidos</span>
          <span id="vis-metric-pedidos" class="text-base font-bold font-mono-code text-white">0</span>
        </div>
        <div class="p-2.5 rounded-lg bg-[#1B2028] border border-[#263040] text-center">
          <span class="text-[10px] text-[#94A3B8] block">Total Consumido</span>
          <span id="vis-metric-consumo" class="text-base font-bold font-mono-code text-[#00FF66]">R$ 0,00</span>
        </div>
        <div class="p-2.5 rounded-lg bg-[#1B2028] border border-[#263040] text-center">
          <span class="text-[10px] text-[#94A3B8] block">Ticket Médio</span>
          <span id="vis-metric-ticket" class="text-base font-bold font-mono-code text-[#00D2FF]">R$ 0,00</span>
        </div>
      </div>

      <!-- Detalhes de Contato -->
      <div class="grid grid-cols-1 sm:grid-cols-2 gap-2 text-xs p-3 rounded-lg bg-[#1B2028]/60 border border-[#263040] mb-4">
        <div>
          <span class="text-[#94A3B8]">Telefone:</span>
          <span id="vis-telefone" class="font-mono-code text-white ml-1">--</span>
          <a id="vis-whatsapp-link" href="#" target="_blank" class="ml-2 inline-flex items-center text-[#00FF66] hover:underline">
            WhatsApp ↗
          </a>
        </div>
        <div>
          <span class="text-[#94A3B8]">Canal de Entrada:</span>
          <span id="vis-fonte" class="text-white ml-1 capitalize">--</span>
        </div>
        <div>
          <span class="text-[#94A3B8]">Cadastrado Em:</span>
          <span id="vis-cadastrado-em" class="font-mono-code text-white ml-1">--</span>
        </div>
        <div>
          <span class="text-[#94A3B8]">Status Promoções:</span>
          <span id="vis-promo-txt" class="text-[#00FF66] ml-1 font-semibold">Sim</span>
        </div>
      </div>

      <!-- Histórico Detalhado de Pedidos -->
      <div>
        <div class="flex items-center justify-between mb-2">
          <h4 class="text-xs font-bold text-white flex items-center gap-1.5">
            <svg class="w-3.5 h-3.5 text-[#00D2FF]" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" d="M16 11V7a4 4 0 00-8 0v4M5 9h14l1 12H4L5 9z"/></svg>
            Histórico de Pedidos deste Cliente
          </h4>
          <span id="vis-pedidos-count-label" class="text-[11px] text-[#94A3B8]">0 pedidos</span>
        </div>

        <div id="vis-pedidos-container" class="space-y-2 max-h-56 overflow-y-auto pr-1">
          <!-- Renderizado via JS -->
        </div>
      </div>

      <!-- Botões de Ação do Modal -->
      <div class="pt-4 mt-4 border-t border-[#263040] flex justify-end gap-2">
        <button type="button" onclick="fecharModalVisualizar()" class="px-3.5 py-1.5 text-xs text-[#94A3B8] hover:text-white transition">
          Fechar
        </button>
        <button id="vis-btn-editar" onclick="" class="px-4 py-2 text-xs font-bold rounded-lg bg-[#00D2FF] hover:bg-[#38DDF8] text-[#07090E] transition">
          Editar Dados
        </button>
      </div>

    </div>
  </div>


  <!-- ========================================================================= -->
  <!-- MODAL: ADICIONAR CLIENTE                                                  -->
  <!-- ========================================================================= -->
  <div id="modal-adicionar" class="fixed inset-0 z-50 modal-backdrop hidden flex items-center justify-center p-3 sm:p-4">
    <div class="pulse-card w-full max-w-lg bg-[#161B24] border-2 border-[#00D2FF] shadow-[0_0_28px_rgba(0,210,255,0.25)] rounded-2xl p-5 sm:p-6">
      
      <div class="flex items-center justify-between pb-3 mb-4 border-b border-[#263040]">
        <div class="flex items-center gap-2">
          <div class="w-8 h-8 rounded-lg bg-[#00D2FF]/15 border border-[#00D2FF]/40 flex items-center justify-center text-[#00D2FF]">
            <svg class="w-4 h-4" fill="none" stroke="currentColor" stroke-width="2.5" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" d="M12 4v16m8-8H4"/></svg>
          </div>
          <div>
            <h3 class="text-sm sm:text-base font-bold text-white">Adicionar Novo Cliente</h3>
            <p class="text-[11px] text-[#94A3B8]">O cliente será gravado diretamente no arquivo clientes.json</p>
          </div>
        </div>
        <button onclick="fecharModalAdicionarCliente()" class="text-[#94A3B8] hover:text-white">✕</button>
      </div>

      <form id="form-novo-cliente" onsubmit="salvarNovoCliente(event)" class="space-y-3.5">
        
        <div>
          <label class="block text-xs font-semibold text-[#E2E8F0] mb-1">
            Nome Completo <span class="text-[#FF3838]">*</span>
          </label>
          <input type="text" id="add-nome" required placeholder="Ex: Rodrigo Mendonça Alencar" class="input-control" />
        </div>

        <div class="grid grid-cols-1 sm:grid-cols-2 gap-3">
          <div>
            <div class="flex items-center justify-between mb-1">
              <label class="text-xs font-semibold text-[#E2E8F0]">CPF <span class="text-[#FF3838]">*</span></label>
              <span id="add-cpf-badge" class="text-[10px] font-mono-code px-1.5 py-0.2 rounded bg-[#1B2028] text-[#94A3B8]">Aguardando</span>
            </div>
            <input 
              type="text" 
              id="add-cpf" 
              required 
              maxlength="14" 
              oninput="onCpfInput(this, 'add-cpf-badge', 'add-cpf-error')" 
              placeholder="000.000.000-00" 
              class="input-control font-mono-code" 
            />
            <p id="add-cpf-error" class="text-[10px] text-[#FF3838] mt-1 hidden font-medium">CPF inválido (rejeitado por validarCPF.py)</p>
          </div>

          <div>
            <label class="block text-xs font-semibold text-[#E2E8F0] mb-1">
              Telefone / WhatsApp <span class="text-[#FF3838]">*</span>
            </label>
            <input 
              type="text" 
              id="add-telefone" 
              required 
              maxlength="15" 
              oninput="onTelefoneInput(this)" 
              placeholder="(21) 99999-9999" 
              class="input-control font-mono-code" 
            />
          </div>
        </div>

        <div class="grid grid-cols-1 sm:grid-cols-2 gap-3">
          <div>
            <label class="block text-xs font-semibold text-[#E2E8F0] mb-1">
              Bairro <span class="text-[#FF3838]">*</span>
            </label>
            <input type="text" id="add-bairro" required list="sugestoes-bairros" placeholder="Ex: Copacabana" class="input-control" />
            <datalist id="sugestoes-bairros">
              <option value="Barra da Tijuca"></option>
              <option value="Botafogo"></option>
              <option value="Centro"></option>
              <option value="Copacabana"></option>
              <option value="Flamengo"></option>
              <option value="Grajaú"></option>
              <option value="Ipanema"></option>
              <option value="Lapa"></option>
              <option value="Leblon"></option>
              <option value="Madureira"></option>
              <option value="Méier"></option>
              <option value="Tijuca"></option>
              <option value="Vila Isabel"></option>
            </datalist>
          </div>

          <div>
            <label class="block text-xs font-semibold text-[#E2E8F0] mb-1">Canal de Origem</label>
            <select id="add-fonte" class="input-control">
              <option value="salão">Salão</option>
              <option value="delivery">Delivery</option>
              <option value="whatsapp">WhatsApp</option>
              <option value="balcão">Balcão</option>
              <option value="sistema">Sistema</option>
            </select>
          </div>
        </div>

        <!-- Switch de Promoções -->
        <div class="p-3 rounded-lg bg-[#1B2028] border border-[#263040] flex items-center justify-between">
          <div>
            <span class="text-xs font-semibold text-white block">Aceita Promoções via WhatsApp</span>
            <span class="text-[11px] text-[#94A3B8]">Autoriza envio de novidades e cupons</span>
          </div>
          <label class="relative inline-flex items-center cursor-pointer">
            <input type="checkbox" id="add-promocoes" checked class="sr-only peer" />
            <div class="w-10 h-5 bg-[#374151] rounded-full peer peer-checked:after:translate-x-full peer-checked:bg-[#00FF66] after:content-[''] after:absolute after:top-[2px] after:left-[2px] after:bg-white after:rounded-full after:h-4 after:w-4 after:transition-all shadow-[0_0_8px_rgba(0,255,102,0.3)]"></div>
          </label>
        </div>

        <div class="pt-3 border-t border-[#263040] flex justify-end gap-2">
          <button type="button" onclick="fecharModalAdicionarCliente()" class="px-3.5 py-1.5 text-xs text-[#94A3B8] hover:text-white transition">
            Cancelar
          </button>
          <button type="submit" class="px-4 py-2 text-xs font-bold rounded-lg bg-[#00D2FF] hover:bg-[#38DDF8] text-[#07090E] transition shadow-[0_0_12px_rgba(0,210,255,0.3)]">
            Gravar no clientes.json
          </button>
        </div>

      </form>

    </div>
  </div>


  <!-- ========================================================================= -->
  <!-- MODAL: EDITAR CLIENTE                                                     -->
  <!-- ========================================================================= -->
  <div id="modal-editar" class="fixed inset-0 z-50 modal-backdrop hidden flex items-center justify-center p-3 sm:p-4">
    <div class="pulse-card w-full max-w-lg bg-[#161B24] border-2 border-[#00D2FF] shadow-[0_0_28px_rgba(0,210,255,0.25)] rounded-2xl p-5 sm:p-6">
      
      <div class="flex items-center justify-between pb-3 mb-4 border-b border-[#263040]">
        <h3 class="text-sm sm:text-base font-bold text-white flex items-center gap-2">
          <svg class="w-4 h-4 text-[#00D2FF]" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" d="M11 5H6a2 2 0 00-2 2v11a2 2 0 002 2h11a2 2 0 002-2v-5m-1.414-9.414a2 2 0 112.828 2.828L11.828 15H9v-2.828l8.586-8.586z"/></svg>
          Editar Cadastro do Cliente
        </h3>
        <button onclick="fecharModalEditar()" class="text-[#94A3B8] hover:text-white">✕</button>
      </div>

      <form id="form-editar-cliente" onsubmit="salvarEdicaoCliente(event)" class="space-y-3.5">
        <input type="hidden" id="edit-cpf-original" />

        <div>
          <label class="block text-xs font-semibold text-[#94A3B8] mb-1">Nome Completo</label>
          <input type="text" id="edit-nome" required class="input-control" />
        </div>

        <div class="grid grid-cols-1 sm:grid-cols-2 gap-3">
          <div>
            <label class="block text-xs font-semibold text-[#94A3B8] mb-1">CPF (Identificador)</label>
            <input type="text" id="edit-cpf-display" disabled class="input-control font-mono-code opacity-60 cursor-not-allowed" />
          </div>
          <div>
            <label class="block text-xs font-semibold text-[#94A3B8] mb-1">Telefone / WhatsApp</label>
            <input type="text" id="edit-telefone" required maxlength="15" oninput="onTelefoneInput(this)" class="input-control font-mono-code" />
          </div>
        </div>

        <div class="grid grid-cols-1 sm:grid-cols-2 gap-3">
          <div>
            <label class="block text-xs font-semibold text-[#94A3B8] mb-1">Bairro</label>
            <input type="text" id="edit-bairro" required list="sugestoes-bairros" class="input-control" />
          </div>
          <div>
            <label class="block text-xs font-semibold text-[#94A3B8] mb-1">Canal de Origem</label>
            <select id="edit-fonte" class="input-control">
              <option value="salão">Salão</option>
              <option value="delivery">Delivery</option>
              <option value="whatsapp">WhatsApp</option>
              <option value="balcão">Balcão</option>
              <option value="sistema">Sistema</option>
            </select>
          </div>
        </div>

        <div class="p-3 rounded-lg bg-[#1B2028] border border-[#263040] flex items-center justify-between">
          <span class="text-xs font-medium text-white">Receber promoções via WhatsApp</span>
          <label class="relative inline-flex items-center cursor-pointer">
            <input type="checkbox" id="edit-aceita-promocoes" class="sr-only peer" />
            <div class="w-10 h-5 bg-[#374151] rounded-full peer peer-checked:after:translate-x-full peer-checked:bg-[#00FF66] after:content-[''] after:absolute after:top-[2px] after:left-[2px] after:bg-white after:rounded-full after:h-4 after:w-4 after:transition-all"></div>
          </label>
        </div>

        <div class="pt-3 border-t border-[#263040] flex justify-end gap-2">
          <button type="button" onclick="fecharModalEditar()" class="px-3.5 py-1.5 text-xs text-[#94A3B8] hover:text-white transition">Cancelar</button>
          <button type="submit" class="px-4 py-2 text-xs font-bold rounded-lg bg-[#00D2FF] hover:bg-[#38DDF8] text-[#07090E] transition">Salvar em clientes.json</button>
        </div>
      </form>

    </div>
  </div>


  <!-- ========================================================================= -->
  <!-- MODAL: EXCLUIR CLIENTE                                                    -->
  <!-- ========================================================================= -->
  <div id="modal-excluir" class="fixed inset-0 z-50 modal-backdrop hidden flex items-center justify-center p-3 sm:p-4">
    <div class="pulse-card w-full max-w-md bg-[#161B24] border border-[#FF3838] shadow-[0_0_24px_rgba(255,56,56,0.3)] rounded-2xl p-5 sm:p-6">
      
      <div class="flex items-center gap-3 mb-4 text-[#FF3838]">
        <div class="w-10 h-10 rounded-full bg-[#FF3838]/15 border border-[#FF3838]/40 flex items-center justify-center shrink-0">
          <svg class="w-5 h-5" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" d="M19 7l-.867 12.142A2 2 0 0116.138 21H7.862a2 2 0 01-1.995-1.858L5 7m5 4v6m4-6v6m1-10V4a1 1 0 00-1-1h-4a1 1 0 00-1 1v3M4 7h16"/></svg>
        </div>
        <div>
          <h3 class="text-sm sm:text-base font-bold text-white">Excluir Cliente</h3>
          <p class="text-[11px] text-[#94A3B8]">O cliente será removido do arquivo clientes.json</p>
        </div>
      </div>

      <p class="text-xs text-[#E2E8F0] mb-5 leading-relaxed">
        Você tem certeza de que deseja excluir o cliente <strong id="excluir-cliente-nome" class="text-white"></strong> (CPF: <span id="excluir-cliente-cpf" class="font-mono-code text-[#00D2FF]"></span>)?
      </p>

      <div class="flex justify-end gap-2">
        <button onclick="fecharModalExcluir()" class="px-3.5 py-1.5 text-xs text-[#94A3B8] hover:text-white transition">Cancelar</button>
        <button id="btn-confirmar-exclusao" class="px-4 py-2 text-xs font-bold rounded-lg bg-[#FF3838] hover:bg-[#E53E3E] text-white transition shadow-[0_0_12px_rgba(255,56,56,0.3)]">
          Confirmar Exclusão
        </button>
      </div>

    </div>
  </div>


  <!-- TOAST NOTIFICATIONS CONTAINER -->
  <div id="toast-container" class="fixed bottom-4 right-4 z-50 flex flex-col gap-2 max-w-sm pointer-events-none"></div>


  <!-- ========================================================================= -->
  <!-- JAVASCRIPT: LÓGICA, SYNC COM DISCO & BUSCA CORRIGIDA                      -->
  <!-- ========================================================================= -->
  <script>
    /* BASES EMBARCADAS DE SEGURANÇA (70 clientes e 160 pedidos) */
    const DADOS_CLIENTES_DEFAULT = {clientes_json_str};
    const DADOS_PEDIDOS_DEFAULT = {pedidos_json_str};

    const STORAGE_KEY_CLIENTES = 'pulsedark_restaurante_clientes_v3';
    const STORAGE_KEY_PEDIDOS = 'pulsedark_restaurante_pedidos_v3';

    let servidorOnline = false;
    let arquivoHandle = null;
    let listaClientesCache = [];
    let listaPedidosCache = [];

    // Endpoints candidatos para alcançar o servidor local
    const API_ENDPOINTS = [
      (window.location.protocol === 'file:' || !window.location.port) ? 'http://127.0.0.1:8000' : window.location.origin,
      'http://127.0.0.1:8000',
      'http://localhost:8000'
    ];

    /* ==========================================================================
       1. NORMALIZAÇÃO E BUSCA INTELIGENTE (CORREÇÃO TOTAL DO BUG DE BUSCA)
       ========================================================================== */
    function normalizarTexto(txt) {{
      if (!txt) return '';
      return String(txt)
        .normalize('NFD')
        .replace(/[\\u0300-\\u036f]/g, '')
        .toLowerCase()
        .trim();
    }}

    function validarCPF(cpf) {{
      if (!cpf) return null;
      const numeros = cpf.replace(/\\D/g, '');
      if (numeros.length !== 11) return null;
      if (/^(\\d)\\1{{10}}$/.test(numeros)) return null;

      for (let posicao = 9; posicao <= 10; posicao++) {{
        let soma = 0;
        for (let i = 0; i < posicao; i++) {{
          soma += parseInt(numeros[i], 10) * (posicao + 1 - i);
        }}
        const digito = ((soma * 10) % 11) % 10;
        if (digito !== parseInt(numeros[posicao], 10)) {{
          return null;
        }}
      }}
      return numeros;
    }}

    function formatarCPF(cpfLimpo) {{
      if (!cpfLimpo) return '';
      const c = String(cpfLimpo).replace(/\\D/g, '');
      if (c.length === 11) {{
        return c.replace(/(\\d{{3}})(\\d{{3}})(\\d{{3}})(\\d{{2}})/, '$1.$2.$3-$4');
      }}
      return cpfLimpo;
    }}

    function formatarTelefone(tel) {{
      if (!tel) return '';
      const n = String(tel).replace(/\\D/g, '');
      if (n.length === 11) {{
        return n.replace(/(\\d{{2}})(\\d{{5}})(\\d{{4}})/, '($1) $2-$3');
      }} else if (n.length === 10) {{
        return n.replace(/(\\d{{2}})(\\d{{4}})(\\d{{4}})/, '($1) $2-$3');
      }}
      return tel;
    }}

    function formatarMoeda(valor) {{
      return Number(valor || 0).toLocaleString('pt-BR', {{ style: 'currency', currency: 'BRL' }});
    }}

    function onCpfInput(input, badgeId, errorId) {{
      let v = input.value.replace(/\\D/g, '');
      if (v.length > 11) v = v.slice(0, 11);
      
      if (v.length > 9) {{
        input.value = v.replace(/(\\d{{3}})(\\d{{3}})(\\d{{3}})(\\d{{1,2}})/, '$1.$2.$3-$4');
      }} else if (v.length > 6) {{
        input.value = v.replace(/(\\d{{3}})(\\d{{3}})(\\d{{1,3}})/, '$1.$2.$3');
      }} else if (v.length > 3) {{
        input.value = v.replace(/(\\d{{3}})(\\d{{1,3}})/, '$1.$2');
      }} else {{
        input.value = v;
      }}

      if (badgeId && errorId) {{
        const badge = document.getElementById(badgeId);
        const error = document.getElementById(errorId);
        if (v.length === 11) {{
          if (validarCPF(v)) {{
            badge.textContent = 'Válido ✓';
            badge.className = 'text-[10px] font-mono-code px-1.5 py-0.2 rounded bg-[#00FF66]/20 text-[#00FF66] border border-[#00FF66]/40';
            error.classList.add('hidden');
          }} else {{
            badge.textContent = 'Inválido ✗';
            badge.className = 'text-[10px] font-mono-code px-1.5 py-0.2 rounded bg-[#FF3838]/20 text-[#FF3838] border border-[#FF3838]/40';
            error.classList.remove('hidden');
          }}
        }} else {{
          badge.textContent = 'Aguardando';
          badge.className = 'text-[10px] font-mono-code px-1.5 py-0.2 rounded bg-[#1B2028] text-[#94A3B8]';
          error.classList.add('hidden');
        }}
      }}
    }}

    function onTelefoneInput(input) {{
      let v = input.value.replace(/\\D/g, '');
      if (v.length > 11) v = v.slice(0, 11);

      if (v.length > 10) {{
        input.value = v.replace(/(\\d{{2}})(\\d{{5}})(\\d{{4}})/, '($1) $2-$3');
      }} else if (v.length > 6) {{
        input.value = v.replace(/(\\d{{2}})(\\d{{4}})(\\d{{0,4}})/, '($1) $2-$3');
      }} else if (v.length > 2) {{
        input.value = v.replace(/(\\d{{2}})(\\d{{0,5}})/, '($1) $2');
      }} else {{
        input.value = v;
      }}
    }}

    /* ==========================================================================
       2. SINCRONIZAÇÃO EM TEMPO REAL COM O ARQUIVO clientes.json NO DISCO
       ========================================================================== */
    async function testarEndpoint(url) {{
      try {{
        const controller = new AbortController();
        const timeoutId = setTimeout(() => controller.abort(), 1200);
        const res = await fetch(`${{url}}/api/status`, {{ 
          signal: controller.signal,
          headers: {{ 'Access-Control-Request-Private-Network': 'true' }}
        }});
        clearTimeout(timeoutId);
        if (res.ok) {{
          const data = await res.json();
          if (data.status === 'online') return true;
        }}
      }} catch (e) {{}}
      return false;
    }}

    async function checarStatusServidor() {{
      for (const endpoint of API_ENDPOINTS) {{
        if (await testarEndpoint(endpoint)) {{
          servidorOnline = true;
          atualizarBadgeStatus(true);
          return endpoint;
        }}
      }}
      servidorOnline = false;
      atualizarBadgeStatus(false);
      return null;
    }}

    function atualizarBadgeStatus(online, textoCustom = null) {{
      const badge = document.getElementById('header-sync-status');
      if (!badge) return;
      if (online) {{
        badge.innerHTML = `
          <span class="w-2 h-2 rounded-full bg-[#00FF66] shadow-[0_0_8px_#00FF66]"></span>
          <span class="text-[#00FF66]">${{textoCustom || 'Disco Conectado (clientes.json)'}}</span>
        `;
        badge.title = 'Todas as alterações são gravadas diretamente no arquivo clientes.json no seu disco!';
      }} else {{
        badge.innerHTML = `
          <span class="w-2 h-2 rounded-full bg-[#FFB800]"></span>
          <span class="text-[#FFB800]">Clique para Conectar Disco</span>
        `;
        badge.title = 'Clique para sincronizar com o servidor ou conectar o arquivo clientes.json';
      }}
    }}

    // Conectar arquivo direto pelo navegador (File System Access API)
    async function conectarArquivoDisco() {{
      if (!window.showOpenFilePicker) {{
        mostrarToast("Seu navegador não suporta File System API. Acesse via http://localhost:8000!", "info");
        return;
      }}
      try {{
        const [handle] = await window.showOpenFilePicker({{
          types: [{{
            description: 'Arquivo clientes.json',
            accept: {{ 'application/json': ['.json'] }}
          }}],
          multiple: false
        }});
        arquivoHandle = handle;
        const file = await handle.getFile();
        const text = await file.text();
        const dados = JSON.parse(text);
        if (Array.isArray(dados)) {{
          listaClientesCache = dados;
          localStorage.setItem(STORAGE_KEY_CLIENTES, JSON.stringify(dados));
          atualizarTudo();
          atualizarBadgeStatus(true, `Arquivo: ${{handle.name}}`);
          mostrarToast(`Arquivo ${{handle.name}} conectado! Alterações gravam em tempo real.`, "success");
        }}
      }} catch (err) {{
        if (err.name !== 'AbortError') {{
          mostrarToast("Não foi possível conectar o arquivo selecionado.", "error");
        }}
      }}
    }}

    async function gravarNoArquivoHandle(dados) {{
      if (!arquivoHandle) return false;
      try {{
        const writable = await arquivoHandle.createWritable();
        await writable.write(JSON.stringify(dados, null, 2));
        await writable.close();
        return true;
      }} catch (e) {{
        console.warn("Falha ao gravar no FileSystemHandle:", e);
        return false;
      }}
    }}

    async function sincronizarComServidor(mostrarAlerta = false) {{
      // Checa protocolo file://
      if (window.location.protocol === 'file:') {{
        document.getElementById('banner-file-protocol')?.classList.remove('hidden');
      }}

      const activeEndpoint = await checarStatusServidor();
      if (activeEndpoint) {{
        try {{
          const resClientes = await fetch(`${{activeEndpoint}}/api/clientes`);
          if (resClientes.ok) {{
            listaClientesCache = await resClientes.json();
            localStorage.setItem(STORAGE_KEY_CLIENTES, JSON.stringify(listaClientesCache));
          }}
          const resPedidos = await fetch(`${{activeEndpoint}}/api/pedidos`);
          if (resPedidos.ok) {{
            listaPedidosCache = await resPedidos.json();
            localStorage.setItem(STORAGE_KEY_PEDIDOS, JSON.stringify(listaPedidosCache));
          }}
          atualizarTudo();
          if (mostrarAlerta) {{
            mostrarToast("Sincronizado diretamente com clientes.json no disco!", "success");
          }}
          return;
        }} catch (err) {{
          console.warn("Erro ao ler da API:", err);
        }}
      }}

      // Fallback
      listaClientesCache = carregarClientesLocal();
      listaPedidosCache = carregarPedidosLocal();
      atualizarTudo();
      if (mostrarAlerta) {{
        mostrarToast("Servidor não respondeu. Usando cache local.", "info");
      }}
    }}

    function carregarClientesLocal() {{
      const raw = localStorage.getItem(STORAGE_KEY_CLIENTES);
      if (raw) {{
        try {{ return JSON.parse(raw); }} catch (e) {{}}
      }}
      return [...DADOS_CLIENTES_DEFAULT];
    }}

    function carregarPedidosLocal() {{
      const raw = localStorage.getItem(STORAGE_KEY_PEDIDOS);
      if (raw) {{
        try {{ return JSON.parse(raw); }} catch (e) {{}}
      }}
      return [...DADOS_PEDIDOS_DEFAULT];
    }}

    function obterClientesAtuais() {{
      return (listaClientesCache && listaClientesCache.length > 0) ? listaClientesCache : carregarClientesLocal();
    }}

    function obterPedidosAtuais() {{
      return (listaPedidosCache && listaPedidosCache.length > 0) ? listaPedidosCache : carregarPedidosLocal();
    }}

    // Gravação efetiva no arquivo clientes.json
    async function salvarClientesBase(novaLista) {{
      listaClientesCache = novaLista;
      localStorage.setItem(STORAGE_KEY_CLIENTES, JSON.stringify(novaLista, null, 2));

      let gravouNoArquivo = false;

      // 1. Tenta gravar via FileSystemHandle se o usuário conectou o arquivo
      if (arquivoHandle) {{
        gravouNoArquivo = await gravarNoArquivoHandle(novaLista);
      }}

      // 2. Tenta enviar para o servidor Python gravar no disco
      for (const endpoint of API_ENDPOINTS) {{
        try {{
          const res = await fetch(`${{endpoint}}/api/clientes/salvar-todos`, {{
            method: 'POST',
            headers: {{ 'Content-Type': 'application/json' }},
            body: JSON.stringify(novaLista)
          }});
          if (res.ok) {{
            gravouNoArquivo = true;
            servidorOnline = true;
            atualizarBadgeStatus(true);
            break;
          }}
        }} catch (e) {{}}
      }}

      atualizarTudo();
      return gravouNoArquivo;
    }}

    function salvarParaArquivoLocal() {{
      const clientes = obterClientesAtuais();
      const dataStr = "data:text/json;charset=utf-8," + encodeURIComponent(JSON.stringify(clientes, null, 2));
      const a = document.createElement('a');
      a.setAttribute("href", dataStr);
      a.setAttribute("download", "clientes.json");
      document.body.appendChild(a);
      a.click();
      a.remove();
      mostrarToast("Download do arquivo clientes.json gerado!", "success");
    }}

    /* ==========================================================================
       3. CONTROLE DE TELAS
       ========================================================================== */
    function switchScreen(screenId) {{
      const screens = {{
        resumo: document.getElementById('screen-resumo'),
        clientes: document.getElementById('screen-clientes')
      }};

      const buttons = {{
        resumo: document.getElementById('tab-btn-resumo'),
        clientes: document.getElementById('tab-btn-clientes')
      }};

      Object.keys(screens).forEach(id => {{
        if (id === screenId) {{
          screens[id].classList.remove('hidden');
          buttons[id].classList.add('active');
        }} else {{
          screens[id].classList.add('hidden');
          buttons[id].classList.remove('active');
        }}
      }});

      atualizarTudo();
    }}

    /* ==========================================================================
       4. TELA 1: RESUMO DO RESTAURANTE
       ========================================================================== */
    function atualizarTelaResumo() {{
      const clientes = obterClientesAtuais();
      const pedidos = obterPedidosAtuais();

      const totalPedidos = pedidos.length;
      const totalClientes = clientes.length;

      let faturamentoTotal = 0;
      let totalTaxas = 0;
      let totalItensVendidos = 0;

      const contagemTipos = {{}};
      const contagemUnidades = {{}};
      const contagemItens = {{}};
      const pedidosPorCliente = {{}};

      pedidos.forEach(p => {{
        const valor = Number(p.total || 0);
        faturamentoTotal += valor;
        totalTaxas += Number(p.taxa || 0);

        const tipo = (p.tipo || 'Outros').toLowerCase();
        contagemTipos[tipo] = (contagemTipos[tipo] || 0) + 1;

        const unid = p.unidade || 'Matriz';
        contagemUnidades[unid] = (contagemUnidades[unid] || 0) + 1;

        if (Array.isArray(p.itens)) {{
          p.itens.forEach(it => {{
            const nomeItem = it.item || 'Item';
            const qtd = Number(it.quantidade || 1);
            totalItensVendidos += qtd;
            contagemItens[nomeItem] = (contagemItens[nomeItem] || 0) + qtd;
          }});
        }}

        const cpfLimpo = String(p.cpf_cliente || '').replace(/\\D/g, '');
        if (cpfLimpo) {{
          if (!pedidosPorCliente[cpfLimpo]) {{
            pedidosPorCliente[cpfLimpo] = {{ qtd: 0, gasto: 0 }};
          }}
          pedidosPorCliente[cpfLimpo].qtd += 1;
          pedidosPorCliente[cpfLimpo].gasto += valor;
        }}
      }});

      const ticketMedio = totalPedidos > 0 ? faturamentoTotal / totalPedidos : 0;
      const mediaItens = totalPedidos > 0 ? (totalItensVendidos / totalPedidos).toFixed(1) : 0;

      document.getElementById('resumo-kpi-pedidos').textContent = totalPedidos;
      document.getElementById('resumo-kpi-clientes').textContent = totalClientes;
      document.getElementById('resumo-kpi-ticket').textContent = formatarMoeda(ticketMedio);
      document.getElementById('resumo-kpi-faturamento').textContent = formatarMoeda(faturamentoTotal);
      document.getElementById('resumo-kpi-itens-vendidos').textContent = `${{totalItensVendidos}} itens vendidos`;

      document.getElementById('hero-pedidos-count-badge').textContent = `${{totalPedidos}} Pedidos`;
      document.getElementById('hero-faturamento-destaque').textContent = formatarMoeda(faturamentoTotal);
      document.getElementById('hero-total-taxas').textContent = formatarMoeda(totalTaxas);
      document.getElementById('hero-media-itens').textContent = `${{mediaItens}} itens/pedido`;

      // Barras de Modalidades
      const containerTipos = document.getElementById('modalidades-bars-container');
      if (containerTipos) {{
        const tiposOrdenados = Object.entries(contagemTipos).sort((a,b) => b[1] - a[1]);
        containerTipos.innerHTML = tiposOrdenados.map(([tipo, qtd]) => {{
          const perc = totalPedidos > 0 ? Math.round((qtd / totalPedidos) * 100) : 0;
          let cor = '#00D2FF';
          let label = tipo.toUpperCase();
          if (tipo.includes('mesa')) {{ cor = '#00FF66'; label = 'MESA'; }}
          else if (tipo.includes('delivery')) {{ cor = '#00D2FF'; label = 'DELIVERY'; }}
          else if (tipo.includes('balc')) {{ cor = '#FFB800'; label = 'BALCÃO'; }}

          return `
            <div>
              <div class="flex items-center justify-between text-xs mb-1">
                <span class="font-semibold text-white">${{label}}</span>
                <span class="font-mono-code text-[11px] text-[#94A3B8]">
                  ${{qtd}} pedidos <strong class="text-white">(${{perc}}%)</strong>
                </span>
              </div>
              <div class="w-full h-2 rounded-full bg-[#1B2028] overflow-hidden">
                <div class="h-full rounded-full transition-all duration-500" style="width: ${{perc}}%; background-color: ${{cor}}"></div>
              </div>
            </div>
          `;
        }}).join('');
      }}

      // Barras de Unidades
      const containerUnidades = document.getElementById('unidades-bars-container');
      if (containerUnidades) {{
        const unidsOrdenadas = Object.entries(contagemUnidades).sort((a,b) => b[1] - a[1]);
        const maxUnid = unidsOrdenadas[0]?.[1] || 1;
        document.getElementById('resumo-total-unidades-count').textContent = `${{unidsOrdenadas.length}} Unidades`;

        containerUnidades.innerHTML = unidsOrdenadas.map(([unid, qtd]) => {{
          const percBar = Math.round((qtd / maxUnid) * 100);
          const percTotal = totalPedidos > 0 ? Math.round((qtd / totalPedidos) * 100) : 0;
          return `
            <div>
              <div class="flex items-center justify-between text-xs mb-1">
                <span class="font-medium text-[#E2E8F0]">${{unid}}</span>
                <span class="font-mono-code text-[11px] text-[#00FF66] font-semibold">${{qtd}} ped (${{percTotal}}%)</span>
              </div>
              <div class="w-full h-1.5 rounded-full bg-[#1B2028] overflow-hidden">
                <div class="h-full bg-gradient-to-r from-[#00FF66] to-[#00D2FF] rounded-full transition-all duration-500" style="width: ${{percBar}}%"></div>
              </div>
            </div>
          `;
        }}).join('');
      }}

      // Top Itens Mais Vendidos
      const containerTopItens = document.getElementById('top-itens-container');
      if (containerTopItens) {{
        const topItens = Object.entries(contagemItens).sort((a,b) => b[1] - a[1]).slice(0, 6);
        const maxItem = topItens[0]?.[1] || 1;

        containerTopItens.innerHTML = topItens.map(([item, qtd], idx) => {{
          const perc = Math.round((qtd / maxItem) * 100);
          return `
            <div class="flex items-center gap-3 text-xs">
              <span class="w-5 font-mono-code text-[11px] text-[#00D2FF] font-bold">#${{idx + 1}}</span>
              <div class="flex-1">
                <div class="flex justify-between mb-1">
                  <span class="font-semibold text-white">${{item}}</span>
                  <span class="font-mono-code text-[#00D2FF]">${{qtd}} un</span>
                </div>
                <div class="w-full h-1.5 rounded-full bg-[#1B2028] overflow-hidden">
                  <div class="h-full bg-[#00D2FF] rounded-full" style="width: ${{perc}}%"></div>
                </div>
              </div>
            </div>
          `;
        }}).join('');
      }}

      // Top Clientes
      const containerTopClientes = document.getElementById('top-clientes-container');
      if (containerTopClientes) {{
        const topClientesCPFs = Object.entries(pedidosPorCliente).sort((a,b) => b[1].qtd - a[1].qtd).slice(0, 5);
        containerTopClientes.innerHTML = topClientesCPFs.map(([cpf, stats], idx) => {{
          const c = clientes.find(x => String(x.cpf).replace(/\\D/g, '') === cpf) || {{ nome: 'Cliente ' + cpf }};
          return `
            <div class="flex items-center justify-between p-2 rounded-lg bg-[#1B2028] border border-[#263040] text-xs hover:border-[#00D2FF]/40 transition">
              <div class="flex items-center gap-2">
                <span class="w-5 font-mono-code text-[11px] text-[#00FF66] font-bold">#${{idx + 1}}</span>
                <div>
                  <span class="font-semibold text-white block">${{c.nome}}</span>
                  <span class="text-[10px] font-mono-code text-[#94A3B8]">${{formatarCPF(cpf)}}</span>
                </div>
              </div>
              <div class="text-right">
                <span class="font-mono-code text-white font-bold block">${{stats.qtd}} pedidos</span>
                <span class="font-mono-code text-[#00FF66] text-[11px]">${{formatarMoeda(stats.gasto)}}</span>
              </div>
            </div>
          `;
        }}).join('');
      }}

      // Tabela de Pedidos Recentes
      const tbodyPedidos = document.getElementById('resumo-pedidos-tbody');
      if (tbodyPedidos) {{
        const ultimosPedidos = [...pedidos].reverse().slice(0, 6);
        tbodyPedidos.innerHTML = ultimosPedidos.map(p => {{
          const cpfLimpo = String(p.cpf_cliente || '').replace(/\\D/g, '');
          const c = clientes.find(x => String(x.cpf).replace(/\\D/g, '') === cpfLimpo);
          const nomeCliente = c ? c.nome : formatarCPF(cpfLimpo);
          const itensResumo = Array.isArray(p.itens) ? p.itens.map(i => `${{i.quantidade}}x ${{i.item}}`).join(', ') : 'N/D';

          let tipoBadge = 'bg-[#1B2028] text-[#94A3B8]';
          if (p.tipo === 'mesa') tipoBadge = 'bg-[#00FF66]/20 text-[#00FF66] border border-[#00FF66]/30';
          else if (p.tipo === 'delivery') tipoBadge = 'bg-[#00D2FF]/20 text-[#00D2FF] border border-[#00D2FF]/30';
          else if (p.tipo === 'balcão') tipoBadge = 'bg-[#FFB800]/20 text-[#FFB800] border border-[#FFB800]/30';

          return `
            <tr class="hover:bg-[#1B2028]/70 transition">
              <td class="py-2.5 px-3 font-mono-code text-[#00D2FF]">#${{p.id}}</td>
              <td class="py-2.5 px-3 font-medium text-white">${{nomeCliente}}</td>
              <td class="py-2.5 px-3 text-[#94A3B8]">${{p.unidade || 'Matriz'}}</td>
              <td class="py-2.5 px-3">
                <span class="text-[10px] px-2 py-0.5 rounded-full capitalize font-semibold ${{tipoBadge}}">
                  ${{p.tipo || 'Geral'}}
                </span>
              </td>
              <td class="py-2.5 px-3 text-[#94A3B8] max-w-xs truncate" title="${{itensResumo}}">
                ${{itensResumo}}
              </td>
              <td class="py-2.5 px-3 font-mono-code text-[#00FF66] font-semibold">${{formatarMoeda(p.total)}}</td>
              <td class="py-2.5 px-3 font-mono-code text-[#64748B] text-[11px]">${{p.data_hora || 'N/D'}}</td>
            </tr>
          `;
        }}).join('');
      }}
    }}

    /* ==========================================================================
       5. TELA 2: GESTÃO DE CLIENTES & BUSCA RIGOROSA
       ========================================================================== */
    function atualizarSelectBairrosClientes(clientes) {{
      const select = document.getElementById('clientes-filter-bairro');
      if (!select) return;
      const valorAtual = select.value;

      const contagem = {{}};
      clientes.forEach(c => {{
        const b = (c.bairro || 'Outros').trim();
        contagem[b] = (contagem[b] || 0) + 1;
      }});

      const bairrosOrdenados = Object.keys(contagem).sort();
      select.innerHTML = '<option value="">Todos os Bairros</option>';
      bairrosOrdenados.forEach(b => {{
        const opt = document.createElement('option');
        opt.value = b;
        opt.textContent = `${{b}} (${{contagem[b]}})`;
        if (b.toLowerCase() === valorAtual.toLowerCase()) opt.selected = true;
        select.appendChild(opt);
      }});
    }}

    function obterClientesFiltrados() {{
      const clientes = obterClientesAtuais();
      const pedidos = obterPedidosAtuais();

      const pedidosPorCPF = {{}};
      pedidos.forEach(p => {{
        const cpfLimpo = String(p.cpf_cliente || '').replace(/\\D/g, '');
        pedidosPorCPF[cpfLimpo] = (pedidosPorCPF[cpfLimpo] || 0) + 1;
      }});

      const termoRaw = document.getElementById('clientes-search-input')?.value || '';
      const termoNorm = normalizarTexto(termoRaw);
      const termoNumerico = termoRaw.replace(/\\D/g, '');

      const filtroBairro = document.getElementById('clientes-filter-bairro')?.value || '';
      const filtroPedidos = document.getElementById('clientes-filter-pedidos')?.value || 'todos';
      const filtroPromocoes = document.getElementById('clientes-filter-promocoes')?.value || 'todos';

      return clientes.filter(c => {{
        const cpfRaw = String(c.cpf || '').replace(/\\D/g, '');
        const cpfFmt = formatarCPF(cpfRaw).toLowerCase();
        const nomeNorm = normalizarTexto(c.nome);
        const telRaw = String(c.telefone || '').replace(/\\D/g, '');
        const telFmt = formatarTelefone(c.telefone).toLowerCase();
        const bairroNorm = normalizarTexto(c.bairro);

        // BUSCA POR NOME, TELEFONE OU CPF (COM SUPORTE A DÍGITOS E ACENTOS)
        if (termoNorm) {{
          const matchNome = nomeNorm.includes(termoNorm);
          const matchCPF = (termoNumerico.length > 0 && cpfRaw.includes(termoNumerico)) || cpfFmt.includes(termoNorm);
          const matchTel = (termoNumerico.length > 0 && telRaw.includes(termoNumerico)) || telFmt.includes(termoNorm);
          const matchBairro = bairroNorm.includes(termoNorm);

          if (!matchNome && !matchCPF && !matchTel && !matchBairro) {{
            return false;
          }}
        }}

        // Filtro Bairro
        if (filtroBairro && String(c.bairro || '').toLowerCase() !== filtroBairro.toLowerCase()) {{
          return false;
        }}

        // Filtro Histórico de Pedidos
        const qtdPed = pedidosPorCPF[cpfRaw] || 0;
        if (filtroPedidos === 'com_pedidos' && qtdPed === 0) return false;
        if (filtroPedidos === 'sem_pedidos' && qtdPed > 0) return false;

        // Filtro Promoções
        if (filtroPromocoes === 'sim' && !c.aceita_promocoes) return false;
        if (filtroPromocoes === 'nao' && c.aceita_promocoes) return false;

        return true;
      }});
    }}

    function aplicarFiltrosClientes() {{
      renderizarTabelaClientes();
    }}

    function limparFiltrosClientes() {{
      const search = document.getElementById('clientes-search-input');
      const bairro = document.getElementById('clientes-filter-bairro');
      const ped = document.getElementById('clientes-filter-pedidos');
      const prom = document.getElementById('clientes-filter-promocoes');

      if (search) search.value = '';
      if (bairro) bairro.value = '';
      if (ped) ped.value = 'todos';
      if (prom) prom.value = 'todos';

      aplicarFiltrosClientes();
    }}

    function renderizarTabelaClientes() {{
      const filtrados = obterClientesFiltrados();
      const todosClientes = obterClientesAtuais();
      const pedidos = obterPedidosAtuais();

      const mapaPedidos = {{}};
      pedidos.forEach(p => {{
        const cpf = String(p.cpf_cliente || '').replace(/\\D/g, '');
        if (!mapaPedidos[cpf]) {{
          mapaPedidos[cpf] = {{ qtd: 0, total: 0 }};
        }}
        mapaPedidos[cpf].qtd += 1;
        mapaPedidos[cpf].total += Number(p.total || 0);
      }});

      const badgeCount = document.getElementById('clientes-count-badge');
      const filtroCount = document.getElementById('clientes-filtro-contador');
      const totalBase = document.getElementById('clientes-total-base');
      const navBadge = document.getElementById('nav-badge-total-clientes');

      if (badgeCount) badgeCount.textContent = filtrados.length;
      if (filtroCount) filtroCount.textContent = filtrados.length;
      if (totalBase) totalBase.textContent = todosClientes.length;
      if (navBadge) navBadge.textContent = todosClientes.length;

      const tbody = document.getElementById('clientes-table-tbody');
      const emptyState = document.getElementById('clientes-empty-state');
      if (!tbody) return;

      if (filtrados.length === 0) {{
        tbody.innerHTML = '';
        emptyState.classList.remove('hidden');
        return;
      }}

      emptyState.classList.add('hidden');

      tbody.innerHTML = filtrados.map((c, idx) => {{
        const cpfLimpo = String(c.cpf || '').replace(/\\D/g, '');
        const nomes = String(c.nome || 'Cliente').trim().split(' ');
        const iniciais = (nomes[0][0] + (nomes.length > 1 ? nomes[nomes.length - 1][0] : '')).toUpperCase();
        const telLimpo = String(c.telefone || '').replace(/\\D/g, '');

        const pedStats = mapaPedidos[cpfLimpo] || {{ qtd: 0, total: 0 }};

        return `
          <tr class="hover:bg-[#1B2028]/80 transition group">
            <td class="py-2.5 px-3 font-mono-code text-[#64748B]">${{idx + 1}}</td>
            <td class="py-2.5 px-3">
              <div class="flex items-center gap-2">
                <div class="w-7 h-7 rounded-lg bg-[#1B2028] border border-[#263040] text-[#00D2FF] flex items-center justify-center font-bold text-[10px] shrink-0">
                  ${{iniciais}}
                </div>
                <div>
                  <button onclick="visualizarCliente('${{cpfLimpo}}')" class="font-medium text-white hover:text-[#00D2FF] text-left block leading-tight">
                    ${{c.nome}}
                  </button>
                  ${{pedStats.qtd > 0 
                    ? `<span class="text-[9px] font-mono-code px-1 py-0.2 rounded bg-[#00FF66]/15 text-[#00FF66]">Cliente Ativo</span>` 
                    : `<span class="text-[9px] text-[#64748B]">Sem compras</span>`
                  }}
                </div>
              </div>
            </td>
            <td class="py-2.5 px-3 font-mono-code text-[#94A3B8]">
              <span class="hover:text-[#00D2FF] cursor-pointer" onclick="copiarTexto('${{cpfLimpo}}', 'CPF copiado!')" title="Clique para copiar">
                ${{formatarCPF(cpfLimpo)}}
              </span>
            </td>
            <td class="py-2.5 px-3 font-mono-code text-[#E2E8F0]">
              <div class="flex items-center gap-1.5">
                <span>${{formatarTelefone(c.telefone)}}</span>
                ${{telLimpo.length >= 10 ? `
                  <a href="https://wa.me/55${{telLimpo}}" target="_blank" rel="noopener" title="Abrir WhatsApp" class="text-[#00FF66] opacity-70 hover:opacity-100 transition">
                    <svg class="w-3.5 h-3.5" fill="currentColor" viewBox="0 0 24 24"><path d="M.057 24l1.687-6.163c-1.041-1.804-1.588-3.849-1.587-5.946.003-6.556 5.338-11.891 11.893-11.891 3.181.001 6.167 1.24 8.413 3.488 2.245 2.248 3.481 5.236 3.48 8.414-.003 6.557-5.338 11.892-11.893 11.892-1.99-.001-3.951-.5-5.688-1.448l-6.305 1.654zm6.597-3.807c1.676.995 3.276 1.591 5.392 1.592 5.448 0 9.886-4.434 9.889-9.885.002-5.462-4.415-9.89-9.881-9.892-5.452 0-9.887 4.434-9.889 9.884-.001 2.225.651 3.891 1.746 5.634l-.999 3.648 3.742-.981z"/></svg>
                  </a>
                ` : ''}}
              </div>
            </td>
            <td class="py-2.5 px-3 text-[#94A3B8]">
              <span class="inline-flex items-center gap-1 px-2 py-0.5 rounded bg-[#1B2028] border border-[#263040] text-[11px]">
                ${{c.bairro || 'N/A'}}
              </span>
            </td>
            <td class="py-2.5 px-3">
              ${{pedStats.qtd > 0 
                ? `<span class="font-mono-code font-bold text-white">${{pedStats.qtd}} ped</span> <span class="text-[10px] text-[#00FF66] font-mono-code">(${{formatarMoeda(pedStats.total)}})</span>`
                : `<span class="text-[#64748B] text-[11px]">Nenhum pedido</span>`
              }}
            </td>
            <td class="py-2.5 px-3">
              ${{c.aceita_promocoes 
                ? `<span class="inline-flex items-center gap-1 px-2 py-0.5 rounded-full text-[10px] font-semibold bg-[#00FF66]/15 text-[#00FF66] border border-[#00FF66]/30">
                     <span class="w-1.5 h-1.5 rounded-full bg-[#00FF66]"></span>
                     Opt-in
                   </span>` 
                : `<span class="inline-flex items-center px-2 py-0.5 rounded-full text-[10px] font-medium bg-[#263040] text-[#94A3B8]">
                     Não
                   </span>`
              }}
            </td>
            <td class="py-2.5 px-3 font-mono-code text-[#64748B] text-[11px]">
              ${{c.cadastrado_em || 'N/D'}}
            </td>
            <td class="py-2.5 px-3 text-right">
              <div class="flex items-center justify-end gap-1">
                <button onclick="visualizarCliente('${{cpfLimpo}}')" title="Visualizar histórico completo do cliente" class="p-1.5 rounded hover:bg-[#00D2FF]/20 text-[#00D2FF] transition">
                  <svg class="w-3.5 h-3.5" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" d="M15 12a3 3 0 11-6 0 3 3 0 016 0z"/><path stroke-linecap="round" stroke-linejoin="round" d="M2.458 12C3.732 7.943 7.523 5 12 5c4.478 0 8.268 2.943 9.542 7-1.274 4.057-5.064 7-9.542 7-4.477 0-8.268-2.943-9.542-7z"/></svg>
                </button>
                <button onclick="abrirModalEditar('${{cpfLimpo}}')" title="Editar dados cadastrais" class="p-1.5 rounded hover:bg-[#263040] text-[#E2E8F0] transition">
                  <svg class="w-3.5 h-3.5" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" d="M11 5H6a2 2 0 00-2 2v11a2 2 0 002 2h11a2 2 0 002-2v-5m-1.414-9.414a2 2 0 112.828 2.828L11.828 15H9v-2.828l8.586-8.586z"/></svg>
                </button>
                <button onclick="abrirModalExcluir('${{cpfLimpo}}')" title="Excluir cadastro" class="p-1.5 rounded hover:bg-[#FF3838]/20 text-[#FF3838] transition">
                  <svg class="w-3.5 h-3.5" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" d="M19 7l-.867 12.142A2 2 0 0116.138 21H7.862a2 2 0 01-1.995-1.858L5 7m5 4v6m4-6v6m1-10V4a1 1 0 00-1-1h-4a1 1 0 00-1 1v3M4 7h16"/></svg>
                </button>
              </div>
            </td>
          </tr>
        `;
      }}).join('');
    }}

    /* ==========================================================================
       6. MODAL: VISUALIZAR CLIENTE
       ========================================================================== */
    function visualizarCliente(cpfLimpo) {{
      const clientes = obterClientesAtuais();
      const pedidos = obterPedidosAtuais();

      const cliente = clientes.find(c => String(c.cpf).replace(/\\D/g, '') === cpfLimpo);
      if (!cliente) return;

      const pedidosDoCliente = pedidos.filter(p => String(p.cpf_cliente || '').replace(/\\D/g, '') === cpfLimpo);

      const nomes = String(cliente.nome || 'Cliente').trim().split(' ');
      const iniciais = (nomes[0][0] + (nomes.length > 1 ? nomes[nomes.length - 1][0] : '')).toUpperCase();

      document.getElementById('vis-avatar').textContent = iniciais;
      document.getElementById('vis-nome').textContent = cliente.nome;
      document.getElementById('vis-cpf').textContent = formatarCPF(cliente.cpf);
      document.getElementById('vis-bairro').textContent = cliente.bairro || 'Não informado';
      document.getElementById('vis-telefone').textContent = formatarTelefone(cliente.telefone);
      document.getElementById('vis-fonte').textContent = cliente.fonte || 'salão';
      document.getElementById('vis-cadastrado-em').textContent = cliente.cadastrado_em || 'N/D';

      const promoBadge = document.getElementById('vis-promo-badge');
      const promoTxt = document.getElementById('vis-promo-txt');
      if (cliente.aceita_promocoes) {{
        promoBadge.textContent = 'Opt-in WhatsApp';
        promoBadge.className = 'text-[10px] px-1.5 py-0.2 rounded font-semibold bg-[#00FF66]/20 text-[#00FF66] border border-[#00FF66]/30';
        promoTxt.textContent = 'Autorizado';
        promoTxt.className = 'text-[#00FF66] ml-1 font-semibold';
      }} else {{
        promoBadge.textContent = 'Apenas Pedidos';
        promoBadge.className = 'text-[10px] px-1.5 py-0.2 rounded font-semibold bg-[#263040] text-[#94A3B8]';
        promoTxt.textContent = 'Não autorizado';
        promoTxt.className = 'text-[#94A3B8] ml-1 font-semibold';
      }}

      const telNumeros = String(cliente.telefone || '').replace(/\\D/g, '');
      const waLink = document.getElementById('vis-whatsapp-link');
      if (telNumeros.length >= 10) {{
        waLink.href = `https://wa.me/55${{telNumeros}}`;
        waLink.classList.remove('hidden');
      }} else {{
        waLink.classList.add('hidden');
      }}

      const totalGasto = pedidosDoCliente.reduce((acc, p) => acc + Number(p.total || 0), 0);
      const ticketCliente = pedidosDoCliente.length > 0 ? totalGasto / pedidosDoCliente.length : 0;

      document.getElementById('vis-metric-pedidos').textContent = pedidosDoCliente.length;
      document.getElementById('vis-metric-consumo').textContent = formatarMoeda(totalGasto);
      document.getElementById('vis-metric-ticket').textContent = formatarMoeda(ticketCliente);

      const containerPedidos = document.getElementById('vis-pedidos-container');
      document.getElementById('vis-pedidos-count-label').textContent = `${{pedidosDoCliente.length}} pedido(s)`;

      if (pedidosDoCliente.length === 0) {{
        containerPedidos.innerHTML = `
          <div class="p-4 rounded-lg bg-[#1B2028] text-center text-[#94A3B8] text-xs">
            Nenhum pedido registrado para este CPF no momento.
          </div>
        `;
      }} else {{
        containerPedidos.innerHTML = pedidosDoCliente.map(p => {{
          const itensHtml = Array.isArray(p.itens) ? p.itens.map(i => `
            <div class="flex justify-between text-[11px] text-[#94A3B8]">
              <span>${{i.quantidade}}x ${{i.item}}</span>
              <span class="font-mono-code">${{formatarMoeda(i.quantidade * i.preco_unitario)}}</span>
            </div>
          `).join('') : '';

          return `
            <div class="p-2.5 rounded-lg bg-[#1B2028] border border-[#263040] text-xs">
              <div class="flex items-center justify-between pb-1 mb-1 border-b border-[#263040]/50">
                <div class="flex items-center gap-2">
                  <span class="font-mono-code font-bold text-[#00D2FF]">Pedido #${{p.id}}</span>
                  <span class="px-1.5 py-0.2 rounded text-[10px] uppercase font-semibold bg-[#263040] text-[#E2E8F0]">${{p.tipo || 'Geral'}}</span>
                  <span class="text-[11px] text-[#94A3B8]">${{p.unidade || ''}}</span>
                </div>
                <span class="font-mono-code text-[#64748B] text-[10px]">${{p.data_hora || ''}}</span>
              </div>
              <div class="space-y-0.5 my-1.5">
                ${{itensHtml}}
              </div>
              <div class="flex justify-between pt-1 border-t border-[#263040]/50 text-xs">
                <span class="text-[#94A3B8]">Subtotal: ${{formatarMoeda(p.subtotal)}} | Taxa: ${{formatarMoeda(p.taxa)}}</span>
                <span class="font-mono-code font-bold text-[#00FF66]">Total: ${{formatarMoeda(p.total)}}</span>
              </div>
            </div>
          `;
        }}).join('');
      }}

      document.getElementById('vis-btn-editar').onclick = function() {{
        fecharModalVisualizar();
        abrirModalEditar(cpfLimpo);
      }};

      document.getElementById('modal-visualizar').classList.remove('hidden');
    }}

    function fecharModalVisualizar() {{
      document.getElementById('modal-visualizar').classList.add('hidden');
    }}

    /* ==========================================================================
       7. MODAL: ADICIONAR CLIENTE (GRAVAÇÃO DIRETA NO DISCO)
       ========================================================================== */
    function abrirModalAdicionarCliente() {{
      document.getElementById('form-novo-cliente').reset();
      document.getElementById('add-cpf-badge').textContent = 'Aguardando';
      document.getElementById('add-cpf-badge').className = 'text-[10px] font-mono-code px-1.5 py-0.2 rounded bg-[#1B2028] text-[#94A3B8]';
      document.getElementById('add-cpf-error').classList.add('hidden');
      document.getElementById('modal-adicionar').classList.remove('hidden');
      setTimeout(() => document.getElementById('add-nome').focus(), 80);
    }}

    function fecharModalAdicionarCliente() {{
      document.getElementById('modal-adicionar').classList.add('hidden');
    }}

    async function salvarNovoCliente(event) {{
      event.preventDefault();

      const nome = document.getElementById('add-nome').value.trim();
      const cpfRaw = document.getElementById('add-cpf').value.trim();
      const telefone = document.getElementById('add-telefone').value.trim();
      const bairro = document.getElementById('add-bairro').value.trim();
      const fonte = document.getElementById('add-fonte').value;
      const promocoes = document.getElementById('add-promocoes').checked;

      const cpfLimpo = validarCPF(cpfRaw);
      if (!cpfLimpo) {{
        mostrarToast("CPF inválido! Por favor, informe um CPF correto.", "error");
        document.getElementById('add-cpf').focus();
        return;
      }}

      const clientes = [...obterClientesAtuais()];
      if (clientes.some(c => String(c.cpf).replace(/\\D/g, '') === cpfLimpo)) {{
        mostrarToast("Erro: Já existe um cliente cadastrado com este CPF!", "error");
        return;
      }}

      const now = new Date();
      const dia = String(now.getDate()).padStart(2, '0');
      const mes = String(now.getMonth() + 1).padStart(2, '0');
      const ano = now.getFullYear();
      const hora = String(now.getHours()).padStart(2, '0');
      const min = String(now.getMinutes()).padStart(2, '0');
      const seg = String(now.getSeconds()).padStart(2, '0');
      const cadastradoEm = `${{dia}}/${{mes}}/${{ano}} ${{hora}}:${{min}}:${{seg}}`;

      const novo = {{
        nome: nome,
        telefone: telefone.replace(/\\D/g, ''),
        bairro: bairro,
        cpf: cpfLimpo,
        fonte: fonte || "salão",
        aceita_promocoes: promocoes,
        cadastrado_em: cadastradoEm
      }};

      clientes.push(novo);
      const gravou = await salvarClientesBase(clientes);

      fecharModalAdicionarCliente();
      if (gravou) {{
        mostrarToast(`Cliente ${{nome}} gravado no arquivo clientes.json!`, "success");
      }} else {{
        mostrarToast(`Cliente ${{nome}} gravado no cache local!`, "info");
      }}
    }}

    /* ==========================================================================
       8. MODAL: EDITAR CLIENTE (GRAVAÇÃO DIRETA NO DISCO)
       ========================================================================== */
    function abrirModalEditar(cpfLimpo) {{
      const clientes = obterClientesAtuais();
      const cliente = clientes.find(c => String(c.cpf).replace(/\\D/g, '') === cpfLimpo);
      if (!cliente) return;

      document.getElementById('edit-cpf-original').value = cpfLimpo;
      document.getElementById('edit-nome').value = cliente.nome || '';
      document.getElementById('edit-cpf-display').value = formatarCPF(cpfLimpo);
      document.getElementById('edit-telefone').value = formatarTelefone(cliente.telefone);
      document.getElementById('edit-bairro').value = cliente.bairro || '';
      document.getElementById('edit-fonte').value = cliente.fonte || 'salão';
      document.getElementById('edit-aceita-promocoes').checked = !!cliente.aceita_promocoes;

      document.getElementById('modal-editar').classList.remove('hidden');
    }}

    function fecharModalEditar() {{
      document.getElementById('modal-editar').classList.add('hidden');
    }}

    async function salvarEdicaoCliente(event) {{
      event.preventDefault();
      const cpfLimpo = document.getElementById('edit-cpf-original').value;
      const clientes = [...obterClientesAtuais()];
      const index = clientes.findIndex(c => String(c.cpf).replace(/\\D/g, '') === cpfLimpo);
      if (index === -1) return;

      clientes[index].nome = document.getElementById('edit-nome').value.trim();
      clientes[index].telefone = document.getElementById('edit-telefone').value.trim().replace(/\\D/g, '');
      clientes[index].bairro = document.getElementById('edit-bairro').value.trim();
      clientes[index].fonte = document.getElementById('edit-fonte').value;
      clientes[index].aceita_promocoes = document.getElementById('edit-aceita-promocoes').checked;

      const gravou = await salvarClientesBase(clientes);
      fecharModalEditar();
      if (gravou) {{
        mostrarToast(`Cliente ${{clientes[index].nome}} atualizado no arquivo clientes.json!`, "success");
      }} else {{
        mostrarToast(`Cliente ${{clientes[index].nome}} atualizado no cache local!`, "info");
      }}
    }}

    /* ==========================================================================
       9. MODAL: EXCLUIR CLIENTE (GRAVAÇÃO DIRETA NO DISCO)
       ========================================================================== */
    let clienteParaExcluir = null;

    function abrirModalExcluir(cpfLimpo) {{
      const clientes = obterClientesAtuais();
      const cliente = clientes.find(c => String(c.cpf).replace(/\\D/g, '') === cpfLimpo);
      if (!cliente) return;

      clienteParaExcluir = cliente;
      document.getElementById('excluir-cliente-nome').textContent = cliente.nome;
      document.getElementById('excluir-cliente-cpf').textContent = formatarCPF(cliente.cpf);

      document.getElementById('btn-confirmar-exclusao').onclick = async function() {{
        await executarExclusao();
      }};

      document.getElementById('modal-excluir').classList.remove('hidden');
    }}

    function fecharModalExcluir() {{
      document.getElementById('modal-excluir').classList.add('hidden');
      clienteParaExcluir = null;
    }}

    async function executarExclusao() {{
      if (!clienteParaExcluir) return;
      let clientes = [...obterClientesAtuais()];
      const cpfAlvo = String(clienteParaExcluir.cpf).replace(/\\D/g, '');
      clientes = clientes.filter(c => String(c.cpf).replace(/\\D/g, '') !== cpfAlvo);

      const gravou = await salvarClientesBase(clientes);
      fecharModalExcluir();
      if (gravou) {{
        mostrarToast("Cliente removido do arquivo clientes.json!", "info");
      }} else {{
        mostrarToast("Cliente removido do cache local!", "info");
      }}
    }}

    /* ==========================================================================
       10. NOTIFICAÇÕES TOAST & INICIALIZAÇÃO
       ========================================================================== */
    function copiarTexto(texto, msg) {{
      navigator.clipboard.writeText(texto).then(() => {{
        mostrarToast(msg, "info");
      }});
    }}

    function mostrarToast(mensagem, tipo = 'info') {{
      const container = document.getElementById('toast-container');
      if (!container) return;

      const toast = document.createElement('div');
      let borderGlow = 'border-[#00D2FF] shadow-[0_0_12px_rgba(0,210,255,0.3)]';
      let iconSvg = `<svg class="w-4 h-4 text-[#00D2FF]" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" d="M13 16h-1v-4h-1m1-4h.01M21 12a9 9 0 11-18 0 9 9 0 0118 0z"/></svg>`;

      if (tipo === 'success') {{
        borderGlow = 'border-[#00FF66] shadow-[0_0_12px_rgba(0,255,102,0.3)]';
        iconSvg = `<svg class="w-4 h-4 text-[#00FF66]" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" d="M5 13l4 4L19 7"/></svg>`;
      }} else if (tipo === 'error') {{
        borderGlow = 'border-[#FF3838] shadow-[0_0_12px_rgba(255,56,56,0.3)]';
        iconSvg = `<svg class="w-4 h-4 text-[#FF3838]" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" d="M6 18L18 6M6 6l12 12"/></svg>`;
      }}

      toast.className = `p-3 rounded-xl bg-[#161B24] border ${{borderGlow}} text-white text-xs flex items-center gap-2.5 transition-all duration-300 transform translate-y-2 opacity-0 pointer-events-auto shadow-xl`;
      toast.innerHTML = `
        <div class="shrink-0">${{iconSvg}}</div>
        <span class="flex-1 font-medium leading-tight">${{mensagem}}</span>
      `;

      container.appendChild(toast);

      setTimeout(() => toast.classList.remove('translate-y-2', 'opacity-0'), 10);
      setTimeout(() => {{
        toast.classList.add('opacity-0', 'translate-y-2');
        setTimeout(() => toast.remove(), 300);
      }}, 3500);
    }}

    function atualizarTudo() {{
      const clientes = obterClientesAtuais();
      atualizarSelectBairrosClientes(clientes);
      atualizarTelaResumo();
      renderizarTabelaClientes();
    }}

    // Inicialização ao carregar o DOM
    document.addEventListener('DOMContentLoaded', () => {{
      sincronizarComServidor(false);
    }});
  </script>
</body>
</html>
'''

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(html_content)

print("index.html atualizado e gerado com sucesso!")
