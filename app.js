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

document.addEventListener("DOMContentLoaded", async () => {
  await carregarDados();
  iniciarRelogio();
  mudarTela("resumo");
  setInterval(checarStatusServidor, 5000);
});

async function carregarDados() {
  let carregouClientesApi = false;
  let carregouPedidosApi = false;

  try {
    const respC = await fetch(`${API_BASE}/api/clientes`, { cache: 'no-store' });
    if (respC.ok) {
      const dadosC = await respC.json();
      if (Array.isArray(dadosC) && dadosC.length > 0) {
        clientes = dadosC;
        carregouClientesApi = true;
        servidorOnline = true;
      }
    }
  } catch (e) {
    servidorOnline = false;
  }

  try {
    const respP = await fetch(`${API_BASE}/api/pedidos`, { cache: 'no-store' });
    if (respP.ok) {
      const dadosP = await respP.json();
      if (Array.isArray(dadosP) && dadosP.length > 0) {
        pedidos = dadosP;
        carregouPedidosApi = true;
      }
    }
  } catch (e) {}

  if (!carregouClientesApi) {
    const salvo = localStorage.getItem("apex_restaurante_clientes");
    if (salvo) {
      try { clientes = JSON.parse(salvo); } catch(e) { clientes = carregarClientesEmbarcados(); }
    } else {
      clientes = carregarClientesEmbarcados();
    }
  }

  if (!carregouPedidosApi) {
    const salvoP = localStorage.getItem("apex_restaurante_pedidos");
    if (salvoP) {
      try { pedidos = JSON.parse(salvoP); } catch(e) { pedidos = carregarPedidosEmbarcados(); }
    } else {
      pedidos = carregarPedidosEmbarcados();
    }
  }

  atualizarBadgeSincronizacao(servidorOnline ? 'servidor' : 'desconectado');
  atualizarListaBairros();
}

function carregarClientesEmbarcados() {
  try {
    const raw = document.getElementById("initialClientesData").textContent;
    return JSON.parse(raw);
  } catch (e) {
    return [];
  }
}

function carregarPedidosEmbarcados() {
  try {
    const raw = document.getElementById("initialPedidosData").textContent;
    return JSON.parse(raw);
  } catch (e) {
    return [];
  }
}

async function salvarClientesDisco() {
  localStorage.setItem("apex_restaurante_clientes", JSON.stringify(clientes));

  try {
    const resp = await fetch(`${API_BASE}/api/clientes`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json; charset=utf-8' },
      body: JSON.stringify(clientes)
    });

    if (resp.ok) {
      servidorOnline = true;
      atualizarBadgeSincronizacao('servidor');
      mostrarToast("✓ Gravado diretamente no arquivo clientes.json no disco!", "success");
      return true;
    }
  } catch (err) {
    servidorOnline = false;
  }

  if (fileHandleClientes) {
    const ok = await gravarNoHandleDireto();
    if (ok) {
      atualizarBadgeSincronizacao('arquivo_direto');
      mostrarToast("✓ Gravado diretamente no arquivo clientes.json no disco!", "success");
      return true;
    }
  }

  atualizarBadgeSincronizacao('desconectado');
  mostrarToast("Salvo no navegador. Para gravar em clientes.json, inicie 'python server.py'!", "danger");
  return false;
}

async function checarStatusServidor() {
  try {
    const resp = await fetch(`${API_BASE}/api/status`, { cache: 'no-store' });
    if (resp.ok) {
      servidorOnline = true;
      atualizarBadgeSincronizacao('servidor');
      return true;
    }
  } catch (e) {
    servidorOnline = false;
  }

  if (fileHandleClientes) {
    atualizarBadgeSincronizacao('arquivo_direto');
  } else {
    atualizarBadgeSincronizacao('desconectado');
  }
  return false;
}

function atualizarBadgeSincronizacao(tipo) {
  const topBadge = document.getElementById("topbarSyncBadge");
  const sideText = document.getElementById("sideSyncStatus");

  if (tipo === 'servidor') {
    topBadge.className = "flex items-center space-x-1.5 px-2.5 py-1.5 rounded-lg border text-xs font-bold transition-all bg-pink-50 text-pink-700 border-pink-200 hover:bg-pink-100 cursor-pointer";
    topBadge.innerHTML = `<span class="w-2 h-2 rounded-full bg-pink-500 animate-pulse"></span><span id="topbarSyncText" class="hidden sm:inline">Disco Ativo (server.py)</span>`;
    sideText.className = "flex items-center gap-1.5 text-pink-400 font-semibold truncate";
    sideText.innerHTML = `<span class="w-2 h-2 rounded-full bg-pink-500 animate-pulse"></span>Disco Conectado`;
  } else if (tipo === 'arquivo_direto') {
    topBadge.className = "flex items-center space-x-1.5 px-2.5 py-1.5 rounded-lg border text-xs font-bold transition-all bg-purple-50 text-purple-700 border-purple-200 hover:bg-purple-100 cursor-pointer";
    topBadge.innerHTML = `<span class="w-2 h-2 rounded-full bg-purple-500 animate-pulse"></span><span id="topbarSyncText" class="hidden sm:inline">Arquivo Vinculado</span>`;
    sideText.className = "flex items-center gap-1.5 text-purple-300 font-semibold truncate";
    sideText.innerHTML = `<span class="w-2 h-2 rounded-full bg-purple-400 animate-pulse"></span>Arquivo Direto`;
  } else {
    topBadge.className = "flex items-center space-x-1.5 px-2.5 py-1.5 rounded-lg border text-xs font-bold transition-all bg-amber-50 text-amber-700 border-amber-200 hover:bg-amber-100 cursor-pointer";
    topBadge.innerHTML = `<span class="w-2 h-2 rounded-full bg-amber-500"></span><span id="topbarSyncText" class="hidden sm:inline">Offline (Sem Disco)</span>`;
    sideText.className = "flex items-center gap-1.5 text-yellow-400 font-semibold truncate";
    sideText.innerHTML = `<span class="w-2 h-2 rounded-full bg-yellow-400"></span>Gravação Local`;
  }
}

function abrirModalSincronizacaoInfo() {
  const desc = document.getElementById("modalSyncDescricao");
  const metodo = document.getElementById("modalSyncMetodo");
  const total = document.getElementById("modalSyncTotalClientes");
  const icon = document.getElementById("modalSyncIcon");

  total.textContent = `${clientes.length} clientes`;

  if (servidorOnline) {
    icon.className = "w-3 h-3 rounded-full bg-pink-500 animate-pulse";
    metodo.textContent = "Servidor Python (Porta 8000)";
    metodo.className = "text-pink-600 font-bold";
    desc.innerHTML = `O servidor Python local está <b>ATIVO</b> na porta 8000. Qualquer edição, adição ou exclusão que você fizer no app é gravada <b>automaticamente e de forma instantânea</b> no arquivo <code class="font-mono text-purple-950 font-bold">clientes.json</code> no seu disco.`;
  } else if (fileHandleClientes) {
    icon.className = "w-3 h-3 rounded-full bg-purple-500 animate-pulse";
    metodo.textContent = "Gravação Direta no Arquivo (File System API)";
    metodo.className = "text-purple-700 font-bold";
    desc.innerHTML = `O navegador está conectado diretamente ao arquivo <code class="font-mono text-purple-950 font-bold">clientes.json</code> através do handle nativo. As modificações são salvas diretamente no disco.`;
  } else {
    icon.className = "w-3 h-3 rounded-full bg-amber-500";
    metodo.textContent = "Apenas Memória Local (Servidor Offline)";
    metodo.className = "text-amber-700 font-bold";
    desc.innerHTML = `O servidor Python não foi detectado em <code class="font-mono">http://localhost:8000</code>. Para gravar no disco, inicie: <code class="font-mono bg-purple-950 text-amber-300 px-2 py-1 rounded block mt-1">python server.py</code>`;
  }

  document.getElementById("modalSyncInfo").classList.remove("hidden");
}

function fecharModalSincronizacaoInfo() {
  document.getElementById("modalSyncInfo").classList.add("hidden");
}

async function conectarArquivoDireto() {
  if ('showOpenFilePicker' in window) {
    try {
      const [handle] = await window.showOpenFilePicker({
        types: [{
          description: 'Arquivo clientes.json',
          accept: { 'application/json': ['.json'] }
        }]
      });
      fileHandleClientes = handle;
      await gravarNoHandleDireto();
      atualizarBadgeSincronizacao('arquivo_direto');
      fecharModalSincronizacaoInfo();
      mostrarToast('Arquivo clientes.json conectado com sucesso!', 'success');
    } catch (e) {}
  } else {
    mostrarToast('Use "python server.py" no terminal para gravação automática em disco.', 'info');
  }
}

