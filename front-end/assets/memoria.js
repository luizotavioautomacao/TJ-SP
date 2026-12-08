/*
 * Jogo da Memória — módulo independente do leitor.
 *
 *   Memoria.montar(elemento, pares, { id, titulos })
 *     pares   : [{ a: 'texto da carta A', b: 'texto da carta B' }, ...]  (um par = carta A + carta B)
 *     id      : chave para guardar o melhor resultado no navegador (localStorage)
 *     titulos : rótulos das duas metades, ex.: ['Número', 'Onde']
 *
 *     questoes: { 'texto da carta A': [questões] } (opcional) — ao formar o par, as questões dele aparecem embaixo do tabuleiro,
 *               com o markup e o comportamento comuns de assets/questao.js (marcar, F, Conferir — como nas Histórias)
 *
 *   Memoria.paresDaTabela(markdown, tituloDaSecao)
 *     lê a primeira tabela de 2+ colunas depois do título (## ...) e devolve os pares (coluna 1 × coluna 2).
 *
 *   Memoria.questoesDoMarkdown(markdown)
 *     lê o trecho entre <!-- memoria-questoes --> e <!-- /memoria-questoes -->: um ou mais blocos "### <carta A>" por par,
 *     o enunciado, as alternativas "- A) …" e a linha "> ✅ **C** — comentário".
 *
 * O CSS vem embutido e usa as variáveis de cor da página (--surface, --accent…), com valores de reserva.
 */
