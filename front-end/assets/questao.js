/*
 * Questão — markup e gabarito comuns a todas as questões do site (Histórias, Simulados, Provas e Jogo da Memória).
 * O visual vem do CSS de questões do index.html (.q, .q-id, .opts, .opt, .letter, .why…).
 *
 *   Questao.html({ id, tag, stem, dica, options, aux, leis, riscar })
 *     stem, dica, aux, leis e options[].html já em HTML; riscar = mostra o botão F de cada alternativa.
 *
 *   Questao.porque({ ok, mine, letter, why, anulada })
 *     → { cls, html } da faixa de gabarito: "Correta." / "Errada. Resposta: X." / "Não respondida. Resposta: X.".
 *
 *   Questao.corrige(elQuestao, mine, { letter, why })
 *     corrige uma questão na hora (sem o botão Conferir): marca correct/wrong, trava as alternativas, mostra why e aux.
 */
(function () {
  function html({ id, tag = '', stem = '', dica = '', options = [], aux = '', leis = '', riscar = true }) {
    return `<div class="q" id="q-${id}" data-id="${id}">
      ${tag ? `<span class="q-tag">${tag}</span>` : ''}
      <div class="q-stem">${/^\s*<p>/.test(stem) ? stem.replace(/^\s*<p>/, `<p><span class="q-id">${id}</span>`) : `<p><span class="q-id">${id}</span></p>${stem}`}</div>
      ${dica ? `<button type="button" class="estudar" aria-expanded="false" title="Mostra a informação de lei que a questão pressupõe">📖 Estudar</button><div class="dica" hidden>${dica}</div>` : ''}
      <div class="opts" role="radiogroup" aria-label="Alternativas da questão ${id}">
        ${options.map(o => `<div class="opt-row"><button type="button" class="opt" role="radio" data-l="${o.letter}"><span class="letter">${o.letter}</span><span class="opt-txt">${o.html}</span></button>${riscar ? `<button type="button" class="riscar" data-l="${o.letter}" aria-pressed="false" title="Marcar a alternativa ${o.letter} como falsa (risca e bloqueia). Clique de novo para desfazer">F</button>` : ''}</div>`).join('')}
      </div>
      <div class="why" hidden></div>
      ${aux ? `<div class="aux" hidden><b>📚 Para complementar:</b> ${aux}</div>` : ''}
      ${leis}
    </div>`;
  }

  function porque({ ok, mine, letter, why = '', anulada = false }) {
    if (anulada) return { cls: 'why ok', html: `<b class="tag">Questão anulada.</b> ${why}` };
    return {
      cls: 'why ' + (ok ? 'ok' : mine ? 'bad' : 'skip'),
      html: `<b class="tag">${ok ? 'Correta.' : mine ? `Errada. Resposta: ${letter}.` : `Não respondida. Resposta: ${letter}.`}</b> ${why}`
    };
  }

  function corrige(el, mine, { letter, why }) {
    const ok = mine === letter;
    el.querySelectorAll('.opt').forEach(b => {
      b.disabled = true; b.setAttribute('aria-checked', b.dataset.l === mine);
      b.className = 'opt' + (b.dataset.l === letter ? ' correct' : b.dataset.l === mine ? ' wrong' : '');
    });
    const w = el.querySelector('.why'), p = porque({ ok, mine, letter, why });
    w.className = p.cls; w.innerHTML = p.html; w.hidden = false;
    const aux = el.querySelector('.aux'); if (aux) aux.hidden = false;
    return ok;
  }

  window.Questao = { html, porque, corrige };
})();