async function gravarNoHandleDireto() {
  if (!fileHandleClientes) return false;
  try {
    const writable = await fileHandleClientes.createWritable();
    await writable.write(JSON.stringify(clientes, null, 2));
    await writable.close();
    return true;
  } catch (err) {
    return false;
  }
}

function mudarTela(tela) {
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

  if (tela === "resumo") {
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
  } else {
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
  }

  const sidebar = document.getElementById("mainSidebar");
  const overlay = document.getElementById("sidebarOverlay");
  if (!sidebar.classList.contains("-translate-x-full") && window.innerWidth < 1024) {
    toggleSidebar();
  }
}

function renderizarTelaResumo() {
  // Atualiza seletor de unidades com contagens reais dos dados carregados
  atualizarSeletorUnidades();
  // New data visualizations for Resumo screen
  carregarFaturamentoUnidade();
  carregarVendasPorDia();
  carregarTop10Clientes();
  carregarCombosFrequentes();
  carregarClientesInativos();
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
  document.getElementById("kpiResumoDetalhePedidos").textContent = `Mesa: ${qtdMesa} | Delivery: ${qtdDelivery} | Balcão: ${qtdBalcao}`;

  document.getElementById("kpiResumoFaturamento").textContent = faturamentoTotal.toLocaleString('pt-BR', { style: 'currency', currency: 'BRL' });
  document.getElementById("kpiResumoSubtotalTaxa").textContent = `Subtotal: ${subtotalTotal.toLocaleString('pt-BR', { style: 'currency', currency: 'BRL' })} | Taxas: ${taxasTotal.toLocaleString('pt-BR', { style: 'currency', currency: 'BRL' })}`;

  const mensalContainer = document.getElementById("kpiResumoFaturamentoMensal");
  if (mensalContainer) {
    const mesesMap = new Map();
    const nomesMeses = ["Jan", "Fev", "Mar", "Abr", "Mai", "Jun", "Jul", "Ago", "Set", "Out", "Nov", "Dez"];
    for (const p of pedidosFiltrados) {
      const dataStr = String(p.data_hora || "").split(" ")[0];
      const partes = dataStr.split("/");
      if (partes.length === 3) {
        const mesNum = Number(partes[1]);
        const ano = partes[2];
        if (mesNum >= 1 && mesNum <= 12) {
          const chave = `${ano}-${String(mesNum).padStart(2, "0")}`;
          const label = `${nomesMeses[mesNum - 1]}/${ano}`;
          const atual = mesesMap.get(chave) || { label, total: 0 };
          atual.total += Number(p.total || 0);
          mesesMap.set(chave, atual);
        }
      }
    }
    const mesesOrdenados = Array.from(mesesMap.entries())
      .sort((a, b) => a[0].localeCompare(b[0]))
      .map(([, v]) => v);

    mensalContainer.innerHTML = mesesOrdenados.length > 0
      ? mesesOrdenados.map(m => `
          <div class="flex items-center justify-between text-purple-600">
            <span class="font-medium">${escapeHtml(m.label)}</span>
            <span class="font-bold text-purple-950 tnum">${m.total.toLocaleString('pt-BR', { style: 'currency', currency: 'BRL' })}</span>
          </div>`).join("")
      : `<span class="text-purple-400">Sem dados mensais</span>`;
  }

  document.getElementById("kpiResumoTicketMedio").textContent = ticketMedio.toLocaleString('pt-BR', { style: 'currency', currency: 'BRL' });
  document.getElementById("kpiResumoTotalClientes").textContent = totalClientes;
  document.getElementById("kpiResumoOptInBadge").textContent = `${percOptIn}% Opt-in`;
  document.getElementById("kpiResumoDetalheClientes").textContent = `${clientesOptIn} aceitam promoções e ofertas`;

  document.getElementById("sideTotalPedidos").textContent = pedidos.length;
  document.getElementById("sideTotalClientes").textContent = clientes.length;
  const fatGeral = pedidos.reduce((a, b) => a + (b.total || 0), 0);
  document.getElementById("sideFaturamento").textContent = fatGeral.toLocaleString('pt-BR', { style: 'currency', currency: 'BRL' });
  const tkgGeral = pedidos.length > 0 ? fatGeral / pedidos.length : 0;
  document.getElementById("sideTicketMedio").textContent = tkgGeral.toLocaleString('pt-BR', { style: 'currency', currency: 'BRL' });

  renderizarDonutModalidades(qtdMesa, qtdDelivery, qtdBalcao, totalPedidos);
  renderizarBarrasUnidades();
  renderizarBarrasItens(pedidosFiltrados);
  renderizarUltimosPedidos(pedidosFiltrados);
}

function atualizarSeletorUnidades() {
  const select = document.getElementById('seletorUnidadeResumo');
  const subtitulo = document.getElementById('resumoSubtitulo');
  if (!select) return;

  // Conta pedidos por unidade
  const contagem = {};
  pedidos.forEach(p => {
    const u = p.unidade || 'Outros';
    contagem[u] = (contagem[u] || 0) + 1;
  });

  const unidadesOrdenadas = Object.entries(contagem).sort((a, b) => b[1] - a[1]);
  const totalPedidos = pedidos.length;
  const totalClientes = clientes.length;

  // Atualiza o subtítulo do header
  if (subtitulo) {
    subtitulo.textContent = `Métricas consolidadas de ${totalPedidos.toLocaleString('pt-BR')} pedidos e ${totalClientes} clientes cadastrados.`;
  }

  // Recria as opções do select com contagens reais
  const valorAtual = select.value;
  select.innerHTML = `<option value="todas">Todas as Unidades (${totalPedidos.toLocaleString('pt-BR')} pedidos)</option>` +
    unidadesOrdenadas.map(([u, c]) =>
      `<option value="${escapeHtml(u)}">${escapeHtml(u)} (${c.toLocaleString('pt-BR')} pedidos)</option>`
    ).join('');

  // Preserva a seleção anterior se ainda válida
  if (valorAtual && [...select.options].some(o => o.value === valorAtual)) {
    select.value = valorAtual;
  }
}



function renderizarDonutModalidades(mesa, delivery, balcao, total) {
  document.getElementById("donutCentroPedidos").textContent = total;
  const percMesa = total > 0 ? Math.round((mesa / total) * 100) : 0;
  const percDelivery = total > 0 ? Math.round((delivery / total) * 100) : 0;
  const percBalcao = total > 0 ? (100 - percMesa - percDelivery) : 0;

  document.getElementById("lblQtdMesa").textContent = `${mesa} (${percMesa}%)`;
  document.getElementById("lblQtdDelivery").textContent = `${delivery} (${percDelivery}%)`;
  document.getElementById("lblQtdBalcao").textContent = `${balcao} (${percBalcao}%)`;

  const circ = 238.76;
  const lenMesa = (mesa / (total || 1)) * circ;
  const lenDelivery = (delivery / (total || 1)) * circ;
  const lenBalcao = (balcao / (total || 1)) * circ;

  const cMesa = document.getElementById("donutMesa");
  const cDelivery = document.getElementById("donutDelivery");
  const cBalcao = document.getElementById("donutBalcao");

  if (cMesa) {
    cMesa.style.strokeDasharray = `${lenMesa} ${circ - lenMesa}`;
    cMesa.style.strokeDashoffset = "0";
  }
  if (cDelivery) {
    cDelivery.style.strokeDasharray = `${lenDelivery} ${circ - lenDelivery}`;
    cDelivery.style.strokeDashoffset = `-${lenMesa}`;
  }
  if (cBalcao) {
    cBalcao.style.strokeDasharray = `${lenBalcao} ${circ - lenBalcao}`;
    cBalcao.style.strokeDashoffset = `-${lenMesa + lenDelivery}`;
  }
}

function renderizarBarrasUnidades() {
  const container = document.getElementById("barrasUnidadesContainer");
  const unidades = { "Barra da Tijuca": { count: 0, total: 0 }, "Tijuca": { count: 0, total: 0 }, "Copacabana": { count: 0, total: 0 }, "Centro": { count: 0, total: 0 } };

  pedidos.forEach(p => {
    const u = p.unidade || "Outros";
    if (!unidades[u]) unidades[u] = { count: 0, total: 0 };
    unidades[u].count += 1;
    unidades[u].total += (p.total || 0);
  });

  const ordenadas = Object.entries(unidades).sort((a, b) => b[1].total - a[1].total);
  const maxTotal = ordenadas[0] ? ordenadas[0][1].total : 1;

  // Paleta: Rosa, Roxo, Laranja e Amarelo
  const cores = ['bg-pink-500', 'bg-purple-600', 'bg-orange-500', 'bg-yellow-500'];

  container.innerHTML = ordenadas.map(([unidade, dados], i) => {
    const perc = Math.round((dados.total / maxTotal) * 100);
    const cor = cores[i % cores.length];
    return `
      <div>
        <div class="flex items-center justify-between text-xs mb-1">
          <span class="font-bold text-purple-950">${unidade}</span>
          <span class="font-bold text-purple-900 tnum">${dados.total.toLocaleString('pt-BR', { style: 'currency', currency: 'BRL' })} <span class="text-purple-400 font-normal">(${dados.count} ped.)</span></span>
        </div>
        <div class="w-full h-2.5 bg-purple-50 rounded-full overflow-hidden">
          <div class="h-full ${cor} rounded-full transition-all duration-500" style="width: ${perc}%"></div>
        </div>
      </div>
    `;
  }).join('');
}

