# -*- coding: utf-8 -*-
"""
Script gerador do index.html para o Apex Gourmet
Integrando spec.md, DESIGN.md (Paleta: Rosa, Roxo, Amarelo e Laranja), clientes.json, pedidos.json e servidor de sincronização em disco
"""
import json
import os

with open('clientes.json', 'r', encoding='utf-8') as f:
    clientes_data = json.load(f)

with open('pedidos.json', 'r', encoding='utf-8') as f:
    pedidos_data = json.load(f)

clientes_json_str = json.dumps(clientes_data, ensure_ascii=False, separators=(',', ':'))
pedidos_json_str = json.dumps(pedidos_data, ensure_ascii=False, separators=(',', ':'))

html_content = f'''<!DOCTYPE html>
<html lang="pt-BR">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=5.0">
  <title>Apex Gourmet — Resumo & Gestão de Clientes</title>
  
  <!-- Fontes do Design System: Plus Jakarta Sans & Inter -->
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap" rel="stylesheet">
  
  <!-- Tailwind CSS CDN com Paleta Oficial: Rosa, Roxo, Amarelo e Laranja -->
  <script src="https://cdn.tailwindcss.com"></script>
  <script>
    tailwind.config = {{
      theme: {{
        extend: {{
          colors: {{
            brand: {{
              primary: '#EC4899', // Rosa Vibrante (Pink 500)
              'primary-hover': '#DB2777', // Rosa 600
              'primary-subtle': '#FCE7F3', // Rosa 100
              secondary: '#1E1035', // Roxo Noturno Profundo
              'secondary-surface': '#2D164D', // Superfície Violeta
            }},
            accent: {{
              pink: '#EC4899', // Rosa
              'pink-subtle': '#FCE7F3',
              purple: '#8B5CF6', // Roxo / Violeta
              'purple-subtle': '#EDE9FE',
              yellow: '#EAB308', // Amarelo Dourado
              'yellow-subtle': '#FEF9C3',
              orange: '#F97316', // Laranja Tangerina
              'orange-subtle': '#FFEDD5',
              amber: '#EAB308',
              lime: '#10B981',
              blue: '#8B5CF6'
            }},
            surface: {{
              canvas: '#FAF7FD', // Fundo Neutro Lavanda Suave
              card: '#FFFFFF',
              muted: '#F5EEFB',
            }},
            border: {{
              subtle: '#F3E8FF',
              default: '#E9D5FF',
              strong: '#D8B4FE',
            }}
          }},
          fontFamily: {{
            sans: ['"Plus Jakarta Sans"', 'Inter', '-apple-system', 'sans-serif'],
          }},
          boxShadow: {{
            'apex-1': '0 1px 3px 0 rgba(30, 16, 53, 0.05), 0 1px 2px -1px rgba(30, 16, 53, 0.05)',
            'apex-2': '0 4px 6px -1px rgba(30, 16, 53, 0.07), 0 2px 4px -2px rgba(30, 16, 53, 0.05)',
            'apex-3': '0 10px 15px -3px rgba(30, 16, 53, 0.08), 0 4px 6px -4px rgba(30, 16, 53, 0.04)',
            'apex-4': '0 20px 25px -5px rgba(30, 16, 53, 0.10), 0 8px 10px -6px rgba(30, 16, 53, 0.05)',
          }},
          borderRadius: {{
            'lg': '14px',
            'xl': '20px',
          }}
        }}
      }}
    }}
  </script>

  <!-- Tokens CSS Custom Properties e Classes da Paleta (DESIGN.md) -->
  <style>
    :root {{
      --color-brand-primary: #EC4899;
      --color-brand-primary-hover: #DB2777;
      --color-brand-primary-subtle: #FCE7F3;
      --color-brand-secondary: #1E1035;
      --color-brand-secondary-surface: #2D164D;
      --color-surface-canvas: #FAF7FD;
      --color-surface-card: #FFFFFF;
      --color-surface-muted: #F5EEFB;
      --color-accent-pink: #EC4899;
      --color-accent-purple: #8B5CF6;
      --color-accent-yellow: #EAB308;
      --color-accent-orange: #F97316;
      --radius-lg: 14px;
    }}

    body {{
      font-family: 'Plus Jakarta Sans', 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
      font-feature-settings: "cv02", "cv03", "cv04", "cv11";
      background-color: var(--color-surface-canvas);
      color: #1E1035;
      overflow-x: hidden;
    }}

    .tnum {{
      font-feature-settings: "tnum";
      font-variant-numeric: tabular-nums;
    }}

    /* 4 Accent Tabs: Rosa, Roxo, Amarelo e Laranja */
    .apex-card--accent-pink {{ position: relative; }}
    .apex-card--accent-pink::before {{
      content: ""; position: absolute; top: 0; left: 0; width: 6px; height: 100%;
      background-color: var(--color-accent-pink);
      border-top-left-radius: var(--radius-lg); border-bottom-left-radius: var(--radius-lg);
    }}

    .apex-card--accent-purple {{ position: relative; }}
    .apex-card--accent-purple::before {{
      content: ""; position: absolute; top: 0; left: 0; width: 6px; height: 100%;
      background-color: var(--color-accent-purple);
      border-top-left-radius: var(--radius-lg); border-bottom-left-radius: var(--radius-lg);
    }}

    .apex-card--accent-yellow {{ position: relative; }}
    .apex-card--accent-yellow::before {{
      content: ""; position: absolute; top: 0; left: 0; width: 6px; height: 100%;
      background-color: var(--color-accent-yellow);
      border-top-left-radius: var(--radius-lg); border-bottom-left-radius: var(--radius-lg);
    }}

    .apex-card--accent-orange {{ position: relative; }}
    .apex-card--accent-orange::before {{
      content: ""; position: absolute; top: 0; left: 0; width: 6px; height: 100%;
      background-color: var(--color-accent-orange);
      border-top-left-radius: var(--radius-lg); border-bottom-left-radius: var(--radius-lg);
    }}

    /* Custom Scrollbar com Toque Violeta */
    ::-webkit-scrollbar {{ width: 6px; height: 6px; }}
    ::-webkit-scrollbar-track {{ background: #F5EEFB; }}
    ::-webkit-scrollbar-thumb {{ background: #D8B4FE; border-radius: 9999px; }}
    ::-webkit-scrollbar-thumb:hover {{ background: #A855F7; }}

    .screen-view {{
      transition: opacity 0.2s ease-in-out;
    }}
  </style>

  <!-- Dados Embarcados dos Arquivos JSON -->
  <script id="initialClientesData" type="application/json">{clientes_json_str}</script>
  <script id="initialPedidosData" type="application/json">{pedidos_json_str}</script>
</head>
<body class="min-h-screen flex antialiased selection:bg-brand-primary selection:text-white bg-surface-canvas">

  <!-- Mobile Drawer Overlay -->
  <div id="sidebarOverlay" class="fixed inset-0 bg-slate-950/70 z-40 hidden transition-opacity duration-300 backdrop-blur-xs lg:hidden" onclick="toggleSidebar()"></div>

  <!-- ================= 1. SIDEBAR ESTRUTURAL (260px - Roxo Noturno #1E1035) ================= -->
  <aside id="mainSidebar" class="fixed top-0 bottom-0 left-0 w-[260px] bg-brand-secondary text-white z-50 flex flex-col transition-transform duration-300 -translate-x-full lg:translate-x-0 border-r border-purple-950/60 shadow-xl lg:shadow-none">
    
    <!-- 1.1 Brand Header -->
    <div class="h-16 px-5 flex items-center justify-between border-b border-purple-900/40 bg-purple-950/50 shrink-0">
      <div class="flex items-center space-x-3">
        <!-- Logo ícone degradê Rosa -> Roxo -> Laranja -->
        <div class="w-10 h-10 rounded-xl bg-gradient-to-br from-pink-500 via-purple-600 to-orange-500 flex items-center justify-center shadow-lg shadow-pink-950/40 text-white font-black text-xl shrink-0">
          <svg class="w-5 h-5 text-white" fill="none" stroke="currentColor" viewBox="0 0 24 24">
            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 6.253v13m0-13C10.832 5.477 9.246 5 7.5 5S4.168 5.477 3 6.253v13C4.168 18.477 5.754 18 7.5 18s3.332.477 4.5 1.253m0-13C13.168 5.477 14.754 5 16.5 5c1.747 0 3.332.477 4.5 1.253v13C19.832 18.477 18.247 18 16.5 18c-1.746 0-3.332.477-4.5 1.253"></path>
          </svg>
        </div>
        <div class="min-w-0">
          <span class="text-sm font-bold tracking-tight text-white block leading-tight truncate">Apex Gourmet</span>
          <span class="text-[10px] font-semibold tracking-wider text-pink-400 uppercase">Restaurante & Delivery</span>
        </div>
      </div>
      <button onclick="toggleSidebar()" class="lg:hidden text-purple-300 hover:text-white p-1 rounded-lg">
        <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M6 18L18 6M6 6l12 12"/></svg>
      </button>
    </div>

    <!-- 1.2 User Profile Box (Ref 02 com Acento Laranja / Amarelo) -->
    <div class="p-3.5 mx-3 my-3 rounded-xl bg-brand-secondary-surface/90 border border-purple-800/40 flex items-center space-x-3 shrink-0">
      <div class="relative shrink-0">
        <div class="w-10 h-10 rounded-full bg-gradient-to-tr from-orange-500 to-pink-500 flex items-center justify-center text-white font-bold text-xs shadow-md">
          RO
        </div>
        <span class="absolute bottom-0 right-0 w-3 h-3 rounded-full bg-accent-yellow border-2 border-brand-secondary"></span>
      </div>
      <div class="flex-1 min-w-0">
        <h4 class="text-xs font-semibold text-white truncate">Gerência & Operação</h4>
        <p class="text-[11px] text-purple-300 truncate flex items-center gap-1">
          <span class="w-1.5 h-1.5 rounded-full bg-emerald-400 animate-pulse"></span>
          Sistema Operando
        </p>
      </div>
    </div>

    <!-- 1.3 Menu de Navegação - AS 2 ÚNICAS TELAS DO SISTEMA (spec.md) -->
    <nav class="px-3 space-y-1.5 shrink-0">
      <p class="px-3 py-1 text-[10px] font-bold text-purple-400 uppercase tracking-wider">Telas do Sistema</p>
      
      <!-- Tela 1: Resumo do Restaurante -->
      <button id="navBtnResumo" onclick="mudarTela('resumo')" class="w-full flex items-center justify-between px-3.5 py-2.5 rounded-xl font-medium text-xs transition-all bg-gradient-to-r from-pink-500 to-rose-500 text-white shadow-md shadow-pink-950/40">
        <div class="flex items-center space-x-3">
          <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 19v-6a2 2 0 00-2-2H5a2 2 0 00-2 2v6a2 2 0 002 2h2a2 2 0 002-2zm0 0V9a2 2 0 012-2h2a2 2 0 012 2v10m-6 0a2 2 0 002 2h2a2 2 0 002-2m0 0V5a2 2 0 012-2h2a2 2 0 012 2v14a2 2 0 01-2 2h-2a2 2 0 01-2-2z"/></svg>
          <span class="font-semibold">Resumo do Restaurante</span>
        </div>
        <span id="navDotResumo" class="w-2 h-2 rounded-full bg-white"></span>
      </button>

      <!-- Tela 2: Gestão de Clientes -->
      <button id="navBtnClientes" onclick="mudarTela('clientes')" class="w-full flex items-center justify-between px-3.5 py-2.5 rounded-xl font-medium text-xs text-purple-200 hover:text-white hover:bg-purple-900/50 transition-colors">
        <div class="flex items-center space-x-3">
          <svg class="w-4 h-4 text-purple-400" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M17 20h5v-2a3 3 0 00-5.356-1.857M17 20H7m10 0v-2c0-.656-.126-1.283-.356-1.857M7 20H2v-2a3 3 0 015.356-1.857M7 20v-2c0-.656.126-1.283.356-1.857m0 0a5.002 5.002 0 019.288 0M15 7a3 3 0 11-6 0 3 3 0 016 0zm6 3a2 2 0 11-4 0 2 2 0 014 0zM7 10a2 2 0 11-4 0 2 2 0 014 0z"/></svg>
          <span class="font-semibold">Gestão de Clientes</span>
        </div>
        <span id="navDotClientes" class="w-2 h-2 rounded-full bg-white hidden"></span>
      </button>
    </nav>

    <!-- 1.4 Painel Resumo Lateral Rápido (Tons de Rosa, Roxo, Amarelo e Laranja) -->
    <div class="mt-4 px-3 flex-1 overflow-y-auto space-y-3">
      <div class="p-3.5 rounded-xl bg-purple-950/70 border border-purple-800/40 space-y-2.5">
        <span class="text-[10px] font-bold text-pink-300 uppercase tracking-wider block">Métricas em Tempo Real</span>
        <div class="flex items-center justify-between text-xs">
          <span class="text-purple-300">Total Pedidos:</span>
          <span id="sideTotalPedidos" class="font-bold text-yellow-400 tnum">160</span>
        </div>
        <div class="flex items-center justify-between text-xs">
          <span class="text-purple-300">Clientes Ativos:</span>
          <span id="sideTotalClientes" class="font-bold text-orange-400 tnum">70</span>
        </div>
        <div class="flex items-center justify-between text-xs">
          <span class="text-purple-300">Ticket Médio:</span>
          <span id="sideTicketMedio" class="font-bold text-purple-300 tnum">R$ 84,10</span>
        </div>
        <div class="flex items-center justify-between text-xs">
          <span class="text-purple-300">Faturamento:</span>
          <span id="sideFaturamento" class="font-bold text-pink-400 tnum">R$ 13.455,70</span>
        </div>
      </div>
    </div>

    <!-- 1.5 Footer da Sidebar com Status de Sincronização em Disco -->
    <div class="p-3 border-t border-purple-900/40 bg-purple-950/60 shrink-0 space-y-2">
      <div class="flex items-center justify-between text-[11px] px-1">
        <span id="sideSyncStatus" class="flex items-center gap-1.5 text-pink-400 font-semibold truncate">
          <span class="w-2 h-2 rounded-full bg-pink-500 animate-pulse"></span>
          Disco Conectado
        </span>
        <button onclick="abrirModalJson()" class="hover:text-white flex items-center gap-1 font-semibold text-purple-300 hover:underline shrink-0">
          <svg class="w-3.5 h-3.5 text-accent-yellow" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M8 7H5a2 2 0 00-2 2v9a2 2 0 002 2h14a2 2 0 002-2V9a2 2 0 00-2-2h-3m-1 4l-3 3m0 0l-3-3m3 3V4"/></svg>
          Sincronizar
        </button>
      </div>
    </div>
  </aside>

  <!-- ================= 2. MAIN CONTAINER & TOPBAR (Offset 260px no Desktop) ================= -->
  <div class="flex-1 flex flex-col min-w-0 lg:ml-[260px] bg-surface-canvas min-h-screen">
    
    <!-- 2.1 TOPBAR HEADER (64px, Sticky com borda sutil lavanda) -->
    <header class="sticky top-0 z-30 h-16 bg-white border-b border-purple-100 flex items-center justify-between px-3 sm:px-6 shadow-xs">
      
      <!-- Esquerda: Toggle Mobile + Breadcrumbs -->
      <div class="flex items-center space-x-2 sm:space-x-3 min-w-0">
        <button onclick="toggleSidebar()" class="lg:hidden p-2 rounded-lg text-purple-900 hover:bg-purple-50 focus:outline-none shrink-0" aria-label="Abrir menu">
          <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M4 6h16M4 12h16M4 18h16"/></svg>
        </button>
        <div class="min-w-0">
          <nav class="flex items-center space-x-1.5 text-xs text-purple-600/70">
            <span>Restaurante</span>
            <svg class="w-3 h-3 text-purple-400 shrink-0" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 5l7 7-7 7"/></svg>
            <span id="topbarBreadcrumb" class="font-medium text-purple-950 truncate">Resumo do Restaurante</span>
          </nav>
          <h1 id="topbarTitle" class="text-xs sm:text-base font-bold text-purple-950 leading-tight truncate">Painel de Resumo Operacional</h1>
        </div>
      </div>

      <!-- Centro: Segmented Switcher de Telas (Mobile & Desktop - spec.md) -->
      <div class="hidden md:flex items-center p-1 rounded-xl bg-purple-50/80 border border-purple-100">
        <button id="tabSwitcherResumo" onclick="mudarTela('resumo')" class="px-3.5 py-1.5 rounded-lg text-xs font-bold transition-all bg-white text-purple-950 shadow-xs flex items-center gap-1.5">
          <svg class="w-3.5 h-3.5 text-pink-500" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 19v-6a2 2 0 00-2-2H5a2 2 0 00-2 2v6a2 2 0 002 2h2a2 2 0 002-2zm0 0V9a2 2 0 012-2h2a2 2 0 012 2v10m-6 0a2 2 0 002 2h2a2 2 0 002-2m0 0V5a2 2 0 012-2h2a2 2 0 012 2v14a2 2 0 01-2 2h-2a2 2 0 01-2-2z"/></svg>
          <span>Resumo do Restaurante</span>
        </button>
        <button id="tabSwitcherClientes" onclick="mudarTela('clientes')" class="px-3.5 py-1.5 rounded-lg text-xs font-semibold text-purple-700 hover:text-purple-950 transition-all flex items-center gap-1.5">
          <svg class="w-3.5 h-3.5 text-purple-500" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M17 20h5v-2a3 3 0 00-5.356-1.857M17 20H7m10 0v-2c0-.656-.126-1.283-.356-1.857M7 20H2v-2a3 3 0 015.356-1.857M7 20v-2c0-.656.126-1.283.356-1.857m0 0a5.002 5.002 0 019.288 0M15 7a3 3 0 11-6 0 3 3 0 016 0zm6 3a2 2 0 11-4 0 2 2 0 014 0zM7 10a2 2 0 11-4 0 2 2 0 014 0z"/></svg>
          <span>Gestão de Clientes</span>
        </button>
      </div>

      <!-- Direita: Status de Gravação em Disco, Relógio, JSON e Botão Novo Cliente -->
      <div class="flex items-center space-x-1.5 sm:space-x-3 shrink-0">
        
        <!-- Badge de Sincronização em Disco com tom Rosa/Roxo -->
        <button id="topbarSyncBadge" onclick="abrirModalSincronizacaoInfo()" title="Clique para ver o status da gravação em disco" class="flex items-center space-x-1.5 px-2.5 py-1.5 rounded-lg border text-xs font-bold transition-all bg-pink-50 text-pink-700 border-pink-200 hover:bg-pink-100">
          <span class="w-2 h-2 rounded-full bg-pink-500 animate-pulse"></span>
          <span id="topbarSyncText" class="hidden sm:inline">Disco Ativo (server.py)</span>
        </button>

        <div class="hidden xl:flex items-center space-x-2 px-3 py-1.5 rounded-lg bg-purple-50 text-xs font-semibold text-purple-900 border border-purple-100">
          <span class="w-2 h-2 rounded-full bg-accent-yellow"></span>
          <span id="topbarClock" class="tnum font-bold">--:--:--</span>
        </div>

        <button onclick="abrirModalJson()" title="Importar ou Exportar arquivos JSON" class="hidden sm:inline-flex items-center space-x-1.5 px-3 py-2 rounded-lg border border-purple-200 bg-white hover:bg-purple-50 text-purple-800 text-xs font-semibold shadow-xs transition-colors">
          <svg class="w-4 h-4 text-purple-600" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M4 16v1a3 3 0 003 3h10a3 3 0 003-3v-1m-4-8l-4-4m0 0L8 8m4-4v12"/></svg>
          <span class="hidden md:inline">Arquivos JSON</span>
        </button>

        <!-- Botão Primário: Rosa Vibrante -->
        <button onclick="abrirModalCadastro()" class="inline-flex items-center space-x-1.5 px-3 sm:px-4 py-2 rounded-xl bg-gradient-to-r from-pink-500 to-rose-600 hover:from-pink-600 hover:to-rose-700 text-white text-xs sm:text-sm font-semibold shadow-md shadow-pink-500/25 active:scale-95 transition-all shrink-0">
          <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 4v16m8-8H4"/></svg>
          <span>Novo Cliente</span>
        </button>
      </div>
    </header>

    <!-- Barra de Abas Flutuante no Mobile -->
    <div class="md:hidden bg-white border-b border-purple-100 px-3 py-2 flex items-center justify-around gap-2 sticky top-16 z-20 shadow-xs">
      <button id="mobileTabResumo" onclick="mudarTela('resumo')" class="flex-1 py-1.5 px-2 rounded-lg text-xs font-bold bg-gradient-to-r from-pink-500 to-rose-500 text-white text-center flex items-center justify-center gap-1.5 shadow-xs">
        <svg class="w-3.5 h-3.5" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 19v-6a2 2 0 00-2-2H5a2 2 0 00-2 2v6a2 2 0 002 2h2a2 2 0 002-2zm0 0V9a2 2 0 012-2h2a2 2 0 012 2v10m-6 0a2 2 0 002 2h2a2 2 0 002-2m0 0V5a2 2 0 012-2h2a2 2 0 012 2v14a2 2 0 01-2 2h-2a2 2 0 01-2-2z"/></svg>
        <span>Resumo Geral</span>
      </button>
      <button id="mobileTabClientes" onclick="mudarTela('clientes')" class="flex-1 py-1.5 px-2 rounded-lg text-xs font-medium text-purple-700 bg-purple-50 hover:bg-purple-100 text-center flex items-center justify-center gap-1.5">
        <svg class="w-3.5 h-3.5" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M17 20h5v-2a3 3 0 00-5.356-1.857M17 20H7m10 0v-2c0-.656-.126-1.283-.356-1.857M7 20H2v-2a3 3 0 015.356-1.857M7 20v-2c0-.656.126-1.283.356-1.857m0 0a5.002 5.002 0 019.288 0M15 7a3 3 0 11-6 0 3 3 0 016 0zm6 3a2 2 0 11-4 0 2 2 0 014 0zM7 10a2 2 0 11-4 0 2 2 0 014 0z"/></svg>
        <span>Clientes (70)</span>
      </button>
    </div>

    <!-- 2.2 CANVAS PRINCIPAL -->
    <main class="flex-1 p-3 sm:p-5 lg:p-6 space-y-6 max-w-[1600px] w-full mx-auto">
      
      <!-- =========================================================================
           TELA 01: RESUMO DO RESTAURANTE (Paleta: Rosa, Roxo, Amarelo e Laranja)
           ========================================================================= -->
      <div id="telaResumo" class="screen-view space-y-6">
        
        <!-- Header & Seletor de Unidade -->
        <div class="flex flex-col sm:flex-row sm:items-center sm:justify-between gap-3 bg-white p-4 rounded-xl border border-purple-100 shadow-apex-1">
          <div>
            <h2 class="text-base sm:text-lg font-bold text-purple-950">Desempenho Geral do Restaurante</h2>
            <p class="text-xs text-purple-600/70">Métricas consolidadas de 160 pedidos e 70 clientes cadastrados.</p>
          </div>
          <div class="flex items-center gap-2">
            <span class="text-xs font-semibold text-purple-700 hidden sm:inline">Filtrar Unidade:</span>
            <select id="seletorUnidadeResumo" onchange="atualizarResumoPorUnidade()" class="h-9 px-3 rounded-lg border border-purple-200 text-xs font-semibold text-purple-950 bg-purple-50/50 focus:outline-none focus:border-pink-500 cursor-pointer">
              <option value="todas">Todas as Unidades (160 pedidos)</option>
              <option value="Barra da Tijuca">Barra da Tijuca (55 pedidos)</option>
              <option value="Tijuca">Tijuca (41 pedidos)</option>
              <option value="Copacabana">Copacabana (36 pedidos)</option>
              <option value="Centro">Centro (28 pedidos)</option>
            </select>
          </div>
        </div>

        <!-- DECK DE 4 KPIS COM AS 4 CORES (Amarelo, Rosa, Roxo e Laranja) -->
        <section class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4 sm:gap-5">
          
          <!-- KPI 1: Total de Pedidos (Accent Tab AMARELA) -->
          <div class="apex-card--accent-yellow bg-white rounded-lg p-4 sm:p-5 border border-purple-100 shadow-apex-1 hover:shadow-apex-2 transition-all">
            <div class="flex items-center justify-between">
              <span class="text-xs font-semibold text-purple-600/80 uppercase tracking-wider">Número de Pedidos</span>
              <div class="w-9 h-9 rounded-lg bg-yellow-50 text-accent-yellow flex items-center justify-center shrink-0">
                <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 5H7a2 2 0 00-2 2v12a2 2 0 002 2h10a2 2 0 002-2V7a2 2 0 00-2-2h-2M9 5a2 2 0 002 2h2a2 2 0 002-2M9 5a2 2 0 012-2h2a2 2 0 012 2"/></svg>
              </div>
            </div>
            <div class="mt-3 flex items-baseline justify-between">
              <span id="kpiResumoTotalPedidos" class="text-3xl font-extrabold text-purple-950 tnum">160</span>
              <span class="text-[11px] font-bold text-yellow-800 bg-yellow-100/70 px-2 py-0.5 rounded-full">
                100% Concluídos
              </span>
            </div>
            <p id="kpiResumoDetalhePedidos" class="text-[11px] text-purple-400 mt-2 truncate">Mesa: 59 | Delivery: 57 | Balcão: 44</p>
          </div>

          <!-- KPI 2: Faturamento Total (Accent Tab ROSA) -->
          <div class="apex-card--accent-pink bg-white rounded-lg p-4 sm:p-5 border border-purple-100 shadow-apex-1 hover:shadow-apex-2 transition-all">
            <div class="flex items-center justify-between">
              <span class="text-xs font-semibold text-purple-600/80 uppercase tracking-wider">Faturamento Total</span>
              <div class="w-9 h-9 rounded-lg bg-pink-50 text-brand-primary flex items-center justify-center shrink-0">
                <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 8c-1.657 0-3 .895-3 2s1.343 2 3 2 3 .895 3 2-1.343 2-3 2m0-8c1.11 0 2.08.402 2.599 1M12 8V7m0 1v8m0 0v1m0-1c-1.11 0-2.08-.402-2.599-1M21 12a9 9 0 11-18 0 9 9 0 0118 0z"/></svg>
              </div>
            </div>
            <div class="mt-3 flex items-baseline justify-between">
              <span id="kpiResumoFaturamento" class="text-2xl sm:text-3xl font-extrabold text-pink-600 tnum">R$ 13.455,70</span>
              <span class="text-[11px] font-bold text-pink-700 bg-pink-50 px-2 py-0.5 rounded-full">
                Receita Bruta
              </span>
            </div>
            <p id="kpiResumoSubtotalTaxa" class="text-[11px] text-purple-400 mt-2 truncate">Subtotal: R$ 13.064 | Taxas: R$ 391,70</p>
          </div>

          <!-- KPI 3: Ticket Médio (Accent Tab ROXA) -->
          <div class="apex-card--accent-purple bg-white rounded-lg p-4 sm:p-5 border border-purple-100 shadow-apex-1 hover:shadow-apex-2 transition-all">
            <div class="flex items-center justify-between">
              <span class="text-xs font-semibold text-purple-600/80 uppercase tracking-wider">Ticket Médio</span>
              <div class="w-9 h-9 rounded-lg bg-purple-50 text-accent-purple flex items-center justify-center shrink-0">
                <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M13 7h8m0 0v8m0-8l-8 8-4-4-6 6"/></svg>
              </div>
            </div>
            <div class="mt-3 flex items-baseline justify-between">
              <span id="kpiResumoTicketMedio" class="text-3xl font-extrabold text-purple-700 tnum">R$ 84,10</span>
              <span class="text-[11px] font-bold text-purple-700 bg-purple-50 px-2 py-0.5 rounded-full">
                Por Pedido
              </span>
            </div>
            <p class="text-[11px] text-purple-400 mt-2">Média ponderada por transação</p>
          </div>

          <!-- KPI 4: Total de Clientes (Accent Tab LARANJA) -->
          <div class="apex-card--accent-orange bg-white rounded-lg p-4 sm:p-5 border border-purple-100 shadow-apex-1 hover:shadow-apex-2 transition-all">
            <div class="flex items-center justify-between">
              <span class="text-xs font-semibold text-purple-600/80 uppercase tracking-wider">Clientes Cadastrados</span>
              <div class="w-9 h-9 rounded-lg bg-orange-50 text-accent-orange flex items-center justify-center shrink-0">
                <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M17 20h5v-2a3 3 0 00-5.356-1.857M17 20H7m10 0v-2c0-.656-.126-1.283-.356-1.857M7 20H2v-2a3 3 0 015.356-1.857M7 20v-2c0-.656.126-1.283.356-1.857m0 0a5.002 5.002 0 019.288 0M15 7a3 3 0 11-6 0 3 3 0 016 0zm6 3a2 2 0 11-4 0 2 2 0 014 0zM7 10a2 2 0 11-4 0 2 2 0 014 0z"/></svg>
              </div>
            </div>
            <div class="mt-3 flex items-baseline justify-between">
              <span id="kpiResumoTotalClientes" class="text-3xl font-extrabold text-orange-600 tnum">70</span>
              <span id="kpiResumoOptInBadge" class="text-[11px] font-bold text-orange-700 bg-orange-50 px-2 py-0.5 rounded-full tnum">
                73% Opt-in
              </span>
            </div>
            <p id="kpiResumoDetalheClientes" class="text-[11px] text-purple-400 mt-2 truncate">51 aceitam promoções e ofertas</p>
          </div>

        </section>

        <!-- SEÇÃO DE GRÁFICOS DATAVIZ (ROSA, ROXO, AMARELO E LARANJA) -->
        <section class="grid grid-cols-1 lg:grid-cols-12 gap-5">
          
          <!-- Gráfico 1: Modalidades de Atendimento (Donut Chart - 4 colunas) -->
          <div class="lg:col-span-4 bg-white rounded-lg p-5 border border-purple-100 shadow-apex-1 flex flex-col justify-between">
            <div>
              <div class="flex items-center justify-between pb-3 border-b border-purple-100">
                <div>
                  <h3 class="text-sm font-bold text-purple-950">Modalidade de Pedidos</h3>
                  <p class="text-[11px] text-purple-500">Distribuição entre Mesa, Delivery e Balcão</p>
                </div>
                <span class="text-[10px] font-bold text-purple-700 bg-purple-50 px-2 py-0.5 rounded-full uppercase">Canais</span>
              </div>

              <!-- SVG Donut Chart com Roxo (#8B5CF6), Rosa (#EC4899) e Laranja (#F97316) -->
              <div class="mt-4 flex flex-col items-center">
                <div class="relative w-36 h-36 flex items-center justify-center">
                  <svg class="w-full h-full transform -rotate-90" viewBox="0 0 100 100">
                    <circle cx="50" cy="50" r="38" stroke="#F5EEFB" stroke-width="12" fill="none" />
                    <!-- Mesa (Roxo) -->
                    <circle id="donutMesa" cx="50" cy="50" r="38" stroke="#8B5CF6" stroke-width="12" fill="none" stroke-dasharray="238.76" stroke-dashoffset="150" class="transition-all duration-700" />
                    <!-- Delivery (Rosa) -->
                    <circle id="donutDelivery" cx="50" cy="50" r="38" stroke="#EC4899" stroke-width="12" fill="none" stroke-dasharray="238.76" stroke-dashoffset="150" class="transition-all duration-700" />
                    <!-- Balcão (Laranja) -->
                    <circle id="donutBalcao" cx="50" cy="50" r="38" stroke="#F97316" stroke-width="12" fill="none" stroke-dasharray="238.76" stroke-dashoffset="150" class="transition-all duration-700" />
                  </svg>
                  <div class="absolute inset-0 flex flex-col items-center justify-center text-center">
                    <span id="donutCentroPedidos" class="text-2xl font-black text-purple-950 leading-none tnum">160</span>
                    <span class="text-[10px] font-semibold text-purple-400 uppercase tracking-wider mt-0.5">Pedidos</span>
                  </div>
                </div>

                <!-- Legenda do Donut -->
                <div class="w-full mt-4 space-y-2 text-xs">
                  <div class="flex items-center justify-between">
                    <div class="flex items-center gap-2">
                      <span class="w-3 h-3 rounded-full bg-accent-purple"></span>
                      <span class="text-purple-800 font-medium">Mesa (Salão)</span>
                    </div>
                    <span id="lblQtdMesa" class="font-bold text-purple-950 tnum">59 (36,9%)</span>
                  </div>
                  <div class="flex items-center justify-between">
                    <div class="flex items-center gap-2">
                      <span class="w-3 h-3 rounded-full bg-brand-primary"></span>
                      <span class="text-purple-800 font-medium">Delivery</span>
                    </div>
                    <span id="lblQtdDelivery" class="font-bold text-purple-950 tnum">57 (35,6%)</span>
                  </div>
                  <div class="flex items-center justify-between">
                    <div class="flex items-center gap-2">
                      <span class="w-3 h-3 rounded-full bg-accent-orange"></span>
                      <span class="text-purple-800 font-medium">Balcão</span>
                    </div>
                    <span id="lblQtdBalcao" class="font-bold text-purple-950 tnum">44 (27,5%)</span>
                  </div>
                </div>
              </div>
            </div>

            <p class="text-[11px] text-purple-400 pt-3 border-t border-purple-100 text-center mt-3">
              Equilíbrio saudável entre salão e entregas.
            </p>
          </div>

          <!-- Gráfico 2: Pedidos por Unidade (4 colunas) -->
          <div class="lg:col-span-4 bg-white rounded-lg p-5 border border-purple-100 shadow-apex-1 flex flex-col justify-between">
            <div>
              <div class="flex items-center justify-between pb-3 border-b border-purple-100">
                <div>
                  <h3 class="text-sm font-bold text-purple-950">Vendas por Unidade</h3>
                  <p class="text-[11px] text-purple-500">Volume e Faturamento das lojas</p>
                </div>
                <span class="text-[10px] font-bold text-pink-600 bg-pink-50 px-2 py-0.5 rounded-full uppercase">Lojas</span>
              </div>

              <!-- Barras de Unidades -->
              <div id="barrasUnidadesContainer" class="mt-4 space-y-3.5"></div>
            </div>

            <p class="text-[11px] text-purple-400 pt-3 border-t border-purple-100 text-center mt-3">
              Barra da Tijuca lidera em receita e pedidos.
            </p>
          </div>

          <!-- Gráfico 3: Ranking Top 5 Itens Mais Vendidos (4 colunas) -->
          <div class="lg:col-span-4 bg-white rounded-lg p-5 border border-purple-100 shadow-apex-1 flex flex-col justify-between">
            <div>
              <div class="flex items-center justify-between pb-3 border-b border-purple-100">
                <div>
                  <h3 class="text-sm font-bold text-purple-950">Top Itens Mais Vendidos</h3>
                  <p class="text-[11px] text-purple-500">Itens com maior saída no cardápio</p>
                </div>
                <span class="text-[10px] font-bold text-orange-600 bg-orange-50 px-2 py-0.5 rounded-full uppercase">Cardápio</span>
              </div>

              <!-- Barras de Itens com Paleta Harmônica -->
              <div id="barrasItensContainer" class="mt-4 space-y-3.5"></div>
            </div>

            <p class="text-[11px] text-purple-400 pt-3 border-t border-purple-100 text-center mt-3">
              Hambúrgueres e Onion Rings são os carros-chefes.
            </p>
          </div>

        </section>

        <!-- FEED DOS ÚLTIMOS PEDIDOS REALIZADOS -->
        <section class="bg-white rounded-lg border border-purple-100 shadow-apex-1 overflow-hidden">
          <div class="p-4 sm:p-5 border-b border-purple-100 flex flex-col sm:flex-row sm:items-center sm:justify-between gap-2">
            <div>
              <h3 class="text-sm sm:text-base font-bold text-purple-950">Últimos Pedidos Registrados</h3>
              <p class="text-xs text-purple-600/70">Fluxo operacional recente com identificação do cliente e itens.</p>
            </div>
            <button onclick="mudarTela('clientes')" class="text-xs font-semibold text-pink-600 hover:text-pink-700 hover:underline flex items-center gap-1">
              <span>Ir para Gestão de Clientes</span>
              <svg class="w-3.5 h-3.5" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 5l7 7-7 7"/></svg>
            </button>
          </div>

          <div class="overflow-x-auto">
            <table class="w-full text-left border-collapse text-xs">
              <thead>
                <tr class="bg-surface-muted border-b border-purple-100 text-[11px] font-bold text-purple-900 uppercase tracking-wider">
                  <th class="py-2.5 px-3 sm:px-4"># Pedido</th>
                  <th class="py-2.5 px-3 sm:px-4">Data/Hora</th>
                  <th class="py-2.5 px-3 sm:px-4">Cliente / CPF</th>
                  <th class="py-2.5 px-3 sm:px-4">Unidade</th>
                  <th class="py-2.5 px-3 sm:px-4">Tipo</th>
                  <th class="py-2.5 px-3 sm:px-4">Itens Principais</th>
                  <th class="py-2.5 px-3 sm:px-4 text-right">Valor Total</th>
                  <th class="py-2.5 px-3 sm:px-4 text-center">Ação</th>
                </tr>
              </thead>
              <tbody id="tabelaUltimosPedidosCorpo" class="divide-y divide-purple-100 text-purple-900"></tbody>
            </table>
          </div>
        </section>

      </div>

      <!-- =========================================================================
           TELA 02: GESTÃO DE CLIENTES (spec.md Requisito 2)
           ========================================================================= -->
      <div id="telaClientes" class="screen-view hidden space-y-4 sm:space-y-5">
        
        <!-- Header da Gestão de Clientes -->
        <div class="flex flex-col sm:flex-row sm:items-center sm:justify-between gap-3 bg-white p-4 rounded-xl border border-purple-100 shadow-apex-1">
          <div>
            <div class="flex items-center gap-2">
              <h2 class="text-base sm:text-lg font-bold text-purple-950">Gestão de Clientes</h2>
              <span id="badgeContadorClientes" class="px-2.5 py-0.5 rounded-full text-xs font-semibold bg-pink-50 text-pink-700 border border-pink-200 tnum">70 clientes</span>
            </div>
            <p class="text-xs text-purple-600/70 mt-0.5">Qualquer edição, adição ou exclusão é gravada automaticamente no arquivo <code class="font-mono text-purple-900 font-semibold">clientes.json</code> no disco.</p>
          </div>
          
          <div class="flex items-center gap-2">
            <button onclick="abrirModalCadastro()" class="px-4 py-2 rounded-xl bg-gradient-to-r from-pink-500 to-rose-600 hover:from-pink-600 hover:to-rose-700 text-white text-xs font-semibold shadow-sm flex items-center gap-1.5 transition-all">
              <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 4v16m8-8H4"/></svg>
              <span>Adicionar Cliente</span>
            </button>
          </div>
        </div>

        <!-- BARRA DE FILTROS ESPECÍFICOS DE ALTA DENSIDADE (Nome, Telefone, CPF) -->
        <section class="bg-white rounded-xl p-4 border border-purple-100 shadow-apex-1 space-y-3">
          
          <div class="flex items-center justify-between pb-2 border-b border-purple-100">
            <span class="text-xs font-bold text-purple-900 uppercase tracking-wider flex items-center gap-1.5">
              <svg class="w-4 h-4 text-pink-500" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M3 4a1 1 0 011-1h16a1 1 0 011 1v2.586a1 1 0 01-.293.707l-6.414 6.414a1 1 0 00-.293.707V17l-4 4v-6.586a1 1 0 00-.293-.707L3.293 7.293A1 1 0 013 6.586V4z"/></svg>
              Filtros de Busca de Clientes
            </span>
            <button onclick="limparFiltrosClientes()" class="text-xs text-pink-600 hover:text-pink-700 hover:underline font-semibold flex items-center gap-1">
              <svg class="w-3.5 h-3.5" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M4 4v5h.582m15.356 2A8.001 8.001 0 004.582 9m0 0H9m11 11v-5h-.581m0 0a8.003 8.003 0 01-15.357-2m15.357 2H15"/></svg>
              Limpar Filtros
            </button>
          </div>

          <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-3">
            <!-- 1. Filtro por Nome -->
            <div>
              <label class="block text-[11px] font-semibold text-purple-800 mb-1">Buscar por Nome</label>
              <div class="relative">
                <input type="text" id="filtroNome" placeholder="Ex: Joelson, Mariana..." oninput="aplicarFiltrosClientes()" class="w-full h-9 pl-8 pr-3 rounded-lg border border-purple-200 text-xs text-purple-950 placeholder-purple-300 focus:outline-none focus:border-pink-500 focus:ring-1 focus:ring-pink-500 transition-all">
                <svg class="w-4 h-4 text-purple-400 absolute left-2.5 top-2.5 pointer-events-none" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M16 7a4 4 0 11-8 0 4 4 0 018 0zM12 14a7 7 0 00-7 7h14a7 7 0 00-7-7z"/></svg>
              </div>
            </div>

            <!-- 2. Filtro por Telefone -->
            <div>
              <label class="block text-[11px] font-semibold text-purple-800 mb-1">Buscar por Telefone</label>
              <div class="relative">
                <input type="text" id="filtroTelefone" placeholder="Ex: 2199000, 98765..." oninput="aplicarFiltrosClientes()" class="w-full h-9 pl-8 pr-3 rounded-lg border border-purple-200 text-xs text-purple-950 placeholder-purple-300 font-mono focus:outline-none focus:border-pink-500 focus:ring-1 focus:ring-pink-500 transition-all">
                <svg class="w-4 h-4 text-purple-400 absolute left-2.5 top-2.5 pointer-events-none" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M3 5a2 2 0 012-2h3.28a1 1 0 01.948.684l1.498 4.493a1 1 0 01-.502 1.21l-2.257 1.13a11.042 11.042 0 005.516 5.516l1.13-2.257a1 1 0 011.21-.502l4.493 1.498a1 1 0 01.684.949V19a2 2 0 01-2 2h-1C9.716 21 3 14.284 3 6V5z"/></svg>
              </div>
            </div>

            <!-- 3. Filtro por CPF -->
            <div>
              <label class="block text-[11px] font-semibold text-purple-800 mb-1">Buscar por CPF</label>
              <div class="relative">
                <input type="text" id="filtroCpf" placeholder="Ex: 13240183722 ou 132.401..." oninput="aplicarFiltrosClientes()" class="w-full h-9 pl-8 pr-3 rounded-lg border border-purple-200 text-xs text-purple-950 placeholder-purple-300 font-mono focus:outline-none focus:border-pink-500 focus:ring-1 focus:ring-pink-500 transition-all">
                <svg class="w-4 h-4 text-purple-400 absolute left-2.5 top-2.5 pointer-events-none" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M10 6H5a2 2 0 00-2 2v9a2 2 0 002 2h14a2 2 0 002-2V8a2 2 0 00-2-2h-5m-4 0V5a2 2 0 114 0v1m-4 0a2 2 0 104 0m-5 8a2 2 0 100-4 2 2 0 000 4zm0 0c1.306 0 2.417.835 2.83 2M9 14a3.001 3.001 0 00-2.83 2M15 11h3m-3 4h2"/></svg>
              </div>
            </div>
          </div>

          <div class="grid grid-cols-1 sm:grid-cols-3 gap-3 pt-1">
            <div>
              <label class="block text-[11px] font-semibold text-purple-800 mb-1">Bairro</label>
              <select id="filtroBairroClientes" onchange="aplicarFiltrosClientes()" class="w-full h-8 px-2.5 rounded-lg border border-purple-200 text-xs text-purple-950 bg-purple-50/50 focus:outline-none focus:border-pink-500">
                <option value="">Todos os Bairros</option>
              </select>
            </div>

            <div>
              <label class="block text-[11px] font-semibold text-purple-800 mb-1">Status Promoções</label>
              <select id="filtroPromoClientes" onchange="aplicarFiltrosClientes()" class="w-full h-8 px-2.5 rounded-lg border border-purple-200 text-xs text-purple-950 bg-purple-50/50 focus:outline-none focus:border-pink-500">
                <option value="">Todos os Status</option>
                <option value="sim">Aceita Promoções (Sim)</option>
                <option value="nao">Não Aceita (Não)</option>
              </select>
            </div>

            <div>
              <label class="block text-[11px] font-semibold text-purple-800 mb-1">Canal de Origem</label>
              <select id="filtroFonteClientes" onchange="aplicarFiltrosClientes()" class="w-full h-8 px-2.5 rounded-lg border border-purple-200 text-xs text-purple-950 bg-purple-50/50 focus:outline-none focus:border-pink-500">
                <option value="">Todos os Canais</option>
                <option value="salão">Salão</option>
                <option value="delivery">Delivery</option>
                <option value="whatsapp">WhatsApp</option>
              </select>
            </div>
          </div>

        </section>

        <!-- TABELA ÚNICA DE CLIENTES -->
        <section class="bg-white rounded-xl border border-purple-100 shadow-apex-1 overflow-hidden">
          
          <div class="overflow-x-auto">
            <table class="w-full text-left border-collapse text-xs">
              <thead>
                <tr class="bg-surface-muted border-b border-purple-100 text-[11px] font-bold text-purple-900 uppercase tracking-wider">
                  <th class="py-3 px-3 sm:px-4">#</th>
                  <th class="py-3 px-3 sm:px-4">Cliente</th>
                  <th class="py-3 px-3 sm:px-4">CPF</th>
                  <th class="py-3 px-3 sm:px-4">Telefone / WhatsApp</th>
                  <th class="py-3 px-3 sm:px-4">Bairro</th>
                  <th class="py-3 px-3 sm:px-4">Canal</th>
                  <th class="py-3 px-3 sm:px-4">Consumo (LTV)</th>
                  <th class="py-3 px-3 sm:px-4 text-center">Promoções</th>
                  <th class="py-3 px-3 sm:px-4 text-right">Ações</th>
                </tr>
              </thead>
              <tbody id="tabelaClientesCorpo" class="divide-y divide-purple-100 text-purple-950"></tbody>
              <tfoot>
                <tr class="bg-purple-50/50 border-t-2 border-purple-200 font-semibold text-xs text-purple-950">
                  <td colspan="4" class="py-3 px-3 sm:px-4">
                    <span class="text-purple-600 font-normal">Total Exibido:</span> <span id="tfootTotalClientes" class="font-bold">0 clientes</span>
                  </td>
                  <td id="tfootBairrosClientes" class="py-3 px-3 sm:px-4 text-purple-700">0 bairros</td>
                  <td></td>
                  <td id="tfootConsumoAcumulado" class="py-3 px-3 sm:px-4 font-bold text-pink-600 tnum">R$ 0,00</td>
                  <td id="tfootOptInClientes" class="py-3 px-3 sm:px-4 text-center text-purple-700 font-bold">0 opt-in</td>
                  <td class="py-3 px-3 sm:px-4 text-right text-purple-400 text-[11px]">Apex DS</td>
                </tr>
              </tfoot>
            </table>
          </div>

          <!-- Empty State -->
          <div id="emptyStateClientes" class="hidden py-12 px-4 text-center">
            <div class="w-12 h-12 rounded-full bg-pink-50 text-pink-500 mx-auto flex items-center justify-center mb-3">
              <svg class="w-6 h-6" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9.172 16.172a4 4 0 015.656 0M9 10h.01M15 10h.01M21 12a9 9 0 11-18 0 9 9 0 0118 0z"/></svg>
            </div>
            <h3 class="text-sm font-bold text-purple-950">Nenhum cliente encontrado</h3>
            <p class="text-xs text-purple-600 mt-1 max-w-sm mx-auto">Nenhum registro corresponde aos filtros de Nome, Telefone ou CPF digitados.</p>
            <button onclick="limparFiltrosClientes()" class="mt-3 px-3.5 py-1.5 rounded-lg bg-purple-50 hover:bg-purple-100 text-xs font-semibold text-purple-800 transition-colors">
              Limpar Filtros de Busca
            </button>
          </div>

          <!-- Paginação Responsiva -->
          <div class="p-3 border-t border-purple-100 flex flex-col sm:flex-row sm:items-center sm:justify-between gap-2 text-xs text-purple-700 bg-white">
            <div class="flex items-center gap-2">
              <span>Itens por página:</span>
              <select id="itensPorPagina" onchange="mudarItensPorPagina(this.value)" class="h-7 px-2 rounded border border-purple-200 bg-purple-50/50 text-xs font-semibold text-purple-900">
                <option value="15">15</option>
                <option value="30">30</option>
                <option value="50">50</option>
                <option value="todos">Todos (70)</option>
              </select>
              <span id="lblInfoPaginacao" class="text-purple-500">Página 1 de 5</span>
            </div>
            <div class="flex items-center space-x-1.5 self-end sm:self-auto">
              <button id="btnPaginaAnterior" onclick="paginaAnterior()" class="px-2.5 py-1 rounded border border-purple-200 hover:bg-purple-50 text-xs font-medium disabled:opacity-40 disabled:cursor-not-allowed">
                Anterior
              </button>
              <button id="btnPaginaProxima" onclick="proximaPagina()" class="px-2.5 py-1 rounded border border-purple-200 hover:bg-purple-50 text-xs font-medium disabled:opacity-40 disabled:cursor-not-allowed">
                Próxima
              </button>
            </div>
          </div>

        </section>

      </div>

    </main>

    <!-- Rodapé -->
    <footer class="py-3 px-6 border-t border-purple-100 bg-white text-center text-xs text-purple-600/80">
      Apex Gourmet &copy; 2026 — Identidade Visual com Tons de Rosa, Roxo, Amarelo e Laranja • Sincronizado com <code class="text-pink-600 font-semibold">clientes.json</code>
    </footer>

  </div>

  <!-- ================= MODAL 1: VISUALIZAR CLIENTE ================= -->
  <div id="modalVisualizar" class="fixed inset-0 z-50 flex items-center justify-center p-3 sm:p-4 bg-slate-950/70 backdrop-blur-xs hidden transition-opacity duration-200">
    <div class="bg-white rounded-xl shadow-apex-4 border border-purple-100 w-full max-w-2xl max-h-[92vh] flex flex-col overflow-hidden" id="modalVisualizarCard">
      <div class="px-5 py-4 border-b border-purple-100 bg-purple-50/50 flex items-center justify-between shrink-0">
        <div class="flex items-center space-x-3">
          <div id="viewAvatar" class="w-11 h-11 rounded-full bg-gradient-to-tr from-pink-500 to-purple-600 text-white flex items-center justify-center font-bold text-sm shadow-xs shrink-0">JD</div>
          <div>
            <h3 id="viewNomeCliente" class="text-base font-bold text-purple-950 leading-tight">Nome do Cliente</h3>
            <p id="viewSubtitulo" class="text-xs text-purple-600">Cadastrado em --/--/---- • Canal: Salão</p>
          </div>
        </div>
        <button onclick="fecharModalVisualizar()" class="text-purple-400 hover:text-purple-600 p-1 rounded-lg">
          <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M6 18L18 6M6 6l12 12"/></svg>
        </button>
      </div>

      <div class="p-5 space-y-4 overflow-y-auto flex-1">
        <div class="grid grid-cols-2 sm:grid-cols-4 gap-3 p-3.5 rounded-xl bg-purple-50/40 border border-purple-100 text-xs">
          <div>
            <span class="block text-[11px] text-purple-600 font-medium">CPF</span>
            <span id="viewCpf" class="font-bold text-purple-950 font-mono tnum">--</span>
          </div>
          <div>
            <span class="block text-[11px] text-purple-600 font-medium">Telefone</span>
            <div class="flex items-center gap-1 font-bold text-purple-950 font-mono">
              <span id="viewTelefone">--</span>
              <a id="viewWaBtn" href="#" target="_blank" title="Chamar no WhatsApp" class="text-pink-600 hover:text-pink-700">
                <svg class="w-3.5 h-3.5" fill="currentColor" viewBox="0 0 24 24"><path d="M.057 24l1.687-6.163c-1.041-1.804-1.588-3.849-1.587-5.946.003-6.556 5.338-11.891 11.893-11.891 3.181.001 6.167 1.24 8.413 3.488 2.245 2.248 3.481 5.236 3.48 8.414-.003 6.557-5.338 11.892-11.893 11.892-1.99-.001-3.951-.5-5.688-1.448l-6.305 1.654zm6.597-3.807c1.676.995 3.276 1.591 5.392 1.592 5.448 0 9.886-4.434 9.889-9.885.002-5.462-4.415-9.89-9.881-9.892-5.452 0-9.887 4.434-9.889 9.884-.001 2.225.651 3.891 1.746 5.634l-.999 3.648 3.742-.981z"/></svg>
              </a>
            </div>
          </div>
          <div>
            <span class="block text-[11px] text-purple-600 font-medium">Bairro</span>
            <span id="viewBairro" class="font-bold text-purple-950">--</span>
          </div>
          <div>
            <span class="block text-[11px] text-purple-600 font-medium">Promoções</span>
            <span id="viewPromoBadge">--</span>
          </div>
        </div>

        <div class="grid grid-cols-3 gap-3 text-center">
          <div class="p-3 rounded-xl bg-pink-50/70 border border-pink-100">
            <span class="block text-[11px] font-semibold text-pink-700 uppercase">Total Gasto (LTV)</span>
            <span id="viewTotalGasto" class="text-lg sm:text-xl font-extrabold text-pink-600 tnum">R$ 0,00</span>
          </div>
          <div class="p-3 rounded-xl bg-yellow-50/70 border border-yellow-100">
            <span class="block text-[11px] font-semibold text-yellow-800 uppercase">Pedidos Realizados</span>
            <span id="viewQtdPedidos" class="text-lg sm:text-xl font-extrabold text-yellow-700 tnum">0</span>
          </div>
          <div class="p-3 rounded-xl bg-purple-50/70 border border-purple-100">
            <span class="block text-[11px] font-semibold text-purple-700 uppercase">Ticket Médio</span>
            <span id="viewTicketMedio" class="text-lg sm:text-xl font-extrabold text-purple-700 tnum">R$ 0,00</span>
          </div>
        </div>

        <div>
          <h4 class="text-xs font-bold text-purple-950 uppercase tracking-wider mb-2 flex items-center justify-between">
            <span>Histórico de Pedidos deste Cliente</span>
            <span id="viewQtdHistoricoBadge" class="text-[10px] font-semibold text-purple-600 bg-purple-50 px-2 py-0.5 rounded-full">0 pedidos</span>
          </h4>
          <div class="rounded-lg border border-purple-100 overflow-hidden">
            <table class="w-full text-left border-collapse text-xs">
              <thead class="bg-purple-50/60 text-[11px] font-bold text-purple-900 uppercase border-b border-purple-100">
                <tr>
                  <th class="py-2 px-3"># ID</th>
                  <th class="py-2 px-3">Data/Hora</th>
                  <th class="py-2 px-3">Unidade</th>
                  <th class="py-2 px-3">Tipo</th>
                  <th class="py-2 px-3">Itens</th>
                  <th class="py-2 px-3 text-right">Total</th>
                </tr>
              </thead>
              <tbody id="viewHistoricoPedidosCorpo" class="divide-y divide-purple-100 text-purple-950"></tbody>
            </table>
          </div>
        </div>
      </div>

      <div class="px-5 py-3 border-t border-purple-100 bg-purple-50/40 flex items-center justify-between shrink-0">
        <button id="viewBtnEditar" onclick="" class="px-3 py-1.5 rounded-lg border border-purple-200 text-xs font-semibold text-purple-800 hover:bg-purple-100 flex items-center gap-1.5 transition-colors">
          <svg class="w-3.5 h-3.5 text-purple-600" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M11 5H6a2 2 0 00-2 2v11a2 2 0 002 2h11a2 2 0 002-2v-5m-1.414-9.414a2 2 0 112.828 2.828L11.828 15H9v-2.828l8.586-8.586z"/></svg>
          <span>Editar Cliente</span>
        </button>
        <button onclick="fecharModalVisualizar()" class="px-4 py-1.5 rounded-lg bg-purple-950 hover:bg-purple-900 text-white text-xs font-semibold transition-colors">
          Fechar
        </button>
      </div>
    </div>
  </div>

  <!-- ================= MODAL 2: ADICIONAR / EDITAR CLIENTE ================= -->
  <div id="modalCliente" class="fixed inset-0 z-50 flex items-center justify-center p-3 sm:p-4 bg-slate-950/70 backdrop-blur-xs hidden transition-opacity duration-200">
    <div class="bg-white rounded-xl shadow-apex-4 border border-purple-100 w-full max-w-lg overflow-hidden max-h-[92vh] flex flex-col" id="modalClienteCard">
      <div class="px-6 py-4 border-b border-purple-100 bg-purple-50/50 flex items-center justify-between shrink-0">
        <div>
          <h3 id="modalClienteTitulo" class="text-base font-bold text-purple-950">Cadastrar Novo Cliente</h3>
          <p class="text-xs text-purple-600">As alterações serão salvas diretamente em <code class="font-mono text-pink-600 font-bold">clientes.json</code></p>
        </div>
        <button onclick="fecharModalCliente()" class="text-purple-400 hover:text-purple-600 p-1 rounded-lg">
          <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M6 18L18 6M6 6l12 12"/></svg>
        </button>
      </div>

      <form id="formCliente" onsubmit="salvarCliente(event)" class="p-6 space-y-4 overflow-y-auto flex-1">
        <input type="hidden" id="formClienteCpfOriginal">

        <div>
          <label class="block text-xs font-semibold text-purple-900 mb-1">Nome Completo *</label>
          <input type="text" id="campoNome" required placeholder="Ex: Joelson Dias" class="w-full h-10 px-3.5 rounded-lg border border-purple-200 text-xs text-purple-950 placeholder-purple-300 focus:outline-none focus:border-pink-500 focus:ring-1 focus:ring-pink-500 transition-all">
        </div>

        <div>
          <div class="flex items-center justify-between mb-1">
            <label class="block text-xs font-semibold text-purple-900">CPF (apenas dígitos válidos) *</label>
            <span id="cpfStatusBadge" class="text-[11px] font-semibold text-purple-400">Aguardando...</span>
          </div>
          <div class="relative">
            <input type="text" id="campoCpf" required placeholder="000.000.000-00" maxlength="14" oninput="formatarEValidarCpf(this)" class="w-full h-10 pl-3.5 pr-9 rounded-lg border border-purple-200 text-xs text-purple-950 placeholder-purple-300 font-mono focus:outline-none transition-all">
            <div id="cpfIconWrapper" class="absolute right-3 top-3 text-purple-400 pointer-events-none">
              <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 12h6m-6 4h6m2 5H7a2 2 0 01-2-2V5a2 2 0 012-2h5.586a1 1 0 01.707.293l5.414 5.414a1 1 0 01.293.707V19a2 2 0 01-2 2z"/></svg>
            </div>
          </div>
          <p id="cpfHelpText" class="text-[11px] text-purple-500 mt-1">Validação oficial por dígitos verificadores (mesma regra do <code class="font-mono">metodos.py</code>).</p>
        </div>

        <div class="grid grid-cols-1 sm:grid-cols-2 gap-4">
          <div>
            <label class="block text-xs font-semibold text-purple-900 mb-1">Telefone / WhatsApp *</label>
            <input type="text" id="campoTelefone" required placeholder="(21) 99000-2222" maxlength="15" oninput="formatarTelefone(this)" class="w-full h-10 px-3.5 rounded-lg border border-purple-200 text-xs text-purple-950 placeholder-purple-300 font-mono focus:outline-none focus:border-pink-500 focus:ring-1 focus:ring-pink-500 transition-all">
          </div>

          <div>
            <label class="block text-xs font-semibold text-purple-900 mb-1">Bairro *</label>
            <input type="text" id="campoBairro" list="listaBairrosSugestoes" required placeholder="Ex: Tijuca, Centro..." class="w-full h-10 px-3.5 rounded-lg border border-purple-200 text-xs text-purple-950 placeholder-purple-300 focus:outline-none focus:border-pink-500 focus:ring-1 focus:ring-pink-500 transition-all">
            <datalist id="listaBairrosSugestoes"></datalist>
          </div>
        </div>

        <div>
          <label class="block text-xs font-semibold text-purple-900 mb-1">Canal de Captação / Fonte</label>
          <select id="campoFonte" class="w-full h-10 px-3 rounded-lg border border-purple-200 text-xs text-purple-950 focus:outline-none focus:border-pink-500 bg-white">
            <option value="salão">Salão</option>
            <option value="delivery">Delivery</option>
            <option value="whatsapp">WhatsApp</option>
          </select>
        </div>

        <div class="p-3.5 rounded-xl bg-purple-50/60 border border-purple-100 flex items-center justify-between">
          <div class="pr-3">
            <span class="block text-xs font-bold text-purple-950">Aceita receber promoções?</span>
            <span class="block text-[11px] text-purple-600">Envio de cupons de desconto e novidades via WhatsApp</span>
          </div>
          <label class="relative inline-flex items-center cursor-pointer shrink-0">
            <input type="checkbox" id="campoAceitaPromocoes" checked class="sr-only peer">
            <div class="w-11 h-6 bg-purple-200 peer-focus:outline-none rounded-full peer peer-checked:after:translate-x-full peer-checked:after:border-white after:content-[''] after:absolute after:top-[2px] after:left-[2px] after:bg-white after:border-purple-300 after:border after:rounded-full after:h-5 after:w-5 after:transition-all peer-checked:bg-pink-500"></div>
          </label>
        </div>

        <div class="pt-3 border-t border-purple-100 flex items-center justify-end space-x-2">
          <button type="button" onclick="fecharModalCliente()" class="px-4 py-2.5 rounded-lg border border-purple-200 text-xs font-semibold text-purple-800 hover:bg-purple-50 transition-colors">
            Cancelar
          </button>
          <button type="submit" id="btnSalvarModal" class="px-5 py-2.5 rounded-lg bg-gradient-to-r from-pink-500 to-rose-600 hover:from-pink-600 hover:to-rose-700 text-white text-xs font-semibold shadow-sm transition-all flex items-center gap-2">
            <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M5 13l4 4L19 7"/></svg>
            <span>Salvar no Disco</span>
          </button>
        </div>
      </form>
    </div>
  </div>

  <!-- ================= MODAL 3: EXCLUSÃO DE CLIENTE ================= -->
  <div id="modalExcluir" class="fixed inset-0 z-50 flex items-center justify-center p-4 bg-slate-950/70 backdrop-blur-xs hidden transition-opacity duration-200">
    <div class="bg-white rounded-xl shadow-apex-4 border border-purple-100 w-full max-w-md p-6 text-center" id="modalExcluirCard">
      <div class="w-14 h-14 rounded-full bg-rose-50 text-rose-500 mx-auto flex items-center justify-center mb-4">
        <svg class="w-7 h-7" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M19 7l-.867 12.142A2 2 0 0116.138 21H7.862a2 2 0 01-1.995-1.858L5 7m5 4v6m4-6v6m1-10V4a1 1 0 00-1-1h-4a1 1 0 00-1 1v3M4 7h16"/></svg>
      </div>
      <h3 class="text-base font-bold text-purple-950">Excluir Cadastro do Cliente</h3>
      <p class="text-xs text-purple-600 mt-2">Tem certeza que deseja remover o cliente <span id="excluirNomeCliente" class="font-bold text-purple-950"></span>?</p>
      <div class="mt-3 p-2.5 rounded-lg bg-purple-50 border border-purple-100 text-xs font-mono text-purple-800" id="excluirCpfCliente">000.000.000-00</div>
      <p class="text-[11px] text-rose-500 mt-2">O cliente será removido diretamente do arquivo clientes.json no disco.</p>

      <div class="mt-6 flex items-center justify-center space-x-3">
        <button onclick="fecharModalExcluir()" class="w-1/2 py-2.5 rounded-lg border border-purple-200 text-xs font-semibold text-purple-800 hover:bg-purple-50 transition-colors">Cancelar</button>
        <button onclick="confirmarExclusao()" class="w-1/2 py-2.5 rounded-lg bg-rose-600 hover:bg-rose-700 text-white text-xs font-semibold shadow-sm transition-colors flex items-center justify-center gap-1.5">
          <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M19 7l-.867 12.142A2 2 0 0116.138 21H7.862a2 2 0 01-1.995-1.858L5 7m5 4v6m4-6v6m1-10V4a1 1 0 00-1-1h-4a1 1 0 00-1 1v3M4 7h16"/></svg>
          <span>Sim, Excluir do Disco</span>
        </button>
      </div>
    </div>
  </div>

  <!-- ================= MODAL 4: SINCRONIZAÇÃO JSON ================= -->
  <div id="modalJson" class="fixed inset-0 z-50 flex items-center justify-center p-4 bg-slate-950/70 backdrop-blur-xs hidden transition-opacity duration-200">
    <div class="bg-white rounded-xl shadow-apex-4 border border-purple-100 w-full max-w-xl overflow-hidden" id="modalJsonCard">
      <div class="px-6 py-4 border-b border-purple-100 bg-purple-50/50 flex items-center justify-between">
        <div>
          <h3 class="text-base font-bold text-purple-950">Sincronização com Arquivos JSON</h3>
          <p class="text-xs text-purple-600">Exporte ou importe a base compatível com <code class="font-mono text-pink-600 font-bold">clientes.json</code> e <code class="font-mono text-purple-700 font-bold">pedidos.json</code></p>
        </div>
        <button onclick="fecharModalJson()" class="text-purple-400 hover:text-purple-600 p-1 rounded-lg">
          <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M6 18L18 6M6 6l12 12"/></svg>
        </button>
      </div>

      <div class="p-6 space-y-4">
        <div class="flex items-center space-x-2 border-b border-purple-100 pb-2">
          <button id="tabJsonClientes" onclick="alternarTabJson('clientes')" class="px-3 py-1.5 rounded-lg text-xs font-bold bg-pink-500 text-white">clientes.json</button>
          <button id="tabJsonPedidos" onclick="alternarTabJson('pedidos')" class="px-3 py-1.5 rounded-lg text-xs font-semibold text-purple-700 hover:bg-purple-100">pedidos.json</button>
        </div>

        <textarea id="jsonArea" rows="8" class="w-full p-3 rounded-lg border border-purple-200 font-mono text-[11px] text-purple-950 bg-purple-50/40 focus:outline-none focus:border-pink-500 leading-relaxed"></textarea>

        <div class="flex flex-wrap items-center justify-between gap-2 pt-2">
          <div class="flex items-center space-x-2">
            <button onclick="copiarJson()" class="px-3 py-2 rounded-lg border border-purple-200 text-xs font-semibold text-purple-800 hover:bg-purple-50 flex items-center gap-1.5 transition-colors">
              <svg class="w-4 h-4 text-purple-600" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M8 5H6a2 2 0 00-2 2v12a2 2 0 002 2h10a2 2 0 002-2v-1M8 5a2 2 0 002 2h2a2 2 0 002-2M8 5a2 2 0 012-2h2a2 2 0 012 2m0 0h2a2 2 0 012 2v3m2 4H10m0 0l3-3m-3 3l3 3"/></svg>
              <span>Copiar JSON</span>
            </button>
            <button onclick="baixarArquivoJson()" class="px-3 py-2 rounded-lg bg-purple-950 hover:bg-purple-900 text-white text-xs font-semibold flex items-center gap-1.5 transition-colors">
              <svg class="w-4 h-4 text-yellow-400" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M4 16v1a3 3 0 003 3h10a3 3 0 003-3v-1m-4-4l-4 4m0 0l-4-4m4 4V4"/></svg>
              <span id="lblDownloadJson">Baixar clientes.json</span>
            </button>
          </div>
          <button onclick="carregarJsonDoTextarea()" class="px-4 py-2 rounded-lg bg-gradient-to-r from-pink-500 to-rose-600 hover:from-pink-600 hover:to-rose-700 text-white text-xs font-semibold shadow-xs transition-colors flex items-center gap-1.5">
            <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M4 4v5h.582m15.356 2A8.001 8.001 0 004.582 9m0 0H9m11 11v-5h-.581m0 0a8.003 8.003 0 01-15.357-2m15.357 2H15"/></svg>
            <span>Gravar no Disco</span>
          </button>
        </div>
      </div>
    </div>
  </div>

  <!-- ================= MODAL 5: STATUS DE SINCRONIZAÇÃO EM DISCO ================= -->
  <div id="modalSyncInfo" class="fixed inset-0 z-50 flex items-center justify-center p-4 bg-slate-950/70 backdrop-blur-xs hidden transition-opacity duration-200">
    <div class="bg-white rounded-xl shadow-apex-4 border border-purple-100 w-full max-w-lg p-6 space-y-4" id="modalSyncInfoCard">
      <div class="flex items-center justify-between pb-3 border-b border-purple-100">
        <div class="flex items-center space-x-2.5">
          <span id="modalSyncIcon" class="w-3 h-3 rounded-full bg-pink-500 animate-pulse"></span>
          <h3 class="text-sm font-bold text-purple-950">Status da Sincronização em Disco</h3>
        </div>
        <button onclick="fecharModalSincronizacaoInfo()" class="text-purple-400 hover:text-purple-600 p-1 rounded-lg">
          <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M6 18L18 6M6 6l12 12"/></svg>
        </button>
      </div>

      <div class="space-y-3 text-xs text-purple-900">
        <p id="modalSyncDescricao">
          O servidor local Python está ativo em <code class="font-mono text-pink-600 bg-pink-50 px-1 py-0.5 rounded font-bold">http://localhost:8000</code>. Todas as alterações feitas na tela são gravadas diretamente no arquivo <code class="font-mono text-purple-950 font-bold">clientes.json</code>.
        </p>

        <div class="p-3.5 rounded-xl bg-purple-50/50 border border-purple-100 space-y-2">
          <div class="flex items-center justify-between font-semibold">
            <span>Caminho do arquivo:</span>
            <code class="text-purple-950 font-mono text-[11px]">clientes.json</code>
          </div>
          <div class="flex items-center justify-between font-semibold">
            <span>Total no arquivo:</span>
            <span id="modalSyncTotalClientes" class="text-pink-600 font-bold">70 clientes</span>
          </div>
          <div class="flex items-center justify-between font-semibold">
            <span>Método de gravação:</span>
            <span id="modalSyncMetodo" class="text-purple-700 font-bold">Servidor Python (Porta 8000)</span>
          </div>
        </div>

        <div id="boxConectarArquivo" class="pt-2">
          <button onclick="conectarArquivoDireto()" class="w-full py-2 px-3 rounded-lg border border-purple-200 hover:bg-purple-50 font-semibold text-purple-800 flex items-center justify-center gap-2 transition-colors">
            <svg class="w-4 h-4 text-purple-600" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M5 19a2 2 0 01-2-2V7a2 2 0 012-2h4l2 2h4a2 2 0 012 2v1M5 19h14a2 2 0 002-2v-5a2 2 0 00-2-2H9a2 2 0 00-2 2v5a2 2 0 01-2 2z"/></svg>
            <span>Conectar Arquivo clientes.json do Disco (File System API)</span>
          </button>
        </div>
      </div>

      <div class="pt-2 flex justify-end">
        <button onclick="fecharModalSincronizacaoInfo()" class="px-4 py-2 rounded-lg bg-purple-950 hover:bg-purple-900 text-white text-xs font-semibold transition-colors">
          Entendido
        </button>
      </div>
    </div>
  </div>

  <!-- ================= SISTEMA DE TOAST NOTIFICATIONS ================= -->
  <div id="toastContainer" class="fixed bottom-5 right-5 z-50 flex flex-col space-y-2 pointer-events-none"></div>

  <!-- ================= LÓGICA JAVASCRIPT COMPLETA ================= -->
  <script>
    const API_BASE = (window.location.protocol.startsWith('http')) 
      ? window.location.origin 
      : 'http://localhost:8000';

    let clientes = [];
    let pedidos = [];
    let telaAtual = "resumo";
    let jsonTabAtiva = "clientes";
    let clienteParaExcluir = null;
    let servidorOnline = false;
    let fileHandleClientes = null;

    let paginaAtual = 1;
    let itensPorPagina = 15;

    document.addEventListener("DOMContentLoaded", async () => {{
      await carregarDados();
      iniciarRelogio();
      mudarTela("resumo");
      setInterval(checarStatusServidor, 5000);
    }});

    async function carregarDados() {{
      let carregouClientesApi = false;
      let carregouPedidosApi = false;

      try {{
        const respC = await fetch(`${{API_BASE}}/api/clientes`, {{ cache: 'no-store' }});
        if (respC.ok) {{
          const dadosC = await respC.json();
          if (Array.isArray(dadosC) && dadosC.length > 0) {{
            clientes = dadosC;
            carregouClientesApi = true;
            servidorOnline = true;
          }}
        }}
      }} catch (e) {{
        servidorOnline = false;
      }}

      try {{
        const respP = await fetch(`${{API_BASE}}/api/pedidos`, {{ cache: 'no-store' }});
        if (respP.ok) {{
          const dadosP = await respP.json();
          if (Array.isArray(dadosP) && dadosP.length > 0) {{
            pedidos = dadosP;
            carregouPedidosApi = true;
          }}
        }}
      }} catch (e) {{}}

      if (!carregouClientesApi) {{
        const salvo = localStorage.getItem("apex_restaurante_clientes");
        if (salvo) {{
          try {{ clientes = JSON.parse(salvo); }} catch(e) {{ clientes = carregarClientesEmbarcados(); }}
        }} else {{
          clientes = carregarClientesEmbarcados();
        }}
      }}

      if (!carregouPedidosApi) {{
        const salvoP = localStorage.getItem("apex_restaurante_pedidos");
        if (salvoP) {{
          try {{ pedidos = JSON.parse(salvoP); }} catch(e) {{ pedidos = carregarPedidosEmbarcados(); }}
        }} else {{
          pedidos = carregarPedidosEmbarcados();
        }}
      }}

      atualizarBadgeSincronizacao(servidorOnline ? 'servidor' : 'desconectado');
      atualizarListaBairros();
    }}

    function carregarClientesEmbarcados() {{
      try {{
        const raw = document.getElementById("initialClientesData").textContent;
        return JSON.parse(raw);
      }} catch (e) {{
        return [];
      }}
    }}

    function carregarPedidosEmbarcados() {{
      try {{
        const raw = document.getElementById("initialPedidosData").textContent;
        return JSON.parse(raw);
      }} catch (e) {{
        return [];
      }}
    }}

    async function salvarClientesDisco() {{
      localStorage.setItem("apex_restaurante_clientes", JSON.stringify(clientes));

      try {{
        const resp = await fetch(`${{API_BASE}}/api/clientes`, {{
          method: 'POST',
          headers: {{ 'Content-Type': 'application/json; charset=utf-8' }},
          body: JSON.stringify(clientes)
        }});

        if (resp.ok) {{
          servidorOnline = true;
          atualizarBadgeSincronizacao('servidor');
          mostrarToast("✓ Gravado diretamente no arquivo clientes.json no disco!", "success");
          return true;
        }}
      }} catch (err) {{
        servidorOnline = false;
      }}

      if (fileHandleClientes) {{
        const ok = await gravarNoHandleDireto();
        if (ok) {{
          atualizarBadgeSincronizacao('arquivo_direto');
          mostrarToast("✓ Gravado diretamente no arquivo clientes.json no disco!", "success");
          return true;
        }}
      }}

      atualizarBadgeSincronizacao('desconectado');
      mostrarToast("Salvo no navegador. Para gravar em clientes.json, inicie 'python server.py'!", "danger");
      return false;
    }}

    async function checarStatusServidor() {{
      try {{
        const resp = await fetch(`${{API_BASE}}/api/status`, {{ cache: 'no-store' }});
        if (resp.ok) {{
          servidorOnline = true;
          atualizarBadgeSincronizacao('servidor');
          return true;
        }}
      }} catch (e) {{
        servidorOnline = false;
      }}

      if (fileHandleClientes) {{
        atualizarBadgeSincronizacao('arquivo_direto');
      }} else {{
        atualizarBadgeSincronizacao('desconectado');
      }}
      return false;
    }}

    function atualizarBadgeSincronizacao(tipo) {{
      const topBadge = document.getElementById("topbarSyncBadge");
      const sideText = document.getElementById("sideSyncStatus");

      if (tipo === 'servidor') {{
        topBadge.className = "flex items-center space-x-1.5 px-2.5 py-1.5 rounded-lg border text-xs font-bold transition-all bg-pink-50 text-pink-700 border-pink-200 hover:bg-pink-100 cursor-pointer";
        topBadge.innerHTML = `<span class="w-2 h-2 rounded-full bg-pink-500 animate-pulse"></span><span id="topbarSyncText" class="hidden sm:inline">Disco Ativo (server.py)</span>`;
        sideText.className = "flex items-center gap-1.5 text-pink-400 font-semibold truncate";
        sideText.innerHTML = `<span class="w-2 h-2 rounded-full bg-pink-500 animate-pulse"></span>Disco Conectado`;
      }} else if (tipo === 'arquivo_direto') {{
        topBadge.className = "flex items-center space-x-1.5 px-2.5 py-1.5 rounded-lg border text-xs font-bold transition-all bg-purple-50 text-purple-700 border-purple-200 hover:bg-purple-100 cursor-pointer";
        topBadge.innerHTML = `<span class="w-2 h-2 rounded-full bg-purple-500 animate-pulse"></span><span id="topbarSyncText" class="hidden sm:inline">Arquivo Vinculado</span>`;
        sideText.className = "flex items-center gap-1.5 text-purple-300 font-semibold truncate";
        sideText.innerHTML = `<span class="w-2 h-2 rounded-full bg-purple-400 animate-pulse"></span>Arquivo Direto`;
      }} else {{
        topBadge.className = "flex items-center space-x-1.5 px-2.5 py-1.5 rounded-lg border text-xs font-bold transition-all bg-amber-50 text-amber-700 border-amber-200 hover:bg-amber-100 cursor-pointer";
        topBadge.innerHTML = `<span class="w-2 h-2 rounded-full bg-amber-500"></span><span id="topbarSyncText" class="hidden sm:inline">Offline (Sem Disco)</span>`;
        sideText.className = "flex items-center gap-1.5 text-yellow-400 font-semibold truncate";
        sideText.innerHTML = `<span class="w-2 h-2 rounded-full bg-yellow-400"></span>Gravação Local`;
      }}
    }}

    function abrirModalSincronizacaoInfo() {{
      const desc = document.getElementById("modalSyncDescricao");
      const metodo = document.getElementById("modalSyncMetodo");
      const total = document.getElementById("modalSyncTotalClientes");
      const icon = document.getElementById("modalSyncIcon");

      total.textContent = `${{clientes.length}} clientes`;

      if (servidorOnline) {{
        icon.className = "w-3 h-3 rounded-full bg-pink-500 animate-pulse";
        metodo.textContent = "Servidor Python (Porta 8000)";
        metodo.className = "text-pink-600 font-bold";
        desc.innerHTML = `O servidor Python local está <b>ATIVO</b> na porta 8000. Qualquer edição, adição ou exclusão que você fizer no app é gravada <b>automaticamente e de forma instantânea</b> no arquivo <code class="font-mono text-purple-950 font-bold">clientes.json</code> no seu disco.`;
      }} else if (fileHandleClientes) {{
        icon.className = "w-3 h-3 rounded-full bg-purple-500 animate-pulse";
        metodo.textContent = "Gravação Direta no Arquivo (File System API)";
        metodo.className = "text-purple-700 font-bold";
        desc.innerHTML = `O navegador está conectado diretamente ao arquivo <code class="font-mono text-purple-950 font-bold">clientes.json</code> através do handle nativo. As modificações são salvas diretamente no disco.`;
      }} else {{
        icon.className = "w-3 h-3 rounded-full bg-amber-500";
        metodo.textContent = "Apenas Memória Local (Servidor Offline)";
        metodo.className = "text-amber-700 font-bold";
        desc.innerHTML = `O servidor Python não foi detectado em <code class="font-mono">http://localhost:8000</code>. Para gravar no disco, inicie: <code class="font-mono bg-purple-950 text-amber-300 px-2 py-1 rounded block mt-1">python server.py</code>`;
      }}

      document.getElementById("modalSyncInfo").classList.remove("hidden");
    }}

    function fecharModalSincronizacaoInfo() {{
      document.getElementById("modalSyncInfo").classList.add("hidden");
    }}

    async function conectarArquivoDireto() {{
      if ('showOpenFilePicker' in window) {{
        try {{
          const [handle] = await window.showOpenFilePicker({{
            types: [{{
              description: 'Arquivo clientes.json',
              accept: {{ 'application/json': ['.json'] }}
            }}]
          }});
          fileHandleClientes = handle;
          await gravarNoHandleDireto();
          atualizarBadgeSincronizacao('arquivo_direto');
          fecharModalSincronizacaoInfo();
          mostrarToast('Arquivo clientes.json conectado com sucesso!', 'success');
        }} catch (e) {{}}
      }} else {{
        mostrarToast('Use "python server.py" no terminal para gravação automática em disco.', 'info');
      }}
    }}

    async function gravarNoHandleDireto() {{
      if (!fileHandleClientes) return false;
      try {{
        const writable = await fileHandleClientes.createWritable();
        await writable.write(JSON.stringify(clientes, null, 2));
        await writable.close();
        return true;
      }} catch (err) {{
        return false;
      }}
    }}

    function mudarTela(tela) {{
      telaAtual = tela;

      const viewResumo = document.getElementById("telaResumo");
      const viewClientes = document.getElementById("telaClientes");

      const navBtnResumo = document.getElementById("navBtnResumo");
      const navBtnClientes = document.getElementById("navBtnClientes");
      const navDotResumo = document.getElementById("navDotResumo");
      const navDotClientes = document.getElementById("navDotClientes");

      const tabSwitcherResumo = document.getElementById("tabSwitcherResumo");
      const tabSwitcherClientes = document.getElementById("tabSwitcherClientes");

      const mobileTabResumo = document.getElementById("mobileTabResumo");
      const mobileTabClientes = document.getElementById("mobileTabClientes");

      const topbarBreadcrumb = document.getElementById("topbarBreadcrumb");
      const topbarTitle = document.getElementById("topbarTitle");

      if (tela === "resumo") {{
        viewResumo.classList.remove("hidden");
        viewClientes.classList.add("hidden");

        navBtnResumo.className = "w-full flex items-center justify-between px-3.5 py-2.5 rounded-xl font-medium text-xs transition-all bg-gradient-to-r from-pink-500 to-rose-500 text-white shadow-md shadow-pink-950/40";
        navBtnClientes.className = "w-full flex items-center justify-between px-3.5 py-2.5 rounded-xl font-medium text-xs text-purple-200 hover:text-white hover:bg-purple-900/50 transition-colors";
        navDotResumo.classList.remove("hidden");
        navDotClientes.classList.add("hidden");

        if (tabSwitcherResumo) tabSwitcherResumo.className = "px-3.5 py-1.5 rounded-lg text-xs font-bold transition-all bg-white text-purple-950 shadow-xs flex items-center gap-1.5";
        if (tabSwitcherClientes) tabSwitcherClientes.className = "px-3.5 py-1.5 rounded-lg text-xs font-semibold text-purple-700 hover:text-purple-950 transition-all flex items-center gap-1.5";

        if (mobileTabResumo) mobileTabResumo.className = "flex-1 py-1.5 px-2 rounded-lg text-xs font-bold bg-gradient-to-r from-pink-500 to-rose-500 text-white text-center flex items-center justify-center gap-1.5 shadow-xs";
        if (mobileTabClientes) mobileTabClientes.className = "flex-1 py-1.5 px-2 rounded-lg text-xs font-medium text-purple-700 bg-purple-50 hover:bg-purple-100 text-center flex items-center justify-center gap-1.5";

        topbarBreadcrumb.textContent = "Resumo do Restaurante";
        topbarTitle.textContent = "Painel de Resumo Operacional";

        renderizarTelaResumo();
      }} else {{
        viewResumo.classList.add("hidden");
        viewClientes.classList.remove("hidden");

        navBtnResumo.className = "w-full flex items-center justify-between px-3.5 py-2.5 rounded-xl font-medium text-xs text-purple-200 hover:text-white hover:bg-purple-900/50 transition-colors";
        navBtnClientes.className = "w-full flex items-center justify-between px-3.5 py-2.5 rounded-xl font-medium text-xs transition-all bg-gradient-to-r from-pink-500 to-rose-500 text-white shadow-md shadow-pink-950/40";
        navDotResumo.classList.add("hidden");
        navDotClientes.classList.remove("hidden");

        if (tabSwitcherResumo) tabSwitcherResumo.className = "px-3.5 py-1.5 rounded-lg text-xs font-semibold text-purple-700 hover:text-purple-950 transition-all flex items-center gap-1.5";
        if (tabSwitcherClientes) tabSwitcherClientes.className = "px-3.5 py-1.5 rounded-lg text-xs font-bold transition-all bg-white text-purple-950 shadow-xs flex items-center gap-1.5";

        if (mobileTabResumo) mobileTabResumo.className = "flex-1 py-1.5 px-2 rounded-lg text-xs font-medium text-purple-700 bg-purple-50 hover:bg-purple-100 text-center flex items-center justify-center gap-1.5";
        if (mobileTabClientes) mobileTabClientes.className = "flex-1 py-1.5 px-2 rounded-lg text-xs font-bold bg-gradient-to-r from-pink-500 to-rose-500 text-white text-center flex items-center justify-center gap-1.5 shadow-xs";

        topbarBreadcrumb.textContent = "Gestão de Clientes";
        topbarTitle.textContent = "Controle de Base & Histórico";

        renderizarTabelaClientes();
      }}

      const sidebar = document.getElementById("mainSidebar");
      const overlay = document.getElementById("sidebarOverlay");
      if (!sidebar.classList.contains("-translate-x-full") && window.innerWidth < 1024) {{
        toggleSidebar();
      }}
    }}

    function renderizarTelaResumo() {{
      const unidadeFiltro = document.getElementById("seletorUnidadeResumo").value;
      const pedidosFiltrados = unidadeFiltro === "todas" 
        ? pedidos 
        : pedidos.filter(p => p.unidade === unidadeFiltro);

      const totalPedidos = pedidosFiltrados.length;
      const faturamentoTotal = pedidosFiltrados.reduce((acc, p) => acc + (p.total || 0), 0);
      const subtotalTotal = pedidosFiltrados.reduce((acc, p) => acc + (p.subtotal || 0), 0);
      const taxasTotal = pedidosFiltrados.reduce((acc, p) => acc + (p.taxa || 0), 0);
      const ticketMedio = totalPedidos > 0 ? (faturamentoTotal / totalPedidos) : 0;

      const totalClientes = clientes.length;
      const clientesOptIn = clientes.filter(c => c.aceita_promocoes).length;
      const percOptIn = totalClientes > 0 ? Math.round((clientesOptIn / totalClientes) * 100) : 0;

      const qtdMesa = pedidosFiltrados.filter(p => p.tipo === "mesa").length;
      const qtdDelivery = pedidosFiltrados.filter(p => p.tipo === "delivery").length;
      const qtdBalcao = pedidosFiltrados.filter(p => p.tipo === "balcão").length;

      document.getElementById("kpiResumoTotalPedidos").textContent = totalPedidos;
      document.getElementById("kpiResumoDetalhePedidos").textContent = `Mesa: ${{qtdMesa}} | Delivery: ${{qtdDelivery}} | Balcão: ${{qtdBalcao}}`;

      document.getElementById("kpiResumoFaturamento").textContent = faturamentoTotal.toLocaleString('pt-BR', {{ style: 'currency', currency: 'BRL' }});
      document.getElementById("kpiResumoSubtotalTaxa").textContent = `Subtotal: ${{subtotalTotal.toLocaleString('pt-BR', {{ style: 'currency', currency: 'BRL' }})}} | Taxas: ${{taxasTotal.toLocaleString('pt-BR', {{ style: 'currency', currency: 'BRL' }})}}`;

      document.getElementById("kpiResumoTicketMedio").textContent = ticketMedio.toLocaleString('pt-BR', {{ style: 'currency', currency: 'BRL' }});
      document.getElementById("kpiResumoTotalClientes").textContent = totalClientes;
      document.getElementById("kpiResumoOptInBadge").textContent = `${{percOptIn}}% Opt-in`;
      document.getElementById("kpiResumoDetalheClientes").textContent = `${{clientesOptIn}} aceitam promoções e ofertas`;

      document.getElementById("sideTotalPedidos").textContent = pedidos.length;
      document.getElementById("sideTotalClientes").textContent = clientes.length;
      const fatGeral = pedidos.reduce((a, b) => a + (b.total || 0), 0);
      document.getElementById("sideFaturamento").textContent = fatGeral.toLocaleString('pt-BR', {{ style: 'currency', currency: 'BRL' }});
      const tkgGeral = pedidos.length > 0 ? fatGeral / pedidos.length : 0;
      document.getElementById("sideTicketMedio").textContent = tkgGeral.toLocaleString('pt-BR', {{ style: 'currency', currency: 'BRL' }});

      renderizarDonutModalidades(qtdMesa, qtdDelivery, qtdBalcao, totalPedidos);
      renderizarBarrasUnidades();
      renderizarBarrasItens(pedidosFiltrados);
      renderizarUltimosPedidos(pedidosFiltrados);
    }}

    function atualizarResumoPorUnidade() {{
      renderizarTelaResumo();
    }}

    function renderizarDonutModalidades(mesa, delivery, balcao, total) {{
      document.getElementById("donutCentroPedidos").textContent = total;
      const percMesa = total > 0 ? Math.round((mesa / total) * 100) : 0;
      const percDelivery = total > 0 ? Math.round((delivery / total) * 100) : 0;
      const percBalcao = total > 0 ? (100 - percMesa - percDelivery) : 0;

      document.getElementById("lblQtdMesa").textContent = `${{mesa}} (${{percMesa}}%)`;
      document.getElementById("lblQtdDelivery").textContent = `${{delivery}} (${{percDelivery}}%)`;
      document.getElementById("lblQtdBalcao").textContent = `${{balcao}} (${{percBalcao}}%)`;

      const circ = 238.76;
      const lenMesa = (mesa / (total || 1)) * circ;
      const lenDelivery = (delivery / (total || 1)) * circ;
      const lenBalcao = (balcao / (total || 1)) * circ;

      const cMesa = document.getElementById("donutMesa");
      const cDelivery = document.getElementById("donutDelivery");
      const cBalcao = document.getElementById("donutBalcao");

      if (cMesa) {{
        cMesa.style.strokeDasharray = `${{lenMesa}} ${{circ - lenMesa}}`;
        cMesa.style.strokeDashoffset = "0";
      }}
      if (cDelivery) {{
        cDelivery.style.strokeDasharray = `${{lenDelivery}} ${{circ - lenDelivery}}`;
        cDelivery.style.strokeDashoffset = `-${{lenMesa}}`;
      }}
      if (cBalcao) {{
        cBalcao.style.strokeDasharray = `${{lenBalcao}} ${{circ - lenBalcao}}`;
        cBalcao.style.strokeDashoffset = `-${{lenMesa + lenDelivery}}`;
      }}
    }}

    function renderizarBarrasUnidades() {{
      const container = document.getElementById("barrasUnidadesContainer");
      const unidades = {{ "Barra da Tijuca": {{ count: 0, total: 0 }}, "Tijuca": {{ count: 0, total: 0 }}, "Copacabana": {{ count: 0, total: 0 }}, "Centro": {{ count: 0, total: 0 }} }};

      pedidos.forEach(p => {{
        const u = p.unidade || "Outros";
        if (!unidades[u]) unidades[u] = {{ count: 0, total: 0 }};
        unidades[u].count += 1;
        unidades[u].total += (p.total || 0);
      }});

      const ordenadas = Object.entries(unidades).sort((a, b) => b[1].total - a[1].total);
      const maxTotal = ordenadas[0] ? ordenadas[0][1].total : 1;

      // Paleta: Rosa, Roxo, Laranja e Amarelo
      const cores = ['bg-pink-500', 'bg-purple-600', 'bg-orange-500', 'bg-yellow-500'];

      container.innerHTML = ordenadas.map(([unidade, dados], i) => {{
        const perc = Math.round((dados.total / maxTotal) * 100);
        const cor = cores[i % cores.length];
        return `
          <div>
            <div class="flex items-center justify-between text-xs mb-1">
              <span class="font-bold text-purple-950">${{unidade}}</span>
              <span class="font-bold text-purple-900 tnum">${{dados.total.toLocaleString('pt-BR', {{ style: 'currency', currency: 'BRL' }})}} <span class="text-purple-400 font-normal">(${{dados.count}} ped.)</span></span>
            </div>
            <div class="w-full h-2.5 bg-purple-50 rounded-full overflow-hidden">
              <div class="h-full ${{cor}} rounded-full transition-all duration-500" style="width: ${{perc}}%"></div>
            </div>
          </div>
        `;
      }}).join('');
    }}

    function renderizarBarrasItens(listaPedidos) {{
      const container = document.getElementById("barrasItensContainer");
      const contagem = {{}};

      listaPedidos.forEach(p => {{
        (p.itens || []).forEach(it => {{
          const nome = it.item || "Item";
          contagem[nome] = (contagem[nome] || 0) + (it.quantidade || 0);
        }});
      }});

      const ordenados = Object.entries(contagem).sort((a, b) => b[1] - a[1]).slice(0, 5);
      const maxQtd = ordenados[0] ? ordenados[0][1] : 1;

      // Paleta: Rosa (#EC4899), Roxo (#8B5CF6), Laranja (#F97316), Amarelo (#EAB308), Fúcsia (#D946EF)
      const coresDegrade = ['#EC4899', '#8B5CF6', '#F97316', '#EAB308', '#D946EF'];

      container.innerHTML = ordenados.map(([item, qtd], i) => {{
        const perc = Math.round((qtd / maxQtd) * 100);
        const cor = coresDegrade[i % coresDegrade.length];
        return `
          <div>
            <div class="flex items-center justify-between text-xs mb-1">
              <span class="font-medium text-purple-900 truncate max-w-[150px]">${{item}}</span>
              <span class="font-bold text-purple-950 tnum">${{qtd}} vendidos</span>
            </div>
            <div class="w-full h-2.5 bg-purple-50 rounded-full overflow-hidden">
              <div class="h-full rounded-full transition-all duration-500" style="width: ${{perc}}%; background-color: ${{cor}}"></div>
            </div>
          </div>
        `;
      }}).join('');
    }}

    function renderizarUltimosPedidos(listaPedidos) {{
      const tbody = document.getElementById("tabelaUltimosPedidosCorpo");
      const ultimos = [...listaPedidos].reverse().slice(0, 8);

      tbody.innerHTML = ultimos.map(p => {{
        const clienteObj = clientes.find(c => c.cpf.replace(/\\D/g, '') === (p.cpf_cliente || '').replace(/\\D/g, ''));
        const nomeCliente = clienteObj ? clienteObj.nome : 'Cliente Cadastrado';
        const cpfFormatado = formatarCpfSimples(p.cpf_cliente);

        const tipoBadge = {{
          'mesa': '<span class="px-2 py-0.5 rounded text-[10px] font-bold bg-purple-50 text-purple-700 border border-purple-200">Mesa</span>',
          'delivery': '<span class="px-2 py-0.5 rounded text-[10px] font-bold bg-pink-50 text-pink-700 border border-pink-200">Delivery</span>',
          'balcão': '<span class="px-2 py-0.5 rounded text-[10px] font-bold bg-orange-50 text-orange-700 border border-orange-200">Balcão</span>'
        }}[(p.tipo || '').toLowerCase()] || `<span class="px-2 py-0.5 rounded text-[10px] font-bold bg-purple-50 text-purple-700">${{p.tipo}}</span>`;

        const itensResumo = (p.itens || []).map(it => `${{it.quantidade}}x ${{it.item}}`).join(', ');

        return `
          <tr class="hover:bg-purple-50/60 transition-colors">
            <td class="py-2.5 px-3 sm:px-4 font-mono font-bold text-purple-950">#${{p.id}}</td>
            <td class="py-2.5 px-3 sm:px-4 text-[11px] text-purple-500 font-mono tnum whitespace-nowrap">${{p.data_hora}}</td>
            <td class="py-2.5 px-3 sm:px-4">
              <span class="font-bold text-purple-950 block truncate max-w-[150px]">${{nomeCliente}}</span>
              <span class="text-[10px] text-purple-400 font-mono">${{cpfFormatado}}</span>
            </td>
            <td class="py-2.5 px-3 sm:px-4 font-medium text-purple-900 whitespace-nowrap">${{p.unidade}}</td>
            <td class="py-2.5 px-3 sm:px-4 whitespace-nowrap">${{tipoBadge}}</td>
            <td class="py-2.5 px-3 sm:px-4 text-purple-800 truncate max-w-[200px]" title="${{itensResumo}}">${{itensResumo}}</td>
            <td class="py-2.5 px-3 sm:px-4 text-right font-bold text-purple-950 tnum whitespace-nowrap">${{(p.total || 0).toLocaleString('pt-BR', {{ style: 'currency', currency: 'BRL' }})}}</td>
            <td class="py-2.5 px-3 sm:px-4 text-center">
              <button onclick="visualizarCliente('${{p.cpf_cliente}}')" title="Ver ficha e histórico do cliente" class="px-2 py-1 rounded bg-purple-50 hover:bg-purple-100 text-purple-800 text-[11px] font-semibold transition-colors">
                Ver Cliente
              </button>
            </td>
          </tr>
        `;
      }}).join('');
    }}

    function obterClientesFiltrados() {{
      const filtroNome = (document.getElementById("filtroNome").value || "").trim().toLowerCase();
      const filtroTelefone = (document.getElementById("filtroTelefone").value || "").replace(/\\D/g, '');
      const filtroCpf = (document.getElementById("filtroCpf").value || "").replace(/\\D/g, '');
      const filtroBairro = (document.getElementById("filtroBairroClientes").value || "").trim().toLowerCase();
      const filtroPromo = document.getElementById("filtroPromoClientes").value;
      const filtroFonte = (document.getElementById("filtroFonteClientes").value || "").trim().toLowerCase();

      return clientes.filter(c => {{
        if (filtroNome && !(c.nome || '').toLowerCase().includes(filtroNome)) return false;

        if (filtroTelefone) {{
          const telDigitos = (c.telefone || '').replace(/\\D/g, '');
          if (!telDigitos.includes(filtroTelefone)) return false;
        }}

        if (filtroCpf) {{
          const cpfDigitos = (c.cpf || '').replace(/\\D/g, '');
          if (!cpfDigitos.includes(filtroCpf)) return false;
        }}

        if (filtroBairro && (c.bairro || '').toLowerCase() !== filtroBairro) return false;
        if (filtroPromo === "sim" && !c.aceita_promocoes) return false;
        if (filtroPromo === "nao" && c.aceita_promocoes) return false;
        if (filtroFonte && (c.fonte || '').toLowerCase() !== filtroFonte) return false;

        return true;
      }});
    }}

    function aplicarFiltrosClientes() {{
      paginaAtual = 1;
      renderizarTabelaClientes();
    }}

    function limparFiltrosClientes() {{
      document.getElementById("filtroNome").value = "";
      document.getElementById("filtroTelefone").value = "";
      document.getElementById("filtroCpf").value = "";
      document.getElementById("filtroBairroClientes").value = "";
      document.getElementById("filtroPromoClientes").value = "";
      document.getElementById("filtroFonteClientes").value = "";
      paginaAtual = 1;
      renderizarTabelaClientes();
      mostrarToast("Filtros de busca limpos.", "info");
    }}

    function renderizarTabelaClientes() {{
      const filtrados = obterClientesFiltrados();
      const tbody = document.getElementById("tabelaClientesCorpo");
      const empty = document.getElementById("emptyStateClientes");
      const badgeContador = document.getElementById("badgeContadorClientes");

      badgeContador.textContent = `${{filtrados.length}} de ${{clientes.length}} clientes`;

      if (filtrados.length === 0) {{
        tbody.innerHTML = "";
        empty.classList.remove("hidden");
        document.getElementById("tfootTotalClientes").textContent = "0 clientes";
        document.getElementById("tfootBairrosClientes").textContent = "0 bairros";
        document.getElementById("tfootConsumoAcumulado").textContent = "R$ 0,00";
        document.getElementById("tfootOptInClientes").textContent = "0 opt-in";
        atualizarBotoesPaginacao(0);
        return;
      }}

      empty.classList.add("hidden");

      const totalItens = filtrados.length;
      let inicio = 0;
      let fim = totalItens;

      if (itensPorPagina !== "todos") {{
        const perPage = parseInt(itensPorPagina, 10);
        const totalPaginas = Math.ceil(totalItens / perPage) || 1;
        if (paginaAtual > totalPaginas) paginaAtual = totalPaginas;
        inicio = (paginaAtual - 1) * perPage;
        fim = inicio + perPage;
      }}

      const clientesPagina = filtrados.slice(inicio, fim);

      // Paleta com Rosa, Roxo, Amarelo e Laranja para Avatares
      const coresAvatar = [
        'bg-pink-100 text-pink-700',
        'bg-purple-100 text-purple-700',
        'bg-orange-100 text-orange-700',
        'bg-yellow-100 text-yellow-800',
        'bg-fuchsia-100 text-fuchsia-700'
      ];

      tbody.innerHTML = clientesPagina.map((cliente, idx) => {{
        const indiceReal = inicio + idx + 1;
        const iniciais = (cliente.nome || 'CL').split(' ').map(n => n[0]).slice(0, 2).join('').toUpperCase();
        const corAvatar = coresAvatar[indiceReal % coresAvatar.length];

        const cpfFormatado = formatarCpfSimples(cliente.cpf);
        const telFormatado = formatarTelefoneSimples(cliente.telefone);
        const telLimpo = (cliente.telefone || '').replace(/\\D/g, '');
        const waLink = telLimpo ? `https://wa.me/55${{telLimpo}}` : '#';

        const stats = calcularStatsCliente(cliente.cpf);

        const promoBadge = cliente.aceita_promocoes
          ? `<span class="inline-flex items-center gap-1 px-2.5 py-0.5 rounded-full text-[10px] font-bold bg-pink-50 text-pink-700 border border-pink-200">
              <span class="w-1.5 h-1.5 rounded-full bg-pink-500"></span> Sim
             </span>`
          : `<span class="inline-flex items-center gap-1 px-2.5 py-0.5 rounded-full text-[10px] font-medium bg-purple-50 text-purple-500 border border-purple-100">
              <span class="w-1.5 h-1.5 rounded-full bg-purple-300"></span> Não
             </span>`;

        const canalBadge = {{
          'delivery': '<span class="px-2 py-0.5 rounded text-[10px] font-semibold bg-pink-50 text-pink-700 border border-pink-200">Delivery</span>',
          'salão': '<span class="px-2 py-0.5 rounded text-[10px] font-semibold bg-purple-50 text-purple-700 border border-purple-200">Salão</span>',
          'whatsapp': '<span class="px-2 py-0.5 rounded text-[10px] font-semibold bg-orange-50 text-orange-700 border border-orange-200">WhatsApp</span>'
        }}[(cliente.fonte || 'salão').toLowerCase()] || `<span class="px-2 py-0.5 rounded text-[10px] font-semibold bg-purple-50 text-purple-700">${{cliente.fonte}}</span>`;

        return `
          <tr class="hover:bg-purple-50/50 transition-colors">
            <td class="py-2.5 px-3 sm:px-4 font-mono text-[11px] text-purple-400">${{indiceReal}}</td>
            <td class="py-2.5 px-3 sm:px-4">
              <div class="flex items-center space-x-2.5">
                <div class="w-8 h-8 rounded-full ${{corAvatar}} flex items-center justify-center font-bold text-xs shrink-0 shadow-xs">
                  ${{iniciais}}
                </div>
                <div class="min-w-0">
                  <button onclick="visualizarCliente('${{cliente.cpf}}')" class="font-bold text-purple-950 hover:text-pink-600 text-left block leading-tight truncate max-w-[160px] sm:max-w-[200px]">
                    ${{cliente.nome}}
                  </button>
                  <span class="text-[10px] text-purple-400">Cadastrado: ${{cliente.cadastrado_em || '-'}}</span>
                </div>
              </div>
            </td>
            <td class="py-2.5 px-3 sm:px-4 font-mono text-xs text-purple-900 tnum whitespace-nowrap">${{cpfFormatado}}</td>
            <td class="py-2.5 px-3 sm:px-4 font-mono text-xs text-purple-900 whitespace-nowrap">
              <div class="flex items-center space-x-1.5">
                <span>${{telFormatado}}</span>
                ${{telLimpo ? `
                  <a href="${{waLink}}" target="_blank" title="Chamar no WhatsApp" class="text-pink-600 hover:text-pink-700 p-0.5 hover:bg-pink-50 rounded">
                    <svg class="w-3.5 h-3.5" fill="currentColor" viewBox="0 0 24 24"><path d="M.057 24l1.687-6.163c-1.041-1.804-1.588-3.849-1.587-5.946.003-6.556 5.338-11.891 11.893-11.891 3.181.001 6.167 1.24 8.413 3.488 2.245 2.248 3.481 5.236 3.48 8.414-.003 6.557-5.338 11.892-11.893 11.892-1.99-.001-3.951-.5-5.688-1.448l-6.305 1.654zm6.597-3.807c1.676.995 3.276 1.591 5.392 1.592 5.448 0 9.886-4.434 9.889-9.885.002-5.462-4.415-9.89-9.881-9.892-5.452 0-9.887 4.434-9.889 9.884-.001 2.225.651 3.891 1.746 5.634l-.999 3.648 3.742-.981z"/></svg>
                  </a>
                ` : ''}}
              </div>
            </td>
            <td class="py-2.5 px-3 sm:px-4 whitespace-nowrap">
              <span class="inline-flex items-center px-2 py-0.5 rounded-md text-[11px] font-semibold bg-purple-50 text-purple-900 border border-purple-100">
                ${{cliente.bairro || 'Centro'}}
              </span>
            </td>
            <td class="py-2.5 px-3 sm:px-4 whitespace-nowrap">${{canalBadge}}</td>
            <td class="py-2.5 px-3 sm:px-4 whitespace-nowrap">
              <span class="font-bold text-purple-950 tnum">${{stats.totalGasto.toLocaleString('pt-BR', {{ style: 'currency', currency: 'BRL' }})}}</span>
              <span class="text-[10px] text-purple-500 block">${{stats.totalPedidos}} ${{stats.totalPedidos === 1 ? 'pedido' : 'pedidos'}}</span>
            </td>
            <td class="py-2.5 px-3 sm:px-4 text-center whitespace-nowrap">${{promoBadge}}</td>
            <td class="py-2.5 px-3 sm:px-4 text-right whitespace-nowrap">
              <div class="flex items-center justify-end space-x-1">
                <button onclick="visualizarCliente('${{cliente.cpf}}')" title="Visualizar ficha e pedidos" class="p-1.5 rounded-lg text-purple-600 hover:text-purple-800 hover:bg-purple-100 transition-colors">
                  <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M15 12a3 3 0 11-6 0 3 3 0 016 0z"/><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M2.458 12C3.732 7.943 7.523 5 12 5c4.478 0 8.268 2.943 9.542 7-1.274 4.057-5.064 7-9.542 7-4.477 0-8.268-2.943-9.542-7z"/></svg>
                </button>
                <button onclick="editarCliente('${{cliente.cpf}}')" title="Editar dados do cliente" class="p-1.5 rounded-lg text-pink-600 hover:text-pink-800 hover:bg-pink-50 transition-colors">
                  <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M11 5H6a2 2 0 00-2 2v11a2 2 0 002 2h11a2 2 0 002-2v-5m-1.414-9.414a2 2 0 112.828 2.828L11.828 15H9v-2.828l8.586-8.586z"/></svg>
                </button>
                <button onclick="solicitarExclusao('${{cliente.cpf}}')" title="Excluir cliente" class="p-1.5 rounded-lg text-rose-500 hover:text-rose-700 hover:bg-rose-50 transition-colors">
                  <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M19 7l-.867 12.142A2 2 0 0116.138 21H7.862a2 2 0 01-1.995-1.858L5 7m5 4v6m4-6v6m1-10V4a1 1 0 00-1-1h-4a1 1 0 00-1 1v3M4 7h16"/></svg>
                </button>
              </div>
            </td>
          </tr>
        `;
      }}).join('');

      const totalBairrosUnicos = new Set(filtrados.map(c => c.bairro).filter(Boolean)).size;
      const totalOptIn = filtrados.filter(c => c.aceita_promocoes).length;
      const somaConsumo = filtrados.reduce((acc, c) => acc + calcularStatsCliente(c.cpf).totalGasto, 0);

      document.getElementById("tfootTotalClientes").textContent = `${{filtrados.length}} cliente${{filtrados.length === 1 ? '' : 's'}}`;
      document.getElementById("tfootBairrosClientes").textContent = `${{totalBairrosUnicos}} bairros`;
      document.getElementById("tfootConsumoAcumulado").textContent = somaConsumo.toLocaleString('pt-BR', {{ style: 'currency', currency: 'BRL' }});
      document.getElementById("tfootOptInClientes").textContent = `${{totalOptIn}} opt-in`;

      atualizarBotoesPaginacao(totalItens);
    }}

    function atualizarBotoesPaginacao(totalItens) {{
      const lblInfo = document.getElementById("lblInfoPaginacao");
      const btnAnt = document.getElementById("btnPaginaAnterior");
      const btnProx = document.getElementById("btnPaginaProxima");

      if (itensPorPagina === "todos" || totalItens === 0) {{
        lblInfo.textContent = `Mostrando todos os ${{totalItens}} itens`;
        btnAnt.disabled = true;
        btnProx.disabled = true;
        return;
      }}

      const perPage = parseInt(itensPorPagina, 10);
      const totalPaginas = Math.ceil(totalItens / perPage) || 1;
      lblInfo.textContent = `Página ${{paginaAtual}} de ${{totalPaginas}}`;

      btnAnt.disabled = paginaAtual <= 1;
      btnProx.disabled = paginaAtual >= totalPaginas;
    }}

    function paginaAnterior() {{
      if (paginaAtual > 1) {{
        paginaAtual--;
        renderizarTabelaClientes();
      }}
    }}

    function proximaPagina() {{
      paginaAtual++;
      renderizarTabelaClientes();
    }}

    function mudarItensPorPagina(val) {{
      itensPorPagina = val;
      paginaAtual = 1;
      renderizarTabelaClientes();
    }}

    function calcularStatsCliente(cpf) {{
      const cleanCpf = (cpf || '').replace(/\\D/g, '');
      const pedidosDoCliente = pedidos.filter(p => (p.cpf_cliente || '').replace(/\\D/g, '') === cleanCpf);
      const totalGasto = pedidosDoCliente.reduce((acc, p) => acc + (p.total || 0), 0);
      const totalPedidos = pedidosDoCliente.length;
      const ticketMedio = totalPedidos > 0 ? (totalGasto / totalPedidos) : 0;
      return {{
        pedidos: pedidosDoCliente,
        totalGasto,
        totalPedidos,
        ticketMedio
      }};
    }}

    function visualizarCliente(cpf) {{
      const cleanCpf = (cpf || '').replace(/\\D/g, '');
      const cliente = clientes.find(c => (c.cpf || '').replace(/\\D/g, '') === cleanCpf);
      if (!cliente) return;

      const stats = calcularStatsCliente(cliente.cpf);
      const iniciais = (cliente.nome || 'CL').split(' ').map(n => n[0]).slice(0, 2).join('').toUpperCase();

      document.getElementById("viewAvatar").textContent = iniciais;
      document.getElementById("viewNomeCliente").textContent = cliente.nome;
      document.getElementById("viewSubtitulo").textContent = `Cadastrado em: ${{cliente.cadastrado_em || 'Recente'}} • Canal: ${{cliente.fonte || 'Salão'}}`;

      document.getElementById("viewCpf").textContent = formatarCpfSimples(cliente.cpf);
      document.getElementById("viewTelefone").textContent = formatarTelefoneSimples(cliente.telefone);
      
      const telLimpo = (cliente.telefone || '').replace(/\\D/g, '');
      document.getElementById("viewWaBtn").href = telLimpo ? `https://wa.me/55${{telLimpo}}` : '#';

      document.getElementById("viewBairro").textContent = cliente.bairro || 'Centro';

      document.getElementById("viewPromoBadge").innerHTML = cliente.aceita_promocoes 
        ? `<span class="inline-flex items-center gap-1 px-2 py-0.5 rounded-full text-[10px] font-bold bg-pink-50 text-pink-700 border border-pink-200">Sim (Opt-in)</span>`
        : `<span class="inline-flex items-center gap-1 px-2 py-0.5 rounded-full text-[10px] font-medium bg-purple-50 text-purple-600 border border-purple-100">Não</span>`;

      document.getElementById("viewTotalGasto").textContent = stats.totalGasto.toLocaleString('pt-BR', {{ style: 'currency', currency: 'BRL' }});
      document.getElementById("viewQtdPedidos").textContent = stats.totalPedidos;
      document.getElementById("viewTicketMedio").textContent = stats.ticketMedio.toLocaleString('pt-BR', {{ style: 'currency', currency: 'BRL' }});

      document.getElementById("viewQtdHistoricoBadge").textContent = `${{stats.totalPedidos}} pedidos encontrados`;

      const tbody = document.getElementById("viewHistoricoPedidosCorpo");
      if (stats.pedidos.length === 0) {{
        tbody.innerHTML = `<tr><td colspan="6" class="py-4 text-center text-purple-400">Nenhum pedido vinculado a este CPF até o momento.</td></tr>`;
      }} else {{
        tbody.innerHTML = stats.pedidos.map(p => {{
          const itensStr = (p.itens || []).map(it => `${{it.quantidade}}x ${{it.item}}`).join(', ');
          return `
            <tr class="hover:bg-purple-50">
              <td class="py-2 px-3 font-mono font-bold text-purple-950">#${{p.id}}</td>
              <td class="py-2 px-3 text-[11px] text-purple-500 font-mono tnum whitespace-nowrap">${{p.data_hora}}</td>
              <td class="py-2 px-3 whitespace-nowrap">${{p.unidade}}</td>
              <td class="py-2 px-3 capitalize whitespace-nowrap">${{p.tipo}}</td>
              <td class="py-2 px-3 truncate max-w-[200px]" title="${{itensStr}}">${{itensStr}}</td>
              <td class="py-2 px-3 text-right font-bold text-purple-950 tnum whitespace-nowrap">${{(p.total || 0).toLocaleString('pt-BR', {{ style: 'currency', currency: 'BRL' }})}}</td>
            </tr>
          `;
        }}).join('');
      }}

      document.getElementById("viewBtnEditar").onclick = () => {{
        fecharModalVisualizar();
        editarCliente(cliente.cpf);
      }};

      document.getElementById("modalVisualizar").classList.remove("hidden");
    }}

    function fecharModalVisualizar() {{
      document.getElementById("modalVisualizar").classList.add("hidden");
    }}

    function abrirModalCadastro() {{
      document.getElementById("modalClienteTitulo").textContent = "Adicionar Novo Cliente";
      document.getElementById("formCliente").reset();
      document.getElementById("formClienteCpfOriginal").value = "";
      document.getElementById("campoCpf").disabled = false;
      document.getElementById("campoAceitaPromocoes").checked = true;
      document.getElementById("cpfStatusBadge").textContent = "Aguardando...";
      document.getElementById("cpfStatusBadge").className = "text-[11px] font-semibold text-purple-400";
      
      document.getElementById("modalCliente").classList.remove("hidden");
      setTimeout(() => document.getElementById("campoNome").focus(), 10);
    }}

    function editarCliente(cpf) {{
      const cleanCpf = (cpf || '').replace(/\\D/g, '');
      const cliente = clientes.find(c => (c.cpf || '').replace(/\\D/g, '') === cleanCpf);
      if (!cliente) return;

      document.getElementById("modalClienteTitulo").textContent = "Editar Cadastro do Cliente";
      document.getElementById("formClienteCpfOriginal").value = cliente.cpf;
      document.getElementById("campoNome").value = cliente.nome || '';
      document.getElementById("campoCpf").value = formatarCpfSimples(cliente.cpf);
      document.getElementById("campoTelefone").value = formatarTelefoneSimples(cliente.telefone);
      document.getElementById("campoBairro").value = cliente.bairro || '';
      document.getElementById("campoFonte").value = cliente.fonte || 'salão';
      document.getElementById("campoAceitaPromocoes").checked = !!cliente.aceita_promocoes;

      formatarEValidarCpf(document.getElementById("campoCpf"));
      document.getElementById("modalCliente").classList.remove("hidden");
    }}

    function fecharModalCliente() {{
      document.getElementById("modalCliente").classList.add("hidden");
    }}

    async function salvarCliente(e) {{
      e.preventDefault();
      const cpfOriginal = document.getElementById("formClienteCpfOriginal").value.replace(/\\D/g, '');
      const nome = document.getElementById("campoNome").value.trim();
      const cpfFormatado = document.getElementById("campoCpf").value.trim();
      const cpfLimpo = cpfFormatado.replace(/\\D/g, '');
      const telefone = document.getElementById("campoTelefone").value.trim();
      const bairro = document.getElementById("campoBairro").value.trim();
      const fonte = document.getElementById("campoFonte").value;
      const aceita_promocoes = document.getElementById("campoAceitaPromocoes").checked;

      if (!validarCpf(cpfFormatado)) {{
        mostrarToast("Erro: Digite um CPF válido com dígitos verificadores corretos.", "danger");
        document.getElementById("campoCpf").focus();
        return;
      }}

      const cpfExistente = clientes.find(c => (c.cpf || '').replace(/\\D/g, '') === cpfLimpo && (c.cpf || '').replace(/\\D/g, '') !== cpfOriginal);
      if (cpfExistente) {{
        mostrarToast(`Erro: Já existe um cliente cadastrado com o CPF ${{formatarCpfSimples(cpfLimpo)}}.`, "danger");
        return;
      }}

      const agora = new Date();
      const dataHora = `${{agora.toLocaleDateString('pt-BR')}} ${{agora.toLocaleTimeString('pt-BR')}}`;

      if (cpfOriginal) {{
        const index = clientes.findIndex(c => (c.cpf || '').replace(/\\D/g, '') === cpfOriginal);
        if (index !== -1) {{
          clientes[index] = {{
            ...clientes[index],
            nome,
            cpf: cpfLimpo,
            telefone: telefone.replace(/\\D/g, ''),
            bairro,
            fonte,
            aceita_promocoes
          }};
        }}
      }} else {{
        const novoCliente = {{
          nome,
          cpf: cpfLimpo,
          telefone: telefone.replace(/\\D/g, ''),
          bairro,
          fonte,
          aceita_promocoes,
          cadastrado_em: dataHora
        }};
        clientes.unshift(novoCliente);
      }}

      await salvarClientesDisco();

      atualizarListaBairros();
      fecharModalCliente();

      if (telaAtual === "resumo") renderizarTelaResumo();
      else renderizarTabelaClientes();
    }}

    function solicitarExclusao(cpf) {{
      const cleanCpf = (cpf || '').replace(/\\D/g, '');
      const cliente = clientes.find(c => (c.cpf || '').replace(/\\D/g, '') === cleanCpf);
      if (!cliente) return;

      clienteParaExcluir = cliente;
      document.getElementById("excluirNomeCliente").textContent = cliente.nome;
      document.getElementById("excluirCpfCliente").textContent = formatarCpfSimples(cliente.cpf);

      document.getElementById("modalExcluir").classList.remove("hidden");
    }}

    function fecharModalExcluir() {{
      clienteParaExcluir = null;
      document.getElementById("modalExcluir").classList.add("hidden");
    }}

    async function confirmarExclusao() {{
      if (!clienteParaExcluir) return;

      const nome = clienteParaExcluir.nome;
      const cleanCpf = (clienteParaExcluir.cpf || '').replace(/\\D/g, '');
      clientes = clientes.filter(c => (c.cpf || '').replace(/\\D/g, '') !== cleanCpf);

      await salvarClientesDisco();

      fecharModalExcluir();

      if (telaAtual === "resumo") renderizarTelaResumo();
      else renderizarTabelaClientes();
    }}

    function validarCpf(cpf) {{
      if (!cpf || typeof cpf !== 'string') return false;
      const digitos = cpf.replace(/\\D/g, '');
      if (digitos.length !== 11) return false;
      if (/^(\\d)\\1{{10}}$/.test(digitos)) return false;

      let soma = 0;
      for (let i = 0; i < 9; i++) {{
        soma += parseInt(digitos.charAt(i), 10) * (10 - i);
      }}
      let resto = (soma * 10) % 11;
      let d1 = resto >= 10 ? 0 : resto;
      if (d1 !== parseInt(digitos.charAt(9), 10)) return false;

      soma = 0;
      for (let i = 0; i < 10; i++) {{
        soma += parseInt(digitos.charAt(i), 10) * (11 - i);
      }}
      resto = (soma * 10) % 11;
      let d2 = resto >= 10 ? 0 : resto;
      if (d2 !== parseInt(digitos.charAt(10), 10)) return false;

      return true;
    }}

    function formatarCpfSimples(valor) {{
      if (!valor) return '-';
      const nums = valor.replace(/\\D/g, '').slice(0, 11);
      if (nums.length === 11) {{
        return nums.replace(/(\\d{{3}})(\\d{{3}})(\\d{{3}})(\\d{{2}})/, '$1.$2.$3-$4');
      }}
      return valor;
    }}

    function formatarEValidarCpf(input) {{
      let nums = input.value.replace(/\\D/g, '').slice(0, 11);
      if (nums.length > 9) {{
        input.value = nums.replace(/(\\d{{3}})(\\d{{3}})(\\d{{3}})(\\d{{1,2}})/, '$1.$2.$3-$4');
      }} else if (nums.length > 6) {{
        input.value = nums.replace(/(\\d{{3}})(\\d{{3}})(\\d{{1,3}})/, '$1.$2.$3');
      }} else if (nums.length > 3) {{
        input.value = nums.replace(/(\\d{{3}})(\\d{{1,3}})/, '$1.$2');
      }} else {{
        input.value = nums;
      }}

      const badge = document.getElementById("cpfStatusBadge");
      const iconWrapper = document.getElementById("cpfIconWrapper");

      if (nums.length < 11) {{
        badge.textContent = `${{nums.length}}/11 dígitos`;
        badge.className = "text-[11px] font-semibold text-purple-400";
        input.className = "w-full h-10 pl-3.5 pr-9 rounded-lg border border-purple-200 text-xs text-purple-950 placeholder-purple-300 font-mono focus:outline-none focus:border-pink-500";
        iconWrapper.innerHTML = `<svg class="w-4 h-4 text-purple-400" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 12h6m-6 4h6m2 5H7a2 2 0 01-2-2V5a2 2 0 012-2h5.586a1 1 0 01.707.293l5.414 5.414a1 1 0 01.293.707V19a2 2 0 01-2 2z"/></svg>`;
        return;
      }}

      if (validarCpf(input.value)) {{
        badge.textContent = "✓ CPF Válido";
        badge.className = "text-[11px] font-bold text-pink-600";
        input.className = "w-full h-10 pl-3.5 pr-9 rounded-lg border border-pink-500 text-xs text-purple-950 font-mono focus:outline-none focus:border-pink-600";
        iconWrapper.innerHTML = `<svg class="w-4 h-4 text-pink-600" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M5 13l4 4L19 7"/></svg>`;
      }} else {{
        badge.textContent = "✕ CPF Inválido";
        badge.className = "text-[11px] font-bold text-rose-600";
        input.className = "w-full h-10 pl-3.5 pr-9 rounded-lg border border-rose-500 text-xs text-purple-950 font-mono focus:outline-none focus:border-rose-600";
        iconWrapper.innerHTML = `<svg class="w-4 h-4 text-rose-600" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M6 18L18 6M6 6l12 12"/></svg>`;
      }}
    }}

    function formatarTelefoneSimples(valor) {{
      if (!valor) return '-';
      const v = valor.replace(/\\D/g, '').slice(0, 11);
      if (v.length === 11) {{
        return v.replace(/^(\\d{{2}})(\\d{{5}})(\\d{{4}})/, '($1) $2-$3');
      }} else if (v.length === 10) {{
        return v.replace(/^(\\d{{2}})(\\d{{4}})(\\d{{4}})/, '($1) $2-$3');
      }}
      return valor;
    }}

    function formatarTelefone(input) {{
      let v = input.value.replace(/\\D/g, '').slice(0, 11);
      if (v.length > 10) {{
        v = v.replace(/^(\\d{{2}})(\\d{{5}})(\\d{{4}})/, '($1) $2-$3');
      }} else if (v.length > 6) {{
        v = v.replace(/^(\\d{{2}})(\\d{{4}})(\\d{{0,4}})/, '($1) $2-$3');
      }} else if (v.length > 2) {{
        v = v.replace(/^(\\d{{2}})(\\d{{0,5}})/, '($1) $2');
      }} else if (v.length > 0) {{
        v = v.replace(/^(\\d*)/, '($1');
      }}
      input.value = v;
    }}

    function atualizarListaBairros() {{
      const bairrosUnicos = [...new Set(clientes.map(c => c.bairro).filter(Boolean))].sort();

      const datalist = document.getElementById("listaBairrosSugestoes");
      if (datalist) {{
        datalist.innerHTML = bairrosUnicos.map(b => `<option value="${{b}}"></option>`).join('');
      }}

      const selectFiltro = document.getElementById("filtroBairroClientes");
      if (selectFiltro) {{
        const atual = selectFiltro.value;
        selectFiltro.innerHTML = '<option value="">Todos os Bairros</option>' + 
          bairrosUnicos.map(b => `<option value="${{b}}" ${{b === atual ? 'selected' : ''}}>${{b}}</option>`).join('');
      }}
    }}

    function iniciarRelogio() {{
      const tick = () => {{
        const agora = new Date();
        const topClock = document.getElementById("topbarClock");
        if (topClock) topClock.textContent = agora.toLocaleTimeString('pt-BR');
      }};
      tick();
      setInterval(tick, 1000);
    }}

    function toggleSidebar() {{
      const sidebar = document.getElementById("mainSidebar");
      const overlay = document.getElementById("sidebarOverlay");
      const isOpen = !sidebar.classList.contains("-translate-x-full");
      if (isOpen) {{
        sidebar.classList.add("-translate-x-full");
        overlay.classList.add("hidden");
      }} else {{
        sidebar.classList.remove("-translate-x-full");
        overlay.classList.remove("hidden");
      }}
    }}

    function abrirModalJson() {{
      alternarTabJson(jsonTabAtiva);
      document.getElementById("modalJson").classList.remove("hidden");
    }}

    function fecharModalJson() {{
      document.getElementById("modalJson").classList.add("hidden");
    }}

    function alternarTabJson(tipo) {{
      jsonTabAtiva = tipo;
      const tabC = document.getElementById("tabJsonClientes");
      const tabP = document.getElementById("tabJsonPedidos");
      const lblDown = document.getElementById("lblDownloadJson");
      const area = document.getElementById("jsonArea");

      if (tipo === "clientes") {{
        tabC.className = "px-3 py-1.5 rounded-lg text-xs font-bold bg-pink-500 text-white";
        tabP.className = "px-3 py-1.5 rounded-lg text-xs font-semibold text-purple-700 hover:bg-purple-100";
        lblDown.textContent = "Baixar clientes.json";
        area.value = JSON.stringify(clientes, null, 2);
      }} else {{
        tabC.className = "px-3 py-1.5 rounded-lg text-xs font-semibold text-purple-700 hover:bg-purple-100";
        tabP.className = "px-3 py-1.5 rounded-lg text-xs font-bold bg-pink-500 text-white";
        lblDown.textContent = "Baixar pedidos.json";
        area.value = JSON.stringify(pedidos, null, 2);
      }}
    }}

    function copiarJson() {{
      const area = document.getElementById("jsonArea");
      area.select();
      navigator.clipboard.writeText(area.value).then(() => {{
        mostrarToast("JSON copiado para a área de transferência!", "success");
      }});
    }}

    function baixarArquivoJson() {{
      const nome = jsonTabAtiva === "clientes" ? "clientes.json" : "pedidos.json";
      const dados = jsonTabAtiva === "clientes" ? clientes : pedidos;
      const jsonStr = JSON.stringify(dados, null, 2);
      const blob = new Blob([jsonStr], {{ type: "application/json;charset=utf-8" }});
      const url = URL.createObjectURL(blob);
      const link = document.createElement("a");
      link.href = url;
      link.download = nome;
      document.body.appendChild(link);
      link.click();
      document.body.removeChild(link);
      URL.revokeObjectURL(url);
      mostrarToast(`Download de ${{nome}} concluído!`, "success");
    }}

    async function carregarJsonDoTextarea() {{
      const texto = document.getElementById("jsonArea").value;
      try {{
        const parsed = JSON.parse(texto);
        if (!Array.isArray(parsed)) throw new Error("O JSON precisa ser um array.");

        if (jsonTabAtiva === "clientes") {{
          clientes = parsed;
          await salvarClientesDisco();
          atualizarListaBairros();
        }} else {{
          pedidos = parsed;
          localStorage.setItem("apex_restaurante_pedidos", JSON.stringify(pedidos));
          try {{
            await fetch(`${{API_BASE}}/api/pedidos`, {{
              method: 'POST',
              headers: {{ 'Content-Type': 'application/json; charset=utf-8' }},
              body: JSON.stringify(pedidos)
            }});
          }} catch(e) {{}}
        }}

        fecharModalJson();
        if (telaAtual === "resumo") renderizarTelaResumo();
        else renderizarTabelaClientes();

        mostrarToast(`Base de ${{jsonTabAtiva}} atualizada no disco com sucesso!`, "success");
      }} catch (err) {{
        mostrarToast(`Erro ao ler JSON: ${{err.message}}`, "danger");
      }}
    }}

    function mostrarToast(mensagem, tipo = 'info') {{
      const container = document.getElementById("toastContainer");
      const toast = document.createElement("div");
      const config = {{
        'success': {{ bg: 'bg-purple-950 border-pink-500', icon: '✓', text: 'text-pink-400' }},
        'danger': {{ bg: 'bg-purple-950 border-rose-500', icon: '✕', text: 'text-rose-400' }},
        'info': {{ bg: 'bg-purple-950 border-purple-400', icon: 'ℹ', text: 'text-purple-300' }}
      }}[tipo] || {{ bg: 'bg-purple-950 border-purple-800', icon: '•', text: 'text-white' }};

      toast.className = `pointer-events-auto flex items-center space-x-2.5 px-4 py-3 rounded-xl shadow-apex-4 border-l-4 text-xs text-white ${{config.bg}} transition-all duration-300 transform translate-y-3 opacity-0`;
      toast.innerHTML = `<span class="font-bold ${{config.text}} text-sm">${{config.icon}}</span><span class="font-medium text-purple-100">${{mensagem}}</span>`;

      container.appendChild(toast);
      setTimeout(() => {{
        toast.classList.remove("translate-y-3", "opacity-0");
        toast.classList.add("translate-y-0", "opacity-100");
      }}, 10);

      setTimeout(() => {{
        toast.classList.remove("translate-y-0", "opacity-100");
        toast.classList.add("translate-y-3", "opacity-0");
        setTimeout(() => toast.remove(), 300);
      }}, 3500);
    }}
  </script>
</body>
</html>
'''

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(html_content)

print(f"index.html gerado com sucesso com a nova paleta Rosa, Roxo, Amarelo e Laranja! Tamanho: {len(html_content)} bytes")
