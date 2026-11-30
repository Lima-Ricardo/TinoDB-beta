// TinoDB · site da beta: menu no celular, copiar código, índice da página e busca.
(function () {
  var toggle = document.querySelector('.menu-toggle');
  var nav = document.querySelector('.mainnav');
  if (toggle && nav) {
    toggle.addEventListener('click', function () {
      var aberto = nav.classList.toggle('open');
      toggle.setAttribute('aria-expanded', aberto ? 'true' : 'false');
    });
  }

  // Índice do manual no celular
  var navbtn = document.querySelector('.navbtn');
  if (navbtn) {
    navbtn.addEventListener('click', function () {
      var lado = navbtn.closest('.sidebar');
      var aberto = lado.classList.toggle('open');
      navbtn.setAttribute('aria-expanded', aberto ? 'true' : 'false');
    });
  }

  // Copiar o código dos blocos
  document.querySelectorAll('.codebox .copy').forEach(function (b) {
    b.addEventListener('click', function () {
      var pre = b.closest('.codebox').querySelector('pre');
      var texto = pre ? pre.innerText : '';
      var rotulo = b.textContent;
      var ok = function () { b.textContent = '✓'; setTimeout(function () { b.textContent = rotulo; }, 1400); };
      if (navigator.clipboard) navigator.clipboard.writeText(texto).then(ok, function () {});
      else {
        var t = document.createElement('textarea'); t.value = texto; document.body.appendChild(t);
        t.select(); try { document.execCommand('copy'); ok(); } catch (e) {} document.body.removeChild(t);
      }
    });
  });

  // Índice "Nesta página": destaca a seção visível
  var links = Array.prototype.slice.call(document.querySelectorAll('.toc a'));
  if (links.length && 'IntersectionObserver' in window) {
    var mapa = {};
    links.forEach(function (a) { mapa[a.getAttribute('href').slice(1)] = a; });
    var obs = new IntersectionObserver(function (entradas) {
      entradas.forEach(function (e) {
        if (e.isIntersecting) {
          links.forEach(function (a) { a.classList.remove('on'); });
          var a = mapa[e.target.id]; if (a) a.classList.add('on');
        }
      });
    }, { rootMargin: '-80px 0px -70% 0px' });
    Object.keys(mapa).forEach(function (id) { var el = document.getElementById(id); if (el) obs.observe(el); });
  }

  // Busca no manual
  var campo = document.getElementById('busca');
  var lista = document.getElementById('resultados');
  if (!campo || !lista || !window.TINO_BUSCA) return;
  var indice = null;
  var sel = -1;
  function norm(s) { return (s || '').normalize('NFD').replace(/[̀-ͯ]/g, '').toLowerCase(); }
  function carregar(cb) {
    if (indice) return cb();
    fetch(window.TINO_BUSCA).then(function (r) { return r.json(); }).then(function (d) {
      indice = d.map(function (p) {
        return { p: p, t: norm(p.t), h: p.h.map(function (h) { return [h[0], h[1], norm(h[1])]; }), x: norm(p.x) };
      });
      cb();
    }).catch(function () {});
  }
  function esc(s) { return s.replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
  function buscar() {
    var q = norm(campo.value.trim());
    if (q.length < 2) { lista.hidden = true; lista.innerHTML = ''; return; }
    var termos = q.split(/\s+/);
    var achados = [];
    indice.forEach(function (it) {
      var pontos = 0, alvo = '';
      termos.forEach(function (t) {
        if (it.t.indexOf(t) >= 0) pontos += 10;
        it.h.forEach(function (h) { if (h[2].indexOf(t) >= 0) { pontos += 5; if (!alvo) alvo = h; } });
        if (it.x.indexOf(t) >= 0) pontos += 1;
      });
      var todos = termos.every(function (t) { return it.t.indexOf(t) >= 0 || it.x.indexOf(t) >= 0 || it.h.some(function (h) { return h[2].indexOf(t) >= 0; }); });
      if (pontos && todos) achados.push({ it: it, pontos: pontos, alvo: alvo });
    });
    achados.sort(function (a, b) { return b.pontos - a.pontos; });
    sel = -1;
    if (!achados.length) { lista.innerHTML = '<li><a>' + esc(window.TINO_SEM || '') + '</a></li>'; lista.hidden = false; return; }
    lista.innerHTML = achados.slice(0, 12).map(function (a) {
      var href = a.it.p.s + '.html' + (a.alvo ? '#' + a.alvo[0] : '');
      var sub = a.it.p.g + (a.alvo ? ' › ' + a.alvo[1] : '');
      return '<li><a href="' + href + '">' + esc(a.it.p.t) + '<small>' + esc(sub) + '</small></a></li>';
    }).join('');
    lista.hidden = false;
  }
  campo.addEventListener('focus', function () { carregar(buscar); });
  campo.addEventListener('input', function () { carregar(buscar); });
  campo.addEventListener('keydown', function (e) {
    var itens = lista.querySelectorAll('a[href]');
    if (!itens.length) return;
    if (e.key === 'ArrowDown' || e.key === 'ArrowUp') {
      e.preventDefault();
      sel = (sel + (e.key === 'ArrowDown' ? 1 : -1) + itens.length) % itens.length;
      itens.forEach(function (a, i) { a.classList.toggle('sel', i === sel); });
    } else if (e.key === 'Enter') {
      var alvo = itens[sel >= 0 ? sel : 0]; if (alvo) location.href = alvo.getAttribute('href');
    } else if (e.key === 'Escape') { lista.hidden = true; campo.blur(); }
  });
  document.addEventListener('click', function (e) { if (!e.target.closest('.search')) lista.hidden = true; });
  document.addEventListener('keydown', function (e) {
    if ((e.ctrlKey || e.metaKey) && e.key.toLowerCase() === 'k') { e.preventDefault(); campo.focus(); }
  });
})();