function renderizarBarrasItens(listaPedidos) {
  const container = document.getElementById("barrasItensContainer");
  const contagem = {};

  listaPedidos.forEach(p => {
    (p.itens || []).forEach(it => {
      const nome = it.item || "Item";
      contagem[nome] = (contagem[nome] || 0) + (it.quantidade || 0);
    });
  });

  const ordenados = Object.entries(contagem).sort((a, b) => b[1] - a[1]).slice(0, 5);
  const maxQtd = ordenados[0] ? ordenados[0][1] : 1;

  // Paleta: Rosa (#EC4899), Roxo (#8B5CF6), Laranja (#F97316), Amarelo (#EAB308), Fúcsia (#D946EF)
  const coresDegrade = ['#EC4899', '#8B5CF6', '#F97316', '#EAB308', '#D946EF'];

  container.innerHTML = ordenados.map(([item, qtd], i) => {
    const perc = Math.round((qtd / maxQtd) * 100);
    const cor = coresDegrade[i % coresDegrade.length];
    return `
      <div>
        <div class="flex items-center justify-between text-xs mb-1">
          <span class="font-medium text-purple-900 truncate max-w-[150px]">${item}</span>
          <span class="font-bold text-purple-950 tnum">${qtd} vendidos</span>
        </div>
        <div class="w-full h-2.5 bg-purple-50 rounded-full overflow-hidden">
          <div class="h-full rounded-full transition-all duration-500" style="width: ${perc}%; background-color: ${cor}"></div>
        </div>
      </div>
    `;
  }).join('');
}

function renderizarUltimosPedidos(listaPedidos) {
  const tbody = document.getElementById("tabelaUltimosPedidosCorpo");
  const ultimos = [...listaPedidos].reverse().slice(0, 8);

  tbody.innerHTML = ultimos.map(p => {
    const clienteObj = clientes.find(c => c.cpf.replace(/\D/g, '') === (p.cpf_cliente || '').replace(/\D/g, ''));
    const nomeCliente = clienteObj ? clienteObj.nome : 'Cliente Cadastrado';
    const cpfFormatado = formatarCpfSimples(p.cpf_cliente);

    const tipoBadge = {
      'mesa': '<span class="px-2 py-0.5 rounded text-[10px] font-bold bg-purple-50 text-purple-700 border border-purple-200">Mesa</span>',
      'delivery': '<span class="px-2 py-0.5 rounded text-[10px] font-bold bg-pink-50 text-pink-700 border border-pink-200">Delivery</span>',
      'balcão': '<span class="px-2 py-0.5 rounded text-[10px] font-bold bg-orange-50 text-orange-700 border border-orange-200">Balcão</span>'
    }[(p.tipo || '').toLowerCase()] || `<span class="px-2 py-0.5 rounded text-[10px] font-bold bg-purple-50 text-purple-700">${p.tipo}</span>`;

    const itensResumo = (p.itens || []).map(it => `${it.quantidade}x ${it.item}`).join(', ');

    return `
      <tr class="hover:bg-purple-50/60 transition-colors">
        <td class="py-2.5 px-3 sm:px-4 font-mono font-bold text-purple-950">#${p.id}</td>
        <td class="py-2.5 px-3 sm:px-4 text-[11px] text-purple-500 font-mono tnum whitespace-nowrap">${p.data_hora}</td>
        <td class="py-2.5 px-3 sm:px-4">
          <span class="font-bold text-purple-950 block truncate max-w-[150px]">${nomeCliente}</span>
          <span class="text-[10px] text-purple-400 font-mono">${cpfFormatado}</span>
        </td>
        <td class="py-2.5 px-3 sm:px-4 font-medium text-purple-900 whitespace-nowrap">${p.unidade}</td>
        <td class="py-2.5 px-3 sm:px-4 whitespace-nowrap">${tipoBadge}</td>
        <td class="py-2.5 px-3 sm:px-4 text-purple-800 truncate max-w-[200px]" title="${itensResumo}">${itensResumo}</td>
        <td class="py-2.5 px-3 sm:px-4 text-right font-bold text-purple-950 tnum whitespace-nowrap">${(p.total || 0).toLocaleString('pt-BR', { style: 'currency', currency: 'BRL' })}</td>
        <td class="py-2.5 px-3 sm:px-4 text-center">
          <button onclick="visualizarCliente('${p.cpf_cliente}')" title="Ver ficha e histórico do cliente" class="px-2 py-1 rounded bg-purple-50 hover:bg-purple-100 text-purple-800 text-[11px] font-semibold transition-colors">
            Ver Cliente
          </button>
        </td>
      </tr>
    `;
  }).join('');
}

function obterClientesFiltrados() {
  const filtroNome = (document.getElementById("filtroNome").value || "").trim().toLowerCase();
  const filtroTelefone = (document.getElementById("filtroTelefone").value || "").replace(/\D/g, '');
  const filtroCpf = (document.getElementById("filtroCpf").value || "").replace(/\D/g, '');
  const filtroBairro = (document.getElementById("filtroBairroClientes").value || "").trim().toLowerCase();
  const filtroPromo = document.getElementById("filtroPromoClientes").value;
  const filtroFonte = (document.getElementById("filtroFonteClientes").value || "").trim().toLowerCase();

  return clientes.filter(c => {
    if (filtroNome && !(c.nome || '').toLowerCase().includes(filtroNome)) return false;

    if (filtroTelefone) {
      const telDigitos = (c.telefone || '').replace(/\D/g, '');
      if (!telDigitos.includes(filtroTelefone)) return false;
    }

    if (filtroCpf) {
      const cpfDigitos = (c.cpf || '').replace(/\D/g, '');
      if (!cpfDigitos.includes(filtroCpf)) return false;
    }

    if (filtroBairro && (c.bairro || '').toLowerCase() !== filtroBairro) return false;
    if (filtroPromo === "sim" && !c.aceita_promocoes) return false;
    if (filtroPromo === "nao" && c.aceita_promocoes) return false;
    if (filtroFonte && (c.fonte || '').toLowerCase() !== filtroFonte) return false;

    return true;
  });
}

function aplicarFiltrosClientes() {
  paginaAtual = 1;
  renderizarTabelaClientes();
}

function limparFiltrosClientes() {
  document.getElementById("filtroNome").value = "";
  document.getElementById("filtroTelefone").value = "";
  document.getElementById("filtroCpf").value = "";
  document.getElementById("filtroBairroClientes").value = "";
  document.getElementById("filtroPromoClientes").value = "";
  document.getElementById("filtroFonteClientes").value = "";
  paginaAtual = 1;
  renderizarTabelaClientes();
  mostrarToast("Filtros de busca limpos.", "info");
}

