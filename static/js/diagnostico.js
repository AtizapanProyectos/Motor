(() => {
  'use strict';
  const root = document.getElementById('diagnostic-app');
  if (!root) return;
  // A short, nonblocking entrance; the conversation stays usable throughout.
  if (window.matchMedia && !window.matchMedia('(prefers-reduced-motion: reduce)').matches) {
    root.classList.add('chat-entering');
    window.setTimeout(() => root.classList.remove('chat-entering'), 900);
  }
  const $ = id => document.getElementById(id);
  const catalog = $('catalog'), conversation = $('conversation'), help = $('help-panel');
  const messages = $('messages'), input = $('messageInput'), form = $('message-form');
  let currentDefect = '', selectedSolution = '', offeredSolutions = [], busy = false, saved = false;
  const clean = value => String(value || '').replace(/[\p{Extended_Pictographic}\uFE0F\u200D\u2705\u274C\u26A0]/gu, '').trim();
  const icon = name => { const svg = document.createElementNS('http://www.w3.org/2000/svg', 'svg'); svg.classList.add('icon'); svg.setAttribute('aria-hidden', 'true'); const use = document.createElementNS(svg.namespaceURI, 'use'); use.setAttribute('href', `#i-${name}`); svg.append(use); return svg; };
  const scroll = () => { messages.scrollTop = messages.scrollHeight; };
  function setBusy(value) {
    busy = value;
    root.setAttribute('aria-busy', String(value));
    document.querySelectorAll('.defect-option, .chat-action, #new-query, #help-toggle, #messageInput, #send-message').forEach(el => { el.disabled = value || (!!selectedSolution && (el.id === 'messageInput' || el.id === 'send-message')); });
  }
  function stage(number, detail) {
    document.querySelectorAll('.flow-node').forEach((el, i) => { el.classList.toggle('is-complete', i < number - 1); if (i === number - 1) el.setAttribute('aria-current', 'step'); else el.removeAttribute('aria-current'); });
    if (detail) $('solution-detail').textContent = detail;
  }
  function addMessage(text, type = 'assistant') {
    const el = document.createElement('div'); el.className = `message ${type}`; el.dataset.speaker = type === 'user' ? 'Tú' : 'FOLMEX'; el.textContent = clean(text); messages.append(el); scroll(); return el;
  }
  function addAction(label, handler, primary = false) {
    const button = document.createElement('button'); button.type = 'button'; button.className = `button chat-action${primary ? ' button-primary' : ''}`; button.textContent = label; button.addEventListener('click', handler); return button;
  }
  async function request(url, payload) {
    const response = await fetch(url, { method: 'POST', headers: { 'Content-Type': 'application/json', 'X-CSRFToken': root.dataset.csrf }, body: JSON.stringify(payload) });
    if (response.redirected) { window.location.assign(response.url); throw new Error('Tu sesión terminó. Inicia sesión para continuar.'); }
    let data; try { data = await response.json(); } catch { throw new Error('No se pudo leer la respuesta. Intenta de nuevo.'); }
    if (!response.ok || data.error || data.success === false) throw new Error(data.error || 'No se completó la solicitud. Intenta de nuevo.');
    return data;
  }
  function clearActions() { messages.querySelectorAll('.chat-actions, .solution-actions').forEach(el => el.remove()); }
  function renderResponse(data) {
    offeredSolutions = data.solutions || [];
    addMessage(data.response);
    const type = clean(data.response).match(/Tipo ([A-E])/i);
    if (type) { $('context-level').textContent = `Tipo ${type[1].toUpperCase()}`; stage(2, `Revisión · Tipo ${type[1].toUpperCase()}`); }
    if (data.show_yes_no_buttons) {
      const actions = document.createElement('div'); actions.className = 'chat-actions'; actions.setAttribute('aria-label', 'Respuesta sobre la solución');
      actions.append(addAction('Sí', () => send('sí'), true), addAction('No', () => send('no'))); messages.append(actions);
    }
    if (data.solutions?.length) {
      const actions = document.createElement('div'); actions.className = 'solution-actions';
      data.solutions.forEach(solution => { const button = addAction(solution, () => selectSolution(solution)); button.classList.add('solution-action'); button.prepend(icon('arrow')); actions.append(button); }); messages.append(actions);
    }
    scroll();
  }
  async function send(message) {
    if (busy || !message.trim()) return false;
    if (offeredSolutions.length) {
      const match = offeredSolutions.find(solution => solution.trim().toLocaleLowerCase('es') === message.trim().toLocaleLowerCase('es'));
      if (match) return selectSolution(match);
      addMessage('Elige una de las soluciones de la lista para registrar el resultado.', 'error');
      return false;
    }
    clearActions(); addMessage(message, 'user');
    setBusy(true); const loading = document.createElement('div'); loading.className = 'typing'; loading.setAttribute('role', 'status'); loading.append(icon('loader'), document.createTextNode('Consultando la matriz…')); messages.append(loading); scroll();
    let ok = false;
    try { renderResponse(await request(root.dataset.chatUrl, { message })); ok = true; }
    catch (error) { addMessage(error.message, 'error'); }
    finally { loading.remove(); setBusy(false); (messages.querySelector('.chat-action') || input).focus(); }
    return ok;
  }
  async function chooseDefect(name) {
    if (busy) return;
    if (currentDefect && !(await reset())) return;
    currentDefect = name; selectedSolution = ''; saved = false;
    catalog.hidden = true; help.hidden = true; conversation.hidden = false;
    $('defect-detail').textContent = name; $('context-defect').textContent = name; $('context-level').textContent = 'Consulta inicial'; $('context-solution').textContent = 'Sin seleccionar';
    stage(2, 'Consultando la matriz');
    if (!(await send(name))) { stage(2, 'Consulta pendiente'); const retry = document.createElement('div'); retry.className = 'chat-actions'; retry.append(addAction('Reintentar consulta', () => send(name))); messages.append(retry); }
    $('conversation-title').focus();
  }
  async function selectSolution(solution) {
    if (busy) return;
    setBusy(true);
    try {
      await request(root.dataset.chatUrl, { message: solution, is_solution_selection: true, auto_save: false });
      clearActions(); offeredSolutions = []; selectedSolution = solution; $('context-solution').textContent = solution;
      addMessage(solution, 'user'); addMessage('Solución seleccionada. Guarda el resultado para añadirlo al registro.');
      stage(3); $('result-detail').textContent = 'Pendiente de guardar';
      const actions = document.createElement('div'); actions.className = 'chat-actions'; const button = addAction('Guardar resultado', save, true); button.prepend(icon('save')); actions.append(button); messages.append(actions);
      return true;
    } catch (error) { addMessage(error.message, 'error'); return false; }
    finally { setBusy(false); scroll(); (messages.querySelector('.chat-action') || input).focus(); }
  }
  async function save() {
    if (busy || saved || !currentDefect || !selectedSolution) return;
    setBusy(true);
    try {
      await request(root.dataset.saveUrl, { defecto: currentDefect, solucion: selectedSolution });
      saved = true; clearActions(); addMessage('Resultado guardado. Puedes iniciar una nueva consulta.', 'notice');
      $('result-detail').textContent = 'Resultado guardado'; document.querySelectorAll('.flow-node').forEach(el => el.classList.add('is-complete'));
      const actions = document.createElement('div'); actions.className = 'chat-actions'; actions.append(addAction('Nueva consulta', reset)); messages.append(actions);
    } catch (error) { addMessage(`No se guardó el resultado. ${error.message}`, 'error'); }
    finally { setBusy(false); scroll(); (messages.querySelector('.chat-action') || input).focus(); }
  }
  async function reset() {
    if (busy) return false;
    setBusy(true);
    try {
      await request(root.dataset.chatUrl, { reset: true });
      currentDefect = ''; selectedSolution = ''; offeredSolutions = []; saved = false; messages.replaceChildren(); input.value = ''; $('page-status').hidden = true;
      catalog.hidden = false; conversation.hidden = true; help.hidden = true; $('help-toggle').setAttribute('aria-expanded', 'false');
      $('defect-detail').textContent = 'Selecciona un defecto'; $('solution-detail').textContent = 'Consulta la matriz'; $('result-detail').textContent = 'Guarda lo que funcionó';
      $('defect-search').value = ''; filterCatalog(); stage(1); $('defect-search').focus(); return true;
    } catch (error) { $('page-status').hidden = false; $('page-status').textContent = `No se pudo reiniciar la consulta. ${error.message}`; return false; }
    finally { setBusy(false); }
  }
  function filterCatalog() {
    const query = $('defect-search').value.normalize('NFD').replace(/[\u0300-\u036f]/g, '').toLowerCase().trim(); let total = 0;
    document.querySelectorAll('.defect-group').forEach(group => {
      let count = 0; group.querySelectorAll('.defect-option').forEach(button => { const label = button.dataset.defect.normalize('NFD').replace(/[\u0300-\u036f]/g, '').toLowerCase(); button.hidden = !label.includes(query); if (!button.hidden) count++; }); group.hidden = !count; group.querySelector('.group-count').textContent = count; total += count;
    });
    $('search-count').textContent = `${total} ${total === 1 ? 'defecto disponible' : 'defectos disponibles'}`; $('no-results').hidden = total > 0;
    $('catalog-disclosure').open = !!query;
  }
  function launchQuery() {
    const query = $('defect-search').value.trim().toLocaleLowerCase('es');
    const visible = [...document.querySelectorAll('.defect-option')].filter(button => !button.hidden);
    const exact = visible.find(button => button.dataset.defect.toLocaleLowerCase('es') === query);
    if (exact || (query && visible.length === 1)) chooseDefect((exact || visible[0]).dataset.defect);
    else { $('catalog-disclosure').open = true; (visible[0] || $('clear-search')).focus(); }
  }
  $('start-query').addEventListener('click', launchQuery);
  $('defect-search').addEventListener('keydown', event => { if (event.key === 'Enter') { event.preventDefault(); launchQuery(); } });
  document.querySelectorAll('[data-start-defect]').forEach(button => button.addEventListener('click', () => chooseDefect(button.dataset.startDefect)));
  document.querySelectorAll('.defect-option').forEach(button => button.addEventListener('click', () => chooseDefect(button.dataset.defect)));
  $('defect-search').addEventListener('input', filterCatalog);
  $('clear-search').addEventListener('click', () => { $('defect-search').value = ''; filterCatalog(); $('catalog-disclosure').open = true; $('defect-search').focus(); });
  $('new-query').addEventListener('click', reset);
  $('help-toggle').addEventListener('click', () => {
    const opening = help.hidden; help.hidden = !opening; catalog.hidden = opening || !!currentDefect; conversation.hidden = opening || !currentDefect; $('help-toggle').setAttribute('aria-expanded', String(opening)); if (opening) $('help-title').focus(); else $('help-toggle').focus();
  });
  $('close-help').addEventListener('click', () => $('help-toggle').click());
  form.addEventListener('submit', async event => { event.preventDefault(); if (!currentDefect || saved || busy) return; const message = input.value.trim(); if (message && await send(message)) input.value = ''; });
  input.addEventListener('keydown', event => { if (event.key === 'Enter' && !event.shiftKey) { event.preventDefault(); form.requestSubmit(); } });
  filterCatalog();
})();