(function () {
  const CSS = `
.mem { margin: 16px 0 28px; }
.mem-barra { display: flex; flex-wrap: wrap; gap: 10px 16px; align-items: center; margin-bottom: 14px; font-size: .92rem; }
.mem-barra label { display: inline-flex; gap: 6px; align-items: center; }
.mem-barra select, .mem-barra button { font: inherit; padding: 6px 12px; border-radius: 8px; border: 1px solid var(--border, #ddd);
  background: var(--surface, #fff); color: inherit; cursor: pointer; }
.mem-barra button:hover { border-color: var(--accent, #1f4e79); color: var(--accent, #1f4e79); }
.mem-placar { margin-left: auto; color: var(--muted, #777); }
.mem-grade { display: grid; grid-template-columns: repeat(auto-fill, minmax(150px, 1fr)); gap: 10px; }
.mem-carta { position: relative; min-height: 112px; border: 0; padding: 0; background: none; cursor: pointer; perspective: 800px; font: inherit; color: inherit; }
.mem-face { position: absolute; inset: 0; display: flex; align-items: center; justify-content: center; text-align: center; padding: 10px;
  border-radius: 12px; border: 1px solid var(--border, #ddd); backface-visibility: hidden; transition: transform .35s ease; line-height: 1.3; }
.mem-verso { background: var(--accent, #1f4e79); color: #fff; font-size: 1.6rem; }
.mem-frente { background: var(--surface, #fff); transform: rotateY(180deg); font-size: .82rem; flex-direction: column; gap: 4px; }
.mem-frente small { font-size: .68rem; text-transform: uppercase; letter-spacing: .04em; color: var(--muted, #777); }
.mem-frente.num { font-size: 1.15rem; font-weight: 700; }
.mem-carta.virada .mem-verso { transform: rotateY(180deg); }
.mem-carta.virada .mem-frente { transform: rotateY(360deg); }
.mem-carta.par .mem-frente { border-color: var(--ok, #2e7d4f); background: var(--ok-soft, #e6f4ec); }
.mem-carta.erro .mem-frente { border-color: #c0392b; }
.mem-carta:focus-visible { outline: 2px solid var(--accent, #1f4e79); outline-offset: 2px; border-radius: 12px; }
.mem-fim { margin-top: 16px; padding: 14px 16px; border-radius: 10px; background: var(--ok-soft, #e6f4ec); border: 1px solid var(--ok, #2e7d4f); }
.mem-lista { margin-top: 18px; font-size: .9rem; }
@media (prefers-reduced-motion: reduce) { .mem-face { transition: none; } }
`;
  let cssPosto = false;
  const poeCss = () => { if (cssPosto) return; const s = document.createElement('style'); s.textContent = CSS; document.head.appendChild(s); cssPosto = true; };
  const limpa = t => t.replace(/\*\*|__|`/g, '').replace(/<br\s*\/?>/gi, ' ').trim();
  const esc = t => t.replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
  const embaralha = v => { const a = v.slice(); for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; };
  const guarda = { get: k => { try { return JSON.parse(localStorage.getItem(k)); } catch { return null; } },
                   set: (k, v) => { try { localStorage.setItem(k, JSON.stringify(v)); } catch {} } };

  function paresDaTabela(md, titulo) {
    const linhas = md.split(/\r?\n/);
    const norm = s => s.toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g, '');
    let i = titulo ? linhas.findIndex(l => /^#{1,6}\s/.test(l) && norm(l).includes(norm(titulo))) : 0;
    if (i < 0) return [];
    const pares = [];
    for (i++; i < linhas.length; i++) {
      const l = linhas[i].trim();
      if (/^#{1,6}\s/.test(l) && pares.length) break;
      if (!l.startsWith('|')) { if (pares.length) break; continue; }
      const cel = l.replace(/^\||\|$/g, '').split('|').map(c => c.trim());
      if (cel.length < 2 || cel.every(c => /^:?-{2,}:?$/.test(c))) continue;
      pares.push({ a: limpa(cel[0]), b: limpa(cel[1]) });
    }
    return pares.slice(1); // a primeira linha é o cabeçalho
  }

  function questoesDoMarkdown(md) {
    const m = md.match(/<!--\s*memoria-questoes\s*-->([\s\S]*?)(?:<!--\s*\/memoria-questoes\s*-->|$)/);
    if (!m) return {};
    const out = {};
    for (const bloco of m[1].split(/^### /m).slice(1)) {
      const linhas = bloco.split(/\r?\n/), chave = limpa(linhas[0]);
      const alts = [], enun = []; let correta = '', comentario = '';
      for (const l of linhas.slice(1)) {
        const a = l.match(/^-\s*([A-E])\)\s*(.+)$/), g = l.match(/^>\s*✅\s*\*\*([A-E])\*\*\s*[—-]?\s*(.*)$/);
        if (a) alts.push({ l: a[1], t: a[2].trim() });
        else if (g) { correta = g[1]; comentario = g[2].trim(); }
        else if (l.trim() && !alts.length) enun.push(l.trim());
      }
      if (alts.length && correta) (out[chave] ||= []).push({ enunciado: enun.join(' '), alts, correta, comentario });
    }
    return out;
  }
  // Markdown em linha: usa o marked da página se houver; senão só **negrito**
  const inline = t => window.marked?.parseInline ? marked.parseInline(t) : esc(t).replace(/\*\*(.+?)\*\*/g, '<b>$1</b>');

  function montar(el, todos, op = {}) {
    poeCss();
    const titulos = op.titulos || ['A', 'B'];
    const chave = 'tjsp:memoria:' + (op.id || 'jogo');
    const tamanhos = Array.from({ length: todos.length }, (_, k) => k + 1); // 1, 2, 3… até todos
    const questoes = op.questoes || {}, temQ = Object.keys(questoes).length > 0;
    let n = Math.min(8, todos.length), cartas = [], abertas = [], jogadas = 0, achados = 0, inicio = 0, relogio = null, travado = false;
    let respondidas = 0, certas = 0, feitas = 0, terminou = null;

    el.classList.add('mem');
    el.innerHTML = `
      <div class="mem-barra">
        <label>Pares por rodada <select>${tamanhos.map(t => `<option value="${t}"${t === n ? ' selected' : ''}>${t === todos.length ? `${t} (todos)` : t}</option>`).join('')}</select></label>
        <button type="button" data-acao="novo">🔀 Novo jogo</button>
        <span class="mem-placar" aria-live="polite"></span>
      </div>
      <div class="mem-grade" role="grid"></div>
      <div class="mem-fim" hidden></div>
      <div class="mem-questoes" aria-live="polite"></div>
      <details class="mem-lista"><summary>Ver todos os pares (${todos.length})</summary><ul>${todos.map(p => `<li><b>${esc(p.a)}</b> — ${esc(p.b)}</li>`).join('')}</ul></details>`;
    const grade = el.querySelector('.mem-grade'), placar = el.querySelector('.mem-placar'), fim = el.querySelector('.mem-fim'), blocoQ = el.querySelector('.mem-questoes');

    const tempo = () => inicio ? Math.round((Date.now() - inicio) / 1000) : 0;
    const mmss = s => `${Math.floor(s / 60)}:${String(s % 60).padStart(2, '0')}`;
    const recorde = () => (guarda.get(chave) || {})[n];
    const pinta = () => {
      const r = recorde();
      placar.textContent = `Pares: ${achados}/${n} · Jogadas: ${jogadas}${temQ ? ` · Questões: ${certas}/${respondidas}` : ''} · Tempo: ${mmss(tempo())}${r ? ` · Melhor: ${r.jogadas} ${r.jogadas === 1 ? 'jogada' : 'jogadas'}` : ''}`;
    };

    function novo() {
      clearInterval(relogio); relogio = null; inicio = 0; jogadas = 0; achados = 0; abertas = []; travado = false; fim.hidden = true;
      respondidas = 0; certas = 0; feitas = 0; terminou = null; blocoQ.innerHTML = '';
      const escolhidos = embaralha(todos).slice(0, n);
      cartas = embaralha(escolhidos.flatMap((p, k) => [{ par: k, lado: 0, txt: p.a }, { par: k, lado: 1, txt: p.b }]));
      grade.innerHTML = cartas.map((c, i) => `
        <button type="button" class="mem-carta" data-i="${i}" aria-label="Carta ${i + 1}, virada para baixo">
          <span class="mem-face mem-verso" aria-hidden="true">?</span>
          <span class="mem-face mem-frente${c.lado === 0 ? ' num' : ''}"><small>${esc(titulos[c.lado])}</small>${esc(c.txt)}</span>
        </button>`).join('');
      pinta();
    }

    function vira(btn) {
      const i = +btn.dataset.i, c = cartas[i];
      if (travado || btn.classList.contains('virada')) return;
      if (!inicio) { inicio = Date.now(); relogio = setInterval(pinta, 1000); }
      btn.classList.add('virada'); btn.setAttribute('aria-label', `${titulos[c.lado]}: ${c.txt}`);
      abertas.push(btn);
      if (abertas.length < 2) return;
      jogadas++;
      const [x, y] = abertas.map(b => cartas[+b.dataset.i]);
      if (x.par === y.par && x.lado !== y.lado) {
        abertas.forEach(b => b.classList.add('par')); abertas = []; achados++;
        const chave = cartas.find(c => c.par === x.par && c.lado === 0).txt, qs = questoes[chave] || [];
        qs.forEach((q, k) => pergunta(q, chave, k));
        if (achados === n) termina();
      } else {
        travado = true; abertas.forEach(b => b.classList.add('erro'));
        setTimeout(() => {
          abertas.forEach(b => { b.classList.remove('virada', 'erro'); b.setAttribute('aria-label', 'Carta virada para baixo'); });
          abertas = []; travado = false;
        }, 1100);
      }
      pinta();
    }

    // Questão do par: aparece embaixo do tabuleiro, com layout e comportamento comuns (assets/questao.js)
    function pergunta(q, chave, k) {
      if (!window.Questao) return;
      if (!blocoQ.children.length) blocoQ.insertAdjacentHTML('beforeend', '<h3>Questões dos pares formados</h3>');
      feitas++;
      const id = 'P' + feitas;
      blocoQ.insertAdjacentHTML('beforeend', Questao.html({
        id, tag: `Par: ${esc(chave)}`, stem: `<p>${inline(q.enunciado)}</p>`,
        options: q.alts.map(a => ({ letter: a.l, html: inline(a.t) }))
      }));
      const qEl = blocoQ.lastElementChild;
      Questao.ativa(qEl, { letter: q.correta, why: inline(q.comentario), aoConferir: ok => {
        respondidas++; if (ok) certas++; pinta(); if (terminou) fimTexto();
      } });
      if (!k) qEl.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
    }

    function termina() {
      clearInterval(relogio); relogio = null;
      const s = tempo(), r = recorde(), melhor = !r || jogadas < r.jogadas;
      if (melhor) { const g = guarda.get(chave) || {}; g[n] = { jogadas, tempo: s }; guarda.set(chave, g); }
      terminou = { s, r, melhor }; fimTexto(); pinta();
    }
    function fimTexto() {
      const { s, r, melhor } = terminou, pend = feitas - respondidas;
      fim.hidden = false;
      fim.innerHTML = `🎉 <b>Completo!</b> ${n} ${n === 1 ? 'par' : 'pares'} em <b>${jogadas}</b> ${jogadas === 1 ? 'jogada' : 'jogadas'} e ${mmss(s)}${melhor ? ' — <b>novo recorde</b> nesta rodada.' : `. Melhor: ${r.jogadas} ${r.jogadas === 1 ? 'jogada' : 'jogadas'}.`} (O mínimo possível é ${n}.)${temQ ? ` Questões: <b>${certas}</b> de ${respondidas} certas${pend > 0 ? ` · ${pend} para responder abaixo` : ''}.` : ''}`;
    }

    grade.addEventListener('click', e => { const b = e.target.closest('.mem-carta'); if (b) vira(b); });
    el.querySelector('[data-acao="novo"]').addEventListener('click', novo);
    el.querySelector('select').addEventListener('change', e => { n = +e.target.value; novo(); });
    novo();
    return { novo };
  }

  window.Memoria = { montar, paresDaTabela, questoesDoMarkdown };
})();