function renderizarTabelaClientes() {
  const filtrados = obterClientesFiltrados();
  const tbody = document.getElementById("tabelaClientesCorpo");
  const empty = document.getElementById("emptyStateClientes");
  const badgeContador = document.getElementById("badgeContadorClientes");

  badgeContador.textContent = `${filtrados.length} de ${clientes.length} clientes`;

  if (filtrados.length === 0) {
    tbody.innerHTML = "";
    empty.classList.remove("hidden");
    document.getElementById("tfootTotalClientes").textContent = "0 clientes";
    document.getElementById("tfootBairrosClientes").textContent = "0 bairros";
    document.getElementById("tfootConsumoAcumulado").textContent = "R$ 0,00";
    document.getElementById("tfootOptInClientes").textContent = "0 opt-in";
    atualizarBotoesPaginacao(0);
    return;
  }

  empty.classList.add("hidden");

  const totalItens = filtrados.length;
  let inicio = 0;
  let fim = totalItens;

  if (itensPorPagina !== "todos") {
    const perPage = parseInt(itensPorPagina, 10);
    const totalPaginas = Math.ceil(totalItens / perPage) || 1;
    if (paginaAtual > totalPaginas) paginaAtual = totalPaginas;
    inicio = (paginaAtual - 1) * perPage;
    fim = inicio + perPage;
  }

  const clientesPagina = filtrados.slice(inicio, fim);

  // Paleta com Rosa, Roxo, Amarelo e Laranja para Avatares
  const coresAvatar = [
    'bg-pink-100 text-pink-700',
    'bg-purple-100 text-purple-700',
    'bg-orange-100 text-orange-700',
    'bg-yellow-100 text-yellow-800',
    'bg-fuchsia-100 text-fuchsia-700'
  ];

  tbody.innerHTML = clientesPagina.map((cliente, idx) => {
    const indiceReal = inicio + idx + 1;
    const iniciais = (cliente.nome || 'CL').split(' ').map(n => n[0]).slice(0, 2).join('').toUpperCase();
    const corAvatar = coresAvatar[indiceReal % coresAvatar.length];

    const cpfFormatado = formatarCpfSimples(cliente.cpf);
    const telFormatado = formatarTelefoneSimples(cliente.telefone);
    const telLimpo = (cliente.telefone || '').replace(/\D/g, '');
    const waLink = telLimpo ? `https://wa.me/55${telLimpo}` : '#';

    const stats = calcularStatsCliente(cliente.cpf);

    const promoBadge = cliente.aceita_promocoes
      ? `<span class="inline-flex items-center gap-1 px-2.5 py-0.5 rounded-full text-[10px] font-bold bg-pink-50 text-pink-700 border border-pink-200">
          <span class="w-1.5 h-1.5 rounded-full bg-pink-500"></span> Sim
         </span>`
      : `<span class="inline-flex items-center gap-1 px-2.5 py-0.5 rounded-full text-[10px] font-medium bg-purple-50 text-purple-500 border border-purple-100">
          <span class="w-1.5 h-1.5 rounded-full bg-purple-300"></span> Não
         </span>`;

    const canalBadge = {
      'delivery': '<span class="px-2 py-0.5 rounded text-[10px] font-semibold bg-pink-50 text-pink-700 border border-pink-200">Delivery</span>',
      'salão': '<span class="px-2 py-0.5 rounded text-[10px] font-semibold bg-purple-50 text-purple-700 border border-purple-200">Salão</span>',
      'whatsapp': '<span class="px-2 py-0.5 rounded text-[10px] font-semibold bg-orange-50 text-orange-700 border border-orange-200">WhatsApp</span>'
    }[(cliente.fonte || 'salão').toLowerCase()] || `<span class="px-2 py-0.5 rounded text-[10px] font-semibold bg-purple-50 text-purple-700">${cliente.fonte}</span>`;

    return `
      <tr class="hover:bg-purple-50/50 transition-colors">
        <td class="py-2.5 px-3 sm:px-4 font-mono text-[11px] text-purple-400">${indiceReal}</td>
        <td class="py-2.5 px-3 sm:px-4">
          <div class="flex items-center space-x-2.5">
            <div class="w-8 h-8 rounded-full ${corAvatar} flex items-center justify-center font-bold text-xs shrink-0 shadow-xs">
              ${iniciais}
            </div>
            <div class="min-w-0">
              <button onclick="visualizarCliente('${cliente.cpf}')" class="font-bold text-purple-950 hover:text-pink-600 text-left block leading-tight truncate max-w-[160px] sm:max-w-[200px]">
                ${cliente.nome}
              </button>
              <span class="text-[10px] text-purple-400">Cadastrado: ${cliente.cadastrado_em || '-'}</span>
            </div>
          </div>
        </td>
        <td class="py-2.5 px-3 sm:px-4 font-mono text-xs text-purple-900 tnum whitespace-nowrap">${cpfFormatado}</td>
        <td class="py-2.5 px-3 sm:px-4 font-mono text-xs text-purple-900 whitespace-nowrap">
          <div class="flex items-center space-x-1.5">
            <span>${telFormatado}</span>
            ${telLimpo ? `
              <a href="${waLink}" target="_blank" title="Chamar no WhatsApp" class="text-pink-600 hover:text-pink-700 p-0.5 hover:bg-pink-50 rounded">
                <svg class="w-3.5 h-3.5" fill="currentColor" viewBox="0 0 24 24"><path d="M.057 24l1.687-6.163c-1.041-1.804-1.588-3.849-1.587-5.946.003-6.556 5.338-11.891 11.893-11.891 3.181.001 6.167 1.24 8.413 3.488 2.245 2.248 3.481 5.236 3.48 8.414-.003 6.557-5.338 11.892-11.893 11.892-1.99-.001-3.951-.5-5.688-1.448l-6.305 1.654zm6.597-3.807c1.676.995 3.276 1.591 5.392 1.592 5.448 0 9.886-4.434 9.889-9.885.002-5.462-4.415-9.89-9.881-9.892-5.452 0-9.887 4.434-9.889 9.884-.001 2.225.651 3.891 1.746 5.634l-.999 3.648 3.742-.981z"/></svg>
              </a>
            ` : ''}
          </div>
        </td>
        <td class="py-2.5 px-3 sm:px-4 whitespace-nowrap">
          <span class="inline-flex items-center px-2 py-0.5 rounded-md text-[11px] font-semibold bg-purple-50 text-purple-900 border border-purple-100">
            ${cliente.bairro || 'Centro'}
          </span>
        </td>
        <td class="py-2.5 px-3 sm:px-4 whitespace-nowrap">${canalBadge}</td>
        <td class="py-2.5 px-3 sm:px-4 whitespace-nowrap">
          <span class="font-bold text-purple-950 tnum">${stats.totalGasto.toLocaleString('pt-BR', { style: 'currency', currency: 'BRL' })}</span>
          <span class="text-[10px] text-purple-500 block">${stats.totalPedidos} ${stats.totalPedidos === 1 ? 'pedido' : 'pedidos'}</span>
        </td>
        <td class="py-2.5 px-3 sm:px-4 text-center whitespace-nowrap">${promoBadge}</td>
        <td class="py-2.5 px-3 sm:px-4 text-right whitespace-nowrap">
          <div class="flex items-center justify-end space-x-1">
            <button onclick="visualizarCliente('${cliente.cpf}')" title="Visualizar ficha e pedidos" class="p-1.5 rounded-lg text-purple-600 hover:text-purple-800 hover:bg-purple-100 transition-colors">
              <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M15 12a3 3 0 11-6 0 3 3 0 016 0z"/><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M2.458 12C3.732 7.943 7.523 5 12 5c4.478 0 8.268 2.943 9.542 7-1.274 4.057-5.064 7-9.542 7-4.477 0-8.268-2.943-9.542-7z"/></svg>
            </button>
            <button onclick="editarCliente('${cliente.cpf}')" title="Editar dados do cliente" class="p-1.5 rounded-lg text-pink-600 hover:text-pink-800 hover:bg-pink-50 transition-colors">
              <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M11 5H6a2 2 0 00-2 2v11a2 2 0 002 2h11a2 2 0 002-2v-5m-1.414-9.414a2 2 0 112.828 2.828L11.828 15H9v-2.828l8.586-8.586z"/></svg>
            </button>
            <button onclick="solicitarExclusao('${cliente.cpf}')" title="Excluir cliente" class="p-1.5 rounded-lg text-rose-500 hover:text-rose-700 hover:bg-rose-50 transition-colors">
              <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M19 7l-.867 12.142A2 2 0 0116.138 21H7.862a2 2 0 01-1.995-1.858L5 7m5 4v6m4-6v6m1-10V4a1 1 0 00-1-1h-4a1 1 0 00-1 1v3M4 7h16"/></svg>
            </button>
          </div>
        </td>
      </tr>
    `;
  }).join('');

  const totalBairrosUnicos = new Set(filtrados.map(c => c.bairro).filter(Boolean)).size;
  const totalOptIn = filtrados.filter(c => c.aceita_promocoes).length;
  const somaConsumo = filtrados.reduce((acc, c) => acc + calcularStatsCliente(c.cpf).totalGasto, 0);

  document.getElementById("tfootTotalClientes").textContent = `${filtrados.length} cliente${filtrados.length === 1 ? '' : 's'}`;
  document.getElementById("tfootBairrosClientes").textContent = `${totalBairrosUnicos} bairros`;
  document.getElementById("tfootConsumoAcumulado").textContent = somaConsumo.toLocaleString('pt-BR', { style: 'currency', currency: 'BRL' });
  document.getElementById("tfootOptInClientes").textContent = `${totalOptIn} opt-in`;

  atualizarBotoesPaginacao(totalItens);
}

function atualizarBotoesPaginacao(totalItens) {
  const lblInfo = document.getElementById("lblInfoPaginacao");
  const btnAnt = document.getElementById("btnPaginaAnterior");
  const btnProx = document.getElementById("btnPaginaProxima");

  if (itensPorPagina === "todos" || totalItens === 0) {
    lblInfo.textContent = `Mostrando todos os ${totalItens} itens`;
    btnAnt.disabled = true;
    btnProx.disabled = true;
    return;
  }

  const perPage = parseInt(itensPorPagina, 10);
  const totalPaginas = Math.ceil(totalItens / perPage) || 1;
  lblInfo.textContent = `Página ${paginaAtual} de ${totalPaginas}`;

  btnAnt.disabled = paginaAtual <= 1;
  btnProx.disabled = paginaAtual >= totalPaginas;
}

function paginaAnterior() {
  if (paginaAtual > 1) {
    paginaAtual--;
    renderizarTabelaClientes();
  }
}

