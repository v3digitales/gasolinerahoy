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

(function () {
  var phrases = ['en tu ruta.', 'hoy mismo.', 'sin dar rodeos.', 'al mejor precio.'];
  var rotEl = document.getElementById('grRotate');
  if (rotEl) {
    var pIdx = 0;
    setInterval(function () {
      rotEl.classList.add('is-fading');
      setTimeout(function () {
        pIdx = (pIdx + 1) % phrases.length;
        rotEl.textContent = phrases[pIdx];
        rotEl.classList.remove('is-fading');
      }, 250);
    }, 2600);
  }

  var cntEl = document.getElementById('grStationCount');
  if (cntEl && cntEl.dataset.target) {
    var target = parseInt(cntEl.dataset.target, 10) || 11376;
    var cur = Math.max(0, target - 420);
    var step = Math.ceil((target - cur) / 22);
    var tmr = setInterval(function () {
      cur = Math.min(target, cur + step);
      cntEl.textContent = cur.toLocaleString('es-ES');
      if (cur >= target) clearInterval(tmr);
    }, 28);
  }

  var carsLayer = document.getElementById('grCarsLayer');
  if (carsLayer) {
    var paths = [
      [{ x: 80, y: 160 }, { x: 420, y: 160 }, { x: 420, y: 420 }, { x: 80, y: 420 }],
      [{ x: 240, y: 80 }, { x: 760, y: 80 }, { x: 760, y: 310 }, { x: 240, y: 310 }],
      [{ x: 580, y: 120 }, { x: 1080, y: 120 }, { x: 1080, y: 520 }, { x: 580, y: 520 }],
      [{ x: 140, y: 280 }, { x: 920, y: 280 }, { x: 920, y: 560 }, { x: 140, y: 560 }]
    ];
    var colors = ['#14161B', '#F6B51E', '#334155', '#FFFFFF', '#0F766E', '#14161B'];
    var cars = [];
    for (var i = 0; i < 12; i++) {
      var rect = document.createElementNS('http://www.w3.org/2000/svg', 'rect');
      rect.setAttribute('width', '14');
      rect.setAttribute('height', '8');
      rect.setAttribute('rx', '3');
      rect.setAttribute('fill', colors[i % colors.length]);
      rect.setAttribute('stroke', '#14161B');
      rect.setAttribute('stroke-width', '0.8');
      carsLayer.appendChild(rect);
      cars.push({ el: rect, path: paths[i % paths.length], seg: i % 4, t: (i * 0.23) % 1, speed: 0.0022 + (i % 3) * 0.0008 });
    }
    function tickCars() {
      for (var j = 0; j < cars.length; j++) {
        var c = cars[j];
        c.t += c.speed;
        if (c.t >= 1) { c.t -= 1; c.seg = (c.seg + 1) % c.path.length; }
        var a = c.path[c.seg];
        var b = c.path[(c.seg + 1) % c.path.length];
        var x = a.x + (b.x - a.x) * c.t;
        var y = a.y + (b.y - a.y) * c.t;
        var ang = Math.atan2(b.y - a.y, b.x - a.x) * (180 / Math.PI);
        c.el.setAttribute('transform', 'translate(' + x.toFixed(1) + ',' + y.toFixed(1) + ') rotate(' + ang.toFixed(0) + ')');
      }
      requestAnimationFrame(tickCars);
    }
    requestAnimationFrame(tickCars);
  }

  var mapBg = document.getElementById('grMapBg');
  var tooltip = document.getElementById('grMapTooltip');
  var routeLine = document.getElementById('grRouteLine');
  var flagGroup = document.getElementById('grFlagGroup');
  var flagText = document.getElementById('grFlagText');
  var streets = ['Gran Vía', 'Paseo de la Castellana', 'Av. Diagonal', 'M-30 Sur', 'Av. Constitución'];
  if (mapBg && tooltip) {
    mapBg.addEventListener('mousemove', function (e) {
      tooltip.hidden = false;
      tooltip.style.left = e.clientX + 'px';
      tooltip.style.top = e.clientY + 'px';
      tooltip.textContent = 'Ir a gasolinera en ' + streets[Math.floor((e.clientX + e.clientY) / 170) % streets.length];
    });
    mapBg.addEventListener('mouseleave', function () { tooltip.hidden = true; });
    mapBg.addEventListener('click', function (e) {
      if (!routeLine || !flagGroup || !flagText) return;
      var svg = mapBg.querySelector('svg');
      if (!svg) return;
      var rect = svg.getBoundingClientRect();
      var x = ((e.clientX - rect.left) / rect.width) * 1200;
      var y = ((e.clientY - rect.top) / rect.height) * 700;
      routeLine.setAttribute('x1', '600'); routeLine.setAttribute('y1', '350');
      routeLine.setAttribute('x2', x.toFixed(0)); routeLine.setAttribute('y2', y.toFixed(0));
      routeLine.setAttribute('opacity', '1');
      flagGroup.setAttribute('transform', 'translate(' + x.toFixed(0) + ',' + y.toFixed(0) + ')');
      flagGroup.setAttribute('opacity', '1');
      var activeFuel = document.querySelector('.gr-fuel-card.active');
      var priceStr = activeFuel ? activeFuel.querySelector('.fp').textContent : '1,336 €/L';
      var mins = 2 + (Math.round(Math.abs(x - 600) + Math.abs(y - 350)) % 5);
      flagText.textContent = priceStr + ' · ' + mins + ' min';
    });
  }

  var fuelCards = document.querySelectorAll('.gr-fuel-card');
  var lensPin = document.getElementById('grLensPin');
  var lensChips = document.querySelectorAll('.gr-lens-chip');
  fuelCards.forEach(function (card) {
    card.addEventListener('click', function () {
      fuelCards.forEach(function (c) { c.classList.remove('active'); });
      card.classList.add('active');
      var targetBtn = document.querySelector('.fuel-tabs .fuel-btn[data-fuel="' + card.dataset.fuel + '"]');
      if (targetBtn) targetBtn.click();
      if (lensPin) lensPin.textContent = 'Mejor ' + card.querySelector('.fn').textContent + ' · ' + card.querySelector('.fp').textContent;
    });
  });
  lensChips.forEach(function (chip) {
    chip.addEventListener('click', function () {
      lensChips.forEach(function (c) { c.classList.remove('active'); });
      chip.classList.add('active');
      if (lensPin) lensPin.textContent = chip.dataset.brand + ' · ' + chip.dataset.price + ' €/L';
    });
  });

  var holdBtn = document.getElementById('grHoldBtn');
  var holdFill = document.getElementById('grHoldFill');
  if (holdBtn && holdFill) {
    var holdTimer = null;
    var pct = 0;
    function completeSearch() {
      clearInterval(holdTimer);
      holdFill.style.width = '100%';
      holdBtn.classList.add('filled');
      var input = document.getElementById('search-muni');
      if (input) {
        input.scrollIntoView({ behavior: 'smooth', block: 'center' });
        setTimeout(function () { input.focus(); pct = 0; holdFill.style.width = '0%'; holdBtn.classList.remove('filled'); }, 650);
      }
    }
    function startHold() {
      clearInterval(holdTimer);
      holdTimer = setInterval(function () {
        pct += 14;
        holdFill.style.width = Math.min(100, pct) + '%';
        if (pct >= 100) completeSearch();
      }, 45);
    }
    holdBtn.addEventListener('mousedown', startHold);
    holdBtn.addEventListener('touchstart', startHold, { passive: true });
    holdBtn.addEventListener('click', function () { if (pct < 100) completeSearch(); });
    window.addEventListener('mouseup', function () {
      if (pct > 0 && pct < 100) { clearInterval(holdTimer); pct = 0; holdFill.style.width = '0%'; }
    });
  }

  if (!localStorage.getItem('gh_cookie_consent')) {
    var cb = document.getElementById('ghCookieBanner');
    if (cb) cb.hidden = false;
  }
  window.setGhCookie = function (val) {
    localStorage.setItem('gh_cookie_consent', val);
    var cb = document.getElementById('ghCookieBanner');
    if (cb) cb.hidden = true;
  };
})();
