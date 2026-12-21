/* Pesquisa no site e pontos do mapa dos ataques. Nada é enviado para fora: a pesquisa corre no navegador. */
(function () {
  var d = document;
  d.querySelectorAll('.mapa svg [data-filtro]').forEach(function (p) {
    p.addEventListener('click', function () { d.querySelector('.ataques-lista').scrollIntoView({ behavior: 'smooth' }); });
  });
  var f = d.querySelector('.pesquisa');
  if (!f) return;
  var q = f.querySelector('input'), lista = d.querySelector('.pesquisa-lista'), estado = d.querySelector('.pesquisa-estado'), dados = null;
  function n(s) { return s.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, ''); }
  function el(tag, txt, cls) { var e = d.createElement(tag); e.textContent = txt; if (cls) e.className = cls; return e; }
  function procurar() {
    var t = n(q.value).split(/\s+/).filter(function (x) { return x.length > 1; });
    lista.textContent = '';
    if (!dados || !t.length) { estado.textContent = ''; return; }
    var r = [];
    dados.forEach(function (i, k) {
      var pontos = 0;
      if (t.every(function (x) { var a = i.n.indexOf(x) > -1, b = i.m.indexOf(x) > -1; pontos += a ? 3 : b ? 1 : 0; return a || b; })) r.push([pontos, k, i]);
    });
    r.sort(function (a, b) { return b[0] - a[0] || a[1] - b[1]; });
    estado.textContent = !r.length ? 'Sem resultados. Experimente outra palavra ou só parte do nome.' : r.length === 1 ? '1 resultado' : r.length + ' resultados' + (r.length > 40 ? ', a mostrar os 40 primeiros' : '');
    r.slice(0, 40).forEach(function (x) {
      var li = el('li', ''), a = el('a', x[2].t);
      a.href = f.dataset.raiz + x[2].u;
      li.append(a, el('p', x[2].r), el('small', x[2].k + ' · ' + x[2].d));
      lista.append(li);
    });
  }
  f.addEventListener('submit', function (e) { e.preventDefault(); history.replaceState(null, '', '?q=' + encodeURIComponent(q.value)); procurar(); });
  q.addEventListener('input', procurar);
  q.value = new URLSearchParams(location.search).get('q') || '';
  estado.textContent = 'A carregar…';
  fetch(f.dataset.indice).then(function (r) { if (!r.ok) throw 0; return r.json(); }).then(function (j) {
    dados = j.map(function (i) { i.n = n(i.t); i.m = n(i.r + ' ' + i.k + ' ' + (i.c || '')); return i; });
    procurar();
  }).catch(function () { estado.textContent = 'Não foi possível carregar a pesquisa. Actualize a página e tente de novo.'; });
})();