function proximaPagina() {
  paginaAtual++;
  renderizarTabelaClientes();
}

function mudarItensPorPagina(val) {
  itensPorPagina = val;
  paginaAtual = 1;
  renderizarTabelaClientes();
}

function calcularStatsCliente(cpf) {
  const cleanCpf = (cpf || '').replace(/\D/g, '');
  const pedidosDoCliente = pedidos.filter(p => (p.cpf_cliente || '').replace(/\D/g, '') === cleanCpf);
  const totalGasto = pedidosDoCliente.reduce((acc, p) => acc + (p.total || 0), 0);
  const totalPedidos = pedidosDoCliente.length;
  const ticketMedio = totalPedidos > 0 ? (totalGasto / totalPedidos) : 0;
  return {
    pedidos: pedidosDoCliente,
    totalGasto,
    totalPedidos,
    ticketMedio
  };
}

function visualizarCliente(cpf) {
  const cleanCpf = (cpf || '').replace(/\D/g, '');
  const cliente = clientes.find(c => (c.cpf || '').replace(/\D/g, '') === cleanCpf);
  if (!cliente) return;

  const stats = calcularStatsCliente(cliente.cpf);
  const iniciais = (cliente.nome || 'CL').split(' ').map(n => n[0]).slice(0, 2).join('').toUpperCase();

  document.getElementById("viewAvatar").textContent = iniciais;
  document.getElementById("viewNomeCliente").textContent = cliente.nome;
  document.getElementById("viewSubtitulo").textContent = `Cadastrado em: ${cliente.cadastrado_em || 'Recente'} • Canal: ${cliente.fonte || 'Salão'}`;

  document.getElementById("viewCpf").textContent = formatarCpfSimples(cliente.cpf);
  document.getElementById("viewTelefone").textContent = formatarTelefoneSimples(cliente.telefone);
  
  const telLimpo = (cliente.telefone || '').replace(/\D/g, '');
  document.getElementById("viewWaBtn").href = telLimpo ? `https://wa.me/55${telLimpo}` : '#';

  document.getElementById("viewBairro").textContent = cliente.bairro || 'Centro';

  document.getElementById("viewPromoBadge").innerHTML = cliente.aceita_promocoes 
    ? `<span class="inline-flex items-center gap-1 px-2 py-0.5 rounded-full text-[10px] font-bold bg-pink-50 text-pink-700 border border-pink-200">Sim (Opt-in)</span>`
    : `<span class="inline-flex items-center gap-1 px-2 py-0.5 rounded-full text-[10px] font-medium bg-purple-50 text-purple-600 border border-purple-100">Não</span>`;

  document.getElementById("viewTotalGasto").textContent = stats.totalGasto.toLocaleString('pt-BR', { style: 'currency', currency: 'BRL' });
  document.getElementById("viewQtdPedidos").textContent = stats.totalPedidos;
  document.getElementById("viewTicketMedio").textContent = stats.ticketMedio.toLocaleString('pt-BR', { style: 'currency', currency: 'BRL' });

  document.getElementById("viewQtdHistoricoBadge").textContent = `${stats.totalPedidos} pedidos encontrados`;

  const tbody = document.getElementById("viewHistoricoPedidosCorpo");
  if (stats.pedidos.length === 0) {
    tbody.innerHTML = `<tr><td colspan="6" class="py-4 text-center text-purple-400">Nenhum pedido vinculado a este CPF até o momento.</td></tr>`;
  } else {
    tbody.innerHTML = stats.pedidos.map(p => {
      const itensStr = (p.itens || []).map(it => `${it.quantidade}x ${it.item}`).join(', ');
      return `
        <tr class="hover:bg-purple-50">
          <td class="py-2 px-3 font-mono font-bold text-purple-950">#${p.id}</td>
          <td class="py-2 px-3 text-[11px] text-purple-500 font-mono tnum whitespace-nowrap">${p.data_hora}</td>
          <td class="py-2 px-3 whitespace-nowrap">${p.unidade}</td>
          <td class="py-2 px-3 capitalize whitespace-nowrap">${p.tipo}</td>
          <td class="py-2 px-3 truncate max-w-[200px]" title="${itensStr}">${itensStr}</td>
          <td class="py-2 px-3 text-right font-bold text-purple-950 tnum whitespace-nowrap">${(p.total || 0).toLocaleString('pt-BR', { style: 'currency', currency: 'BRL' })}</td>
        </tr>
      `;
    }).join('');
  }

  document.getElementById("viewBtnEditar").onclick = () => {
    fecharModalVisualizar();
    editarCliente(cliente.cpf);
  };

  document.getElementById("modalVisualizar").classList.remove("hidden");
}

function fecharModalVisualizar() {
  document.getElementById("modalVisualizar").classList.add("hidden");
}

function abrirModalCadastro() {
  document.getElementById("modalClienteTitulo").textContent = "Adicionar Novo Cliente";
  document.getElementById("formCliente").reset();
  document.getElementById("formClienteCpfOriginal").value = "";
  document.getElementById("campoCpf").disabled = false;
  document.getElementById("campoAceitaPromocoes").checked = true;
  document.getElementById("cpfStatusBadge").textContent = "Aguardando...";
  document.getElementById("cpfStatusBadge").className = "text-[11px] font-semibold text-purple-400";
  
  document.getElementById("modalCliente").classList.remove("hidden");
  setTimeout(() => document.getElementById("campoNome").focus(), 10);
}

function editarCliente(cpf) {
  const cleanCpf = (cpf || '').replace(/\D/g, '');
  const cliente = clientes.find(c => (c.cpf || '').replace(/\D/g, '') === cleanCpf);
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
}

function fecharModalCliente() {
  document.getElementById("modalCliente").classList.add("hidden");
}

async function salvarCliente(e) {
  e.preventDefault();
  const cpfOriginal = document.getElementById("formClienteCpfOriginal").value.replace(/\D/g, '');
  const nome = document.getElementById("campoNome").value.trim();
  const cpfFormatado = document.getElementById("campoCpf").value.trim();
  const cpfLimpo = cpfFormatado.replace(/\D/g, '');
  const telefone = document.getElementById("campoTelefone").value.trim();
  const bairro = document.getElementById("campoBairro").value.trim();
  const fonte = document.getElementById("campoFonte").value;
  const aceita_promocoes = document.getElementById("campoAceitaPromocoes").checked;

  if (!validarCpf(cpfFormatado)) {
    mostrarToast("Erro: Digite um CPF válido com dígitos verificadores corretos.", "danger");
    document.getElementById("campoCpf").focus();
    return;
  }

  const cpfExistente = clientes.find(c => (c.cpf || '').replace(/\D/g, '') === cpfLimpo && (c.cpf || '').replace(/\D/g, '') !== cpfOriginal);
  if (cpfExistente) {
    mostrarToast(`Erro: Já existe um cliente cadastrado com o CPF ${formatarCpfSimples(cpfLimpo)}.`, "danger");
    return;
  }

  const agora = new Date();
  const dataHora = `${agora.toLocaleDateString('pt-BR')} ${agora.toLocaleTimeString('pt-BR')}`;

  if (cpfOriginal) {
    const index = clientes.findIndex(c => (c.cpf || '').replace(/\D/g, '') === cpfOriginal);
    if (index !== -1) {
      clientes[index] = {
        ...clientes[index],
        nome,
        cpf: cpfLimpo,
        telefone: telefone.replace(/\D/g, ''),
        bairro,
        fonte,
        aceita_promocoes
      };
    }
  } else {
    const novoCliente = {
      nome,
      cpf: cpfLimpo,
      telefone: telefone.replace(/\D/g, ''),
      bairro,
      fonte,
      aceita_promocoes,
      cadastrado_em: dataHora
    };
    clientes.unshift(novoCliente);
  }

  await salvarClientesDisco();

  atualizarListaBairros();
  fecharModalCliente();

  if (telaAtual === "resumo") renderizarTelaResumo();
  else renderizarTabelaClientes();
}

function solicitarExclusao(cpf) {
  const cleanCpf = (cpf || '').replace(/\D/g, '');
  const cliente = clientes.find(c => (c.cpf || '').replace(/\D/g, '') === cleanCpf);
  if (!cliente) return;

  clienteParaExcluir = cliente;
  document.getElementById("excluirNomeCliente").textContent = cliente.nome;
  document.getElementById("excluirCpfCliente").textContent = formatarCpfSimples(cliente.cpf);

  document.getElementById("modalExcluir").classList.remove("hidden");
}

function fecharModalExcluir() {
  clienteParaExcluir = null;
  document.getElementById("modalExcluir").classList.add("hidden");
}

