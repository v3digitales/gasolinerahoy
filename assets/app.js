(function () {
  var fuelKey = 'g95';
  var litros = 50;

  var fuelBtns = document.querySelectorAll('.fuel-btn');
  var litrosInput = document.getElementById('calc-litros');
  var searchInput = document.getElementById('search-muni');
  var searchBox = document.getElementById('search-results-box');

  function fmt(v) {
    return Number(v).toFixed(3).replace('.', ',');
  }
  function fmtEur(v) {
    return Number(v).toFixed(2).replace('.', ',') + ' €';
  }

  function actualizarTarjetas() {
    var cards = document.querySelectorAll('.station-card');
    if (!cards.length) return;
    var container = cards[0].parentElement;
    var arr = Array.prototype.slice.call(cards);

    var mediaEl = document.getElementById('media-ref');
    var mediaRef = mediaEl ? parseFloat(mediaEl.dataset[fuelKey] || '0') : 0;

    arr.forEach(function (card) {
      var p = parseFloat(card.dataset[fuelKey] || '0');
      var priceEl = card.querySelector('.price-val');
      var diffEl = card.querySelector('.diff-badge');
      if (p > 0) {
        card.style.display = '';
        if (priceEl) priceEl.textContent = fmt(p) + ' €/L';
        if (diffEl && mediaRef > 0) {
          var diff = p - mediaRef;
          var ahorro = Math.abs(diff) * litros;
          if (diff <= -0.01) {
            diffEl.className = 'badge badge-cheap diff-badge';
            diffEl.textContent = fmt(diff) + ' €/L · Ahorras ' + fmtEur(ahorro);
          } else if (diff <= 0.03) {
            diffEl.className = 'badge badge-mid diff-badge';
            diffEl.textContent = (diff >= 0 ? '+' : '') + fmt(diff) + ' €/L vs media';
          } else {
            diffEl.className = 'badge badge-high diff-badge';
            diffEl.textContent = '+' + fmt(diff) + ' €/L (+' + fmtEur(ahorro) + ')';
          }
        }
      } else {
        card.style.display = 'none';
      }
    });

    arr.sort(function (a, b) {
      var pa = parseFloat(a.dataset[fuelKey] || '99');
      var pb = parseFloat(b.dataset[fuelKey] || '99');
      return (pa || 99) - (pb || 99);
    });
    arr.forEach(function (c) { container.appendChild(c); });

    var mediaValEl = document.getElementById('kpi-media-val');
    if (mediaValEl && mediaRef > 0) mediaValEl.textContent = fmt(mediaRef) + ' €/L';
  }

  fuelBtns.forEach(function (btn) {
    btn.addEventListener('click', function () {
      fuelBtns.forEach(function (b) { b.classList.remove('active'); });
      btn.classList.add('active');
      fuelKey = btn.dataset.fuel || 'g95';
      actualizarTarjetas();
      if (window._renderSearch) window._renderSearch();
    });
  });

  if (litrosInput) {
    litrosInput.addEventListener('input', function () {
      var v = parseFloat(litrosInput.value || '50');
      litros = isNaN(v) ? 50 : Math.max(1, Math.min(200, v));
      actualizarTarjetas();
    });
  }

  if (searchInput && searchBox) {
    var indice = null;
    fetch('data/indice_municipios.json')
      .then(function (r) { return r.json(); })
      .then(function (data) { indice = data; renderSearch(); })
      .catch(function () {});

    function renderSearch() {
      if (!indice) return;
      var q = (searchInput.value || '').toLowerCase().trim();
      var matches = [];
      for (var i = 0; i < indice.length; i++) {
        var m = indice[i];
        if (!q || m.n.toLowerCase().indexOf(q) !== -1 || m.p.toLowerCase().indexOf(q) !== -1 || m.cp.indexOf(q) !== -1) {
          if (m[fuelKey] > 0) matches.push(m);
        }
      }
      matches.sort(function (a, b) { return (a[fuelKey] || 99) - (b[fuelKey] || 99); });
      var top = matches.slice(0, 18);
      if (!top.length) {
        searchBox.innerHTML = '<div style="color:var(--muted);">No se encontraron municipios con ese criterio.</div>';
        return;
      }
      searchBox.innerHTML = top.map(function (m) {
        return '<a class="muni-link" href="municipio/' + m.s + '.html">' +
          '<span><strong>' + m.n + '</strong> <span style="color:var(--muted);font-size:0.8rem;">(' + m.p + ')</span></span>' +
          '<span class="mono" style="color:var(--cheap);font-weight:700;">' + fmt(m[fuelKey]) + ' €/L</span></a>';
      }).join('');
    }
    window._renderSearch = renderSearch;
    searchInput.addEventListener('input', renderSearch);
  }

  actualizarTarjetas();
})();