async function confirmarExclusao() {
  if (!clienteParaExcluir) return;

  const nome = clienteParaExcluir.nome;
  const cleanCpf = (clienteParaExcluir.cpf || '').replace(/\D/g, '');
  clientes = clientes.filter(c => (c.cpf || '').replace(/\D/g, '') !== cleanCpf);

  await salvarClientesDisco();

  fecharModalExcluir();

  if (telaAtual === "resumo") renderizarTelaResumo();
  else renderizarTabelaClientes();
}

function validarCpf(cpf) {
  if (!cpf || typeof cpf !== 'string') return false;
  const digitos = cpf.replace(/\D/g, '');
  if (digitos.length !== 11) return false;
  if (/^(\d)\1{10}$/.test(digitos)) return false;

  let soma = 0;
  for (let i = 0; i < 9; i++) {
    soma += parseInt(digitos.charAt(i), 10) * (10 - i);
  }
  let resto = (soma * 10) % 11;
  let d1 = resto >= 10 ? 0 : resto;
  if (d1 !== parseInt(digitos.charAt(9), 10)) return false;

  soma = 0;
  for (let i = 0; i < 10; i++) {
    soma += parseInt(digitos.charAt(i), 10) * (11 - i);
  }
  resto = (soma * 10) % 11;
  let d2 = resto >= 10 ? 0 : resto;
  if (d2 !== parseInt(digitos.charAt(10), 10)) return false;

  return true;
}

function formatarCpfSimples(valor) {
  if (!valor) return '-';
  const nums = valor.replace(/\D/g, '').slice(0, 11);
  if (nums.length === 11) {
    return nums.replace(/(\d{3})(\d{3})(\d{3})(\d{2})/, '$1.$2.$3-$4');
  }
  return valor;
}

function formatarEValidarCpf(input) {
  let nums = input.value.replace(/\D/g, '').slice(0, 11);
  if (nums.length > 9) {
    input.value = nums.replace(/(\d{3})(\d{3})(\d{3})(\d{1,2})/, '$1.$2.$3-$4');
  } else if (nums.length > 6) {
    input.value = nums.replace(/(\d{3})(\d{3})(\d{1,3})/, '$1.$2.$3');
  } else if (nums.length > 3) {
    input.value = nums.replace(/(\d{3})(\d{1,3})/, '$1.$2');
  } else {
    input.value = nums;
  }

  const badge = document.getElementById("cpfStatusBadge");
  const iconWrapper = document.getElementById("cpfIconWrapper");

  if (nums.length < 11) {
    badge.textContent = `${nums.length}/11 dígitos`;
    badge.className = "text-[11px] font-semibold text-purple-400";
    input.className = "w-full h-10 pl-3.5 pr-9 rounded-lg border border-purple-200 text-xs text-purple-950 placeholder-purple-300 font-mono focus:outline-none focus:border-pink-500";
    iconWrapper.innerHTML = `<svg class="w-4 h-4 text-purple-400" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 12h6m-6 4h6m2 5H7a2 2 0 01-2-2V5a2 2 0 012-2h5.586a1 1 0 01.707.293l5.414 5.414a1 1 0 01.293.707V19a2 2 0 01-2 2z"/></svg>`;
    return;
  }

  if (validarCpf(input.value)) {
    badge.textContent = "✓ CPF Válido";
    badge.className = "text-[11px] font-bold text-pink-600";
    input.className = "w-full h-10 pl-3.5 pr-9 rounded-lg border border-pink-500 text-xs text-purple-950 font-mono focus:outline-none focus:border-pink-600";
    iconWrapper.innerHTML = `<svg class="w-4 h-4 text-pink-600" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M5 13l4 4L19 7"/></svg>`;
  } else {
    badge.textContent = "✕ CPF Inválido";
    badge.className = "text-[11px] font-bold text-rose-600";
    input.className = "w-full h-10 pl-3.5 pr-9 rounded-lg border border-rose-500 text-xs text-purple-950 font-mono focus:outline-none focus:border-rose-600";
    iconWrapper.innerHTML = `<svg class="w-4 h-4 text-rose-600" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M6 18L18 6M6 6l12 12"/></svg>`;
  }
}

function formatarTelefoneSimples(valor) {
  if (!valor) return '-';
  const v = valor.replace(/\D/g, '').slice(0, 11);
  if (v.length === 11) {
    return v.replace(/^(\d{2})(\d{5})(\d{4})/, '($1) $2-$3');
  } else if (v.length === 10) {
    return v.replace(/^(\d{2})(\d{4})(\d{4})/, '($1) $2-$3');
  }
  return valor;
}

function formatarTelefone(input) {
  let v = input.value.replace(/\D/g, '').slice(0, 11);
  if (v.length > 10) {
    v = v.replace(/^(\d{2})(\d{5})(\d{4})/, '($1) $2-$3');
  } else if (v.length > 6) {
    v = v.replace(/^(\d{2})(\d{4})(\d{0,4})/, '($1) $2-$3');
  } else if (v.length > 2) {
    v = v.replace(/^(\d{2})(\d{0,5})/, '($1) $2');
  } else if (v.length > 0) {
    v = v.replace(/^(\d*)/, '($1');
  }
  input.value = v;
}

function atualizarListaBairros() {
  const bairrosUnicos = [...new Set(clientes.map(c => c.bairro).filter(Boolean))].sort();

  const datalist = document.getElementById("listaBairrosSugestoes");
  if (datalist) {
    datalist.innerHTML = bairrosUnicos.map(b => `<option value="${b}"></option>`).join('');
  }

  const selectFiltro = document.getElementById("filtroBairroClientes");
  if (selectFiltro) {
    const atual = selectFiltro.value;
    selectFiltro.innerHTML = '<option value="">Todos os Bairros</option>' + 
      bairrosUnicos.map(b => `<option value="${b}" ${b === atual ? 'selected' : ''}>${b}</option>`).join('');
  }
}

function iniciarRelogio() {
  const tick = () => {
    const agora = new Date();
    const topClock = document.getElementById("topbarClock");
    if (topClock) topClock.textContent = agora.toLocaleTimeString('pt-BR');
  };
  tick();
  setInterval(tick, 1000);
}

function toggleSidebar() {
  const sidebar = document.getElementById("mainSidebar");
  const overlay = document.getElementById("sidebarOverlay");
  const isOpen = !sidebar.classList.contains("-translate-x-full");
  if (isOpen) {
    sidebar.classList.add("-translate-x-full");
    overlay.classList.add("hidden");
  } else {
    sidebar.classList.remove("-translate-x-full");
    overlay.classList.remove("hidden");
  }
}

function abrirModalJson() {
  alternarTabJson(jsonTabAtiva);
  document.getElementById("modalJson").classList.remove("hidden");
}

function fecharModalJson() {
  document.getElementById("modalJson").classList.add("hidden");
}

function alternarTabJson(tipo) {
  jsonTabAtiva = tipo;
  const tabC = document.getElementById("tabJsonClientes");
  const tabP = document.getElementById("tabJsonPedidos");
  const lblDown = document.getElementById("lblDownloadJson");
  const area = document.getElementById("jsonArea");

  if (tipo === "clientes") {
    tabC.className = "px-3 py-1.5 rounded-lg text-xs font-bold bg-pink-500 text-white";
    tabP.className = "px-3 py-1.5 rounded-lg text-xs font-semibold text-purple-700 hover:bg-purple-100";
    lblDown.textContent = "Baixar clientes.json";
    area.value = JSON.stringify(clientes, null, 2);
  } else {
    tabC.className = "px-3 py-1.5 rounded-lg text-xs font-semibold text-purple-700 hover:bg-purple-100";
    tabP.className = "px-3 py-1.5 rounded-lg text-xs font-bold bg-pink-500 text-white";
    lblDown.textContent = "Baixar pedidos.json";
    area.value = JSON.stringify(pedidos, null, 2);
  }
}

function copiarJson() {
  const area = document.getElementById("jsonArea");
  area.select();
  navigator.clipboard.writeText(area.value).then(() => {
    mostrarToast("JSON copiado para a área de transferência!", "success");
  });
}

function baixarArquivoJson() {
  const nome = jsonTabAtiva === "clientes" ? "clientes.json" : "pedidos.json";
  const dados = jsonTabAtiva === "clientes" ? clientes : pedidos;
  const jsonStr = JSON.stringify(dados, null, 2);
  const blob = new Blob([jsonStr], { type: "application/json;charset=utf-8" });
  const url = URL.createObjectURL(blob);
  const link = document.createElement("a");
  link.href = url;
  link.download = nome;
  document.body.appendChild(link);
  link.click();
  document.body.removeChild(link);
  URL.revokeObjectURL(url);
  mostrarToast(`Download de ${nome} concluído!`, "success");
}

async function carregarJsonDoTextarea() {
  const texto = document.getElementById("jsonArea").value;
  try {
    const parsed = JSON.parse(texto);
    if (!Array.isArray(parsed)) throw new Error("O JSON precisa ser um array.");

    if (jsonTabAtiva === "clientes") {
      clientes = parsed;
      await salvarClientesDisco();
      atualizarListaBairros();
    } else {
      pedidos = parsed;
      localStorage.setItem("apex_restaurante_pedidos", JSON.stringify(pedidos));
      try {
        await fetch(`${API_BASE}/api/pedidos`, {
          method: 'POST',
          headers: { 'Content-Type': 'application/json; charset=utf-8' },
          body: JSON.stringify(pedidos)
        });
      } catch(e) {}
    }

    fecharModalJson();
    if (telaAtual === "resumo") renderizarTelaResumo();
    else renderizarTabelaClientes();

    mostrarToast(`Base de ${jsonTabAtiva} atualizada no disco com sucesso!`, "success");
  } catch (err) {
    mostrarToast(`Erro ao ler JSON: ${err.message}`, "danger");
  }
}

function mostrarToast(mensagem, tipo = 'info') {
  const container = document.getElementById("toastContainer");
  const toast = document.createElement("div");
  const config = {
    'success': { bg: 'bg-purple-950 border-pink-500', icon: '✓', text: 'text-pink-400' },
    'danger': { bg: 'bg-purple-950 border-rose-500', icon: '✕', text: 'text-rose-400' },
    'info': { bg: 'bg-purple-950 border-purple-400', icon: 'ℹ', text: 'text-purple-300' }
  }[tipo] || { bg: 'bg-purple-950 border-purple-800', icon: '•', text: 'text-white' };

  toast.className = `pointer-events-auto flex items-center space-x-2.5 px-4 py-3 rounded-xl shadow-apex-4 border-l-4 text-xs text-white ${config.bg} transition-all duration-300 transform translate-y-3 opacity-0`;
  toast.innerHTML = `<span class="font-bold ${config.text} text-sm">${config.icon}</span><span class="font-medium text-purple-100">${mensagem}</span>`;

  container.appendChild(toast);
  setTimeout(() => {
    toast.classList.remove("translate-y-3", "opacity-0");
    toast.classList.add("translate-y-0", "opacity-100");
  }, 10);

  setTimeout(() => {
    toast.classList.remove("translate-y-0", "opacity-100");
    toast.classList.add("translate-y-3", "opacity-0");
    setTimeout(() => toast.remove(), 300);
  }, 3500);
}

// ---------- Helpers para os cards de Resumo ----------

/** Renderiza o card "Faturamento por Unidade" usando barras CSS — sem dependência do Plotly */
async function carregarFaturamentoUnidade() {
  const container = document.getElementById('graficoFaturamentoUnidade');
  if (!container) return;

  // Skeleton enquanto carrega
  container.innerHTML = `<div class="flex items-center justify-center h-full text-xs text-purple-300 animate-pulse">Carregando...</div>`;

  try {
    const resp = await fetch(`${API_BASE}/api/vendas/unidades`, { cache: 'no-store' });
    if (!resp.ok) throw new Error('status ' + resp.status);
    const data = await resp.json();

    if (!Array.isArray(data) || data.length === 0) {
      container.innerHTML = `<p class="text-xs text-purple-400 text-center py-4">Sem dados disponíveis.</p>`;
      return;
    }

    const maxFat = data[0].faturamento || 1;
    const cores = ['#EC4899', '#8B5CF6', '#F97316', '#EAB308', '#10B981', '#06B6D4'];
    const medalhas = ['🥇', '🥈', '🥉'];

    container.innerHTML = data.map((u, i) => {
      const perc = Math.round((u.faturamento / maxFat) * 100);
      const cor = cores[i % cores.length];
      const medalha = medalhas[i] ?? `${i + 1}º`;
      const fat = Number(u.faturamento).toLocaleString('pt-BR', { style: 'currency', currency: 'BRL' });
      const tk  = Number(u.ticket_medio).toLocaleString('pt-BR', { style: 'currency', currency: 'BRL' });
      return `
        <div class="space-y-1">
          <div class="flex items-center justify-between gap-2 text-xs">
            <div class="flex items-center gap-1.5 min-w-0">
              <span class="text-sm">${medalha}</span>
              <span class="font-semibold text-purple-950 truncate">${escapeHtml(u.unidade)}</span>
            </div>
            <div class="text-right shrink-0">
              <span class="font-bold text-purple-950 tnum">${fat}</span>
              <span class="text-purple-400 font-normal ml-1">(${u.pedidos} ped.)</span>
            </div>
          </div>
          <div class="w-full h-2 bg-purple-50 rounded-full overflow-hidden">
            <div class="h-full rounded-full transition-all duration-700" style="width:${perc}%;background:${cor}"></div>
          </div>
          <div class="text-[10px] text-purple-400 text-right">Ticket médio: ${tk}</div>
        </div>`;
    }).join('');

  } catch (e) {
    container.innerHTML = `<p class="text-xs text-rose-400 text-center py-4">Erro ao carregar dados. Verifique se o servidor está ativo.</p>`;
    console.error('Erro ao carregar faturamento por unidade:', e);
  }
}

/** Renderiza o card "Vendas por Dia" com gráfico de barras vertical */
async function carregarVendasPorDia() {
  const container = document.getElementById('graficoVendasPorDia');
  if (!container) return;

  container.innerHTML = `<div class="flex items-center justify-center h-40 text-xs text-purple-300 animate-pulse">Carregando...</div>`;

  try {
    const resp = await fetch(`${API_BASE}/api/vendas/por-dia`, { cache: 'no-store' });
    if (!resp.ok) throw new Error('status ' + resp.status);
    const data = await resp.json();

    if (!Array.isArray(data) || data.length === 0) {
      container.innerHTML = `<p class="text-xs text-purple-400 text-center py-4">Sem dados de vendas diárias disponíveis.</p>`;
      return;
    }

    const maxFat = Math.max(...data.map(d => Number(d.faturamento) || 0), 1);
    const totalPeriodo = data.reduce((acc, d) => acc + (Number(d.faturamento) || 0), 0);
    const mediaDiaria = totalPeriodo / data.length;
    const melhorDia = data.reduce((best, d) => (Number(d.faturamento) > Number(best.faturamento) ? d : best), data[0]);

    const fmtBRL = (v) => Number(v).toLocaleString('pt-BR', { style: 'currency', currency: 'BRL' });

    const barrasHtml = data.map((d) => {
      const fat = Number(d.faturamento) || 0;
      const altPerc = Math.max(4, Math.round((fat / maxFat) * 100));
      const dataCurta = escapeHtml(String(d.data || '').slice(0, 5));
      const valorFmt = fmtBRL(fat);
      const titulo = `${escapeHtml(d.data)} — ${valorFmt} (${Number(d.pedidos || 0)} ped. | Ticket: ${fmtBRL(d.ticket_medio || 0)})`;
      return `
        <div class="relative flex flex-col items-center justify-end min-w-[26px] flex-1 group cursor-pointer" title="${titulo}">
          <div class="pointer-events-none opacity-0 group-hover:opacity-100 transition-opacity duration-150 absolute -top-7 left-1/2 -translate-x-1/2 z-20 whitespace-nowrap rounded-md bg-purple-950 text-white text-[10px] font-bold px-2 py-1 shadow-md tnum">
            ${escapeHtml(dataCurta)}: ${valorFmt}
          </div>
          <div class="w-full h-36 flex items-end justify-center">
            <div class="w-4 rounded-t-md bg-gradient-to-t from-purple-600 to-pink-500 group-hover:from-pink-600 group-hover:to-orange-400 transition-all duration-300" style="height:${altPerc}%"></div>
          </div>
          <span class="mt-1.5 text-[9px] text-purple-500 tnum whitespace-nowrap -rotate-45 origin-top-left translate-y-1">${dataCurta}</span>
        </div>`;
    }).join('');

    container.innerHTML = `
      <div class="flex flex-wrap items-center justify-between gap-3 mb-3 text-xs bg-purple-50/60 rounded-lg px-3 py-2 border border-purple-100">
        <div><span class="text-purple-500">Dias:</span> <strong class="text-purple-950 tnum">${data.length}</strong></div>
        <div><span class="text-purple-500">Média/dia:</span> <strong class="text-purple-950 tnum">${fmtBRL(mediaDiaria)}</strong></div>
        <div><span class="text-purple-500">Melhor dia:</span> <strong class="text-pink-600 tnum">${escapeHtml(melhorDia.data)} (${fmtBRL(melhorDia.faturamento)})</strong></div>
      </div>
      <div class="overflow-x-auto pb-5">
        <div class="flex items-end gap-1.5 min-w-max pt-8 px-6">
          ${barrasHtml}
        </div>
      </div>`;
  } catch (e) {
    container.innerHTML = `<p class="text-xs text-rose-400 text-center py-4">Não foi possível carregar o gráfico de vendas por dia. Verifique se o servidor está ativo.</p>`;
    console.error('Erro ao carregar vendas por dia:', e);
  }
}

/** Renderiza o card "Top 10 Clientes" com numeração automática e badge colorido por nível */
async function carregarTop10Clientes() {
  const tbody = document.getElementById('tabelaTop10Clientes');
  if (!tbody) return;

  tbody.innerHTML = `<tr><td colspan="5" class="py-4 text-center text-xs text-purple-300 animate-pulse">Carregando...</td></tr>`;

  try {
    const resp = await fetch(`${API_BASE}/api/vendas/ranking`, { cache: 'no-store' });
    if (!resp.ok) throw new Error('status ' + resp.status);
    const data = await resp.json();

    if (!Array.isArray(data) || data.length === 0) {
      tbody.innerHTML = `<tr><td colspan="5" class="py-4 text-center text-purple-400 text-xs">Sem dados disponíveis.</td></tr>`;
      return;
    }

    const medalhas = ['🥇', '🥈', '🥉'];

    tbody.innerHTML = data.map((row, i) => {
      const pos = medalhas[i] ?? `${i + 1}º`;
      const gasto = Number(row.gasto_total || 0).toLocaleString('pt-BR', { style: 'currency', currency: 'BRL' });
      const nome   = escapeHtml(row.nome   || '—');
      const bairro = escapeHtml(row.bairro || '—');
      const peds   = Number(row.pedidos || 0);
      const nivel  = row.nivel || 'Regular';

      const nivelBadge = nivel === 'VIP'
        ? `<span class="inline-flex items-center gap-1 px-2 py-0.5 rounded-full text-[10px] font-bold bg-yellow-50 text-yellow-700 border border-yellow-300">⭐ VIP</span>`
        : `<span class="inline-flex items-center gap-1 px-2 py-0.5 rounded-full text-[10px] font-semibold bg-purple-50 text-purple-600 border border-purple-200">Regular</span>`;

      return `
        <tr class="hover:bg-purple-50/60 transition-colors">
          <td class="py-2 px-2 text-center text-sm font-bold">${pos}</td>
          <td class="py-2 px-2 font-semibold text-purple-950 max-w-[120px] truncate">${nome}</td>
          <td class="py-2 px-2 text-purple-500 text-[11px] hidden sm:table-cell">${bairro}</td>
          <td class="py-2 px-2 text-right text-purple-900 tnum font-bold">${gasto}</td>
          <td class="py-2 px-2 text-center">${nivelBadge}</td>
        </tr>`;
    }).join('');

  } catch (e) {
    tbody.innerHTML = `<tr><td colspan="5" class="py-4 text-center text-xs text-rose-400">Erro ao carregar. Servidor ativo?</td></tr>`;
    console.error('Erro ao carregar ranking de clientes:', e);
  }
}

/** Renderiza o card "Ranking de Pares (Combos Frequentes)" */
async function carregarCombosFrequentes() {
  const tbody = document.getElementById('tabelaCombosFrequentes');
  if (!tbody) return;

  tbody.innerHTML = `<tr><td colspan="4" class="py-4 text-center text-xs text-purple-300 animate-pulse">Carregando...</td></tr>`;

  try {
    const resp = await fetch(`${API_BASE}/api/vendas/combos`, { cache: 'no-store' });
    if (!resp.ok) throw new Error('status ' + resp.status);
    const data = await resp.json();

    if (!Array.isArray(data) || data.length === 0) {
      tbody.innerHTML = `<tr><td colspan="4" class="py-4 text-center text-purple-400 text-xs">Sem dados disponíveis.</td></tr>`;
      return;
    }

    const medalhas = ['🥇', '🥈', '🥉'];

    tbody.innerHTML = data.map((row, i) => {
      const pos = medalhas[i] ?? `${i + 1}º`;
      const item1 = escapeHtml(row.item_1 || '—');
      const item2 = escapeHtml(row.item_2 || '—');
      const peds = Number(row.pedidos || 0);
      const perc = Number(row.percentual || 0).toLocaleString('pt-BR', { minimumFractionDigits: 1, maximumFractionDigits: 1 });

      return `
        <tr class="hover:bg-purple-50/60 transition-colors">
          <td class="py-2 px-2 text-center text-sm font-bold">${pos}</td>
          <td class="py-2 px-2 font-semibold text-purple-950">${item1} <span class="text-pink-500 font-bold mx-1">+</span> ${item2}</td>
          <td class="py-2 px-2 text-right text-purple-900 tnum font-bold">${peds}</td>
          <td class="py-2 px-2 text-right text-purple-600 tnum">${perc}%</td>
        </tr>`;
    }).join('');
  } catch (e) {
    tbody.innerHTML = `<tr><td colspan="4" class="py-4 text-center text-xs text-rose-400">Não foi possível carregar os combos frequentes. Verifique se o servidor está ativo.</td></tr>`;
    console.error('Erro ao carregar combos frequentes:', e);
  }
}

/** Renderiza o card "Clientes Inativos (Campanha WhatsApp)" */
async function carregarClientesInativos() {
  const tbody = document.getElementById('tabelaClientesInativos');
  if (!tbody) return;

  tbody.innerHTML = `<tr><td colspan="6" class="py-4 text-center text-xs text-purple-300 animate-pulse">Carregando...</td></tr>`;

  try {
    const resp = await fetch(`${API_BASE}/api/vendas/inativos`, { cache: 'no-store' });
    if (!resp.ok) throw new Error('status ' + resp.status);
    const data = await resp.json();

    if (!Array.isArray(data) || data.length === 0) {
      tbody.innerHTML = `<tr><td colspan="6" class="py-4 text-center text-purple-400 text-xs">Nenhum cliente inativo no momento.</td></tr>`;
      return;
    }

    tbody.innerHTML = data.map((row) => {
      const nome = escapeHtml(row.nome || '—');
      const bairro = escapeHtml(row.bairro || '—');
      const dias = Number(row.dias_inativo || 0);
      const pedidos = Number(row.pedidos || 0);
      const gasto = Number(row.gasto_total || 0).toLocaleString('pt-BR', { style: 'currency', currency: 'BRL' });
      const telLimpo = String(row.telefone || '').replace(/\D/g, '');
      const msg = encodeURIComponent(`Olá ${row.nome || ''}! Sentimos sua falta no Lanches da Jujuba. Que tal aproveitar um cupom especial hoje?`);
      const waLink = telLimpo ? `https://wa.me/55${telLimpo}?text=${msg}` : '';

      const botaoWa = waLink
        ? `<a href="${waLink}" target="_blank" rel="noopener noreferrer" title="Enviar campanha no WhatsApp" class="inline-flex items-center gap-1 px-2.5 py-1 rounded-md text-[11px] font-semibold bg-emerald-50 text-emerald-700 border border-emerald-200 hover:bg-emerald-100 transition-colors">
             <svg class="w-3.5 h-3.5" fill="currentColor" viewBox="0 0 24 24"><path d="M.057 24l1.687-6.163c-1.041-1.804-1.588-3.849-1.587-5.946.003-6.556 5.338-11.891 11.893-11.891 3.181.001 6.167 1.24 8.413 3.488 2.245 2.248 3.481 5.236 3.48 8.414-.003 6.557-5.338 11.892-11.893 11.892-1.99-.001-3.951-.5-5.688-1.448l-6.305 1.654zm6.597-3.807c1.676.995 3.276 1.591 5.392 1.592 5.448 0 9.886-4.434 9.889-9.885.002-5.462-4.415-9.89-9.881-9.892-5.452 0-9.887 4.434-9.889 9.884-.001 2.225.651 3.891 1.746 5.634l-.999 3.648 3.742-.981z"/></svg>
             <span>WhatsApp</span>
           </a>`
        : `<span class="text-purple-300 text-[11px]">Sem telefone</span>`;

      return `
        <tr class="hover:bg-purple-50/60 transition-colors">
          <td class="py-2 px-2 font-semibold text-purple-950">${nome}</td>
          <td class="py-2 px-2 text-purple-700">${bairro}</td>
          <td class="py-2 px-2 text-right font-bold text-pink-600 tnum">${dias} dias</td>
          <td class="py-2 px-2 text-right text-purple-900 tnum">${pedidos}</td>
          <td class="py-2 px-2 text-right text-purple-900 tnum font-semibold">${gasto}</td>
          <td class="py-2 px-2 text-center">${botaoWa}</td>
        </tr>`;
    }).join('');
  } catch (e) {
    tbody.innerHTML = `<tr><td colspan="6" class="py-4 text-center text-xs text-rose-400">Não foi possível carregar os clientes inativos. Verifique se o servidor está ativo.</td></tr>`;
    console.error('Erro ao carregar clientes inativos:', e);
  }
}

// ---------- Utilitário: escapeHtml ----------
function escapeHtml(str) {
  return String(str)
    .replace(/&/g, '&amp;')
    .replace(/</g, '&lt;')
    .replace(/>/g, '&gt;')
    .replace(/"/g, '&quot;')
    .replace(/'/g, '&#39;');
}
