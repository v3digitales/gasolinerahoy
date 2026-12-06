(function () {
  var fuelKey = 'g95';
  var litros = 50;
  var only24h = false;

  var fuelBtns = document.querySelectorAll('.fuel-btn');
  var filter24Btn = document.getElementById('filter-24h');
  var litrosInput = document.getElementById('calc-litros');
  var searchInput = document.getElementById('search-muni');
  var searchBox = document.getElementById('search-results-box');
  var nearMeBtn = document.getElementById('btn-near-me');
  var nearMeStatus = document.getElementById('near-me-status');

  var isIOS = /iPad|iPhone|iPod/.test(navigator.userAgent) ||
    (navigator.platform === 'MacIntel' && navigator.maxTouchPoints > 1);
  if (isIOS) {
    var mapLinks = document.querySelectorAll('a.btn-maps[data-apple-href]');
    for (var mIdx = 0; mIdx < mapLinks.length; mIdx++) {
      var appleHref = mapLinks[mIdx].getAttribute('data-apple-href');
      if (appleHref) mapLinks[mIdx].setAttribute('href', appleHref);
    }
    document.addEventListener('click', function (ev) {
      var link = ev.target && ev.target.closest ? ev.target.closest('a.btn-maps[data-apple-href]') : null;
      if (link) {
        var ah = link.getAttribute('data-apple-href');
        if (ah) link.setAttribute('href', ah);
      }
    });
  }

  function fmt(v) {
    return Number(v).toFixed(3).replace('.', ',');
  }
  function fmtEur(v) {
    return Number(v).toFixed(2).replace('.', ',') + ' €';
  }

  function actualizarResumenLocal() {
    var block = document.getElementById('local-summary-block');
    if (!block) return;
    var statsRaw = block.getAttribute('data-stats');
    if (!statsRaw) return;
    try {
      var stats = JSON.parse(statsRaw);
      var f = stats[fuelKey] || stats.g95;
      if (!f) return;
      var litrosEls = document.querySelectorAll('.js-litros-txt');
      for (var i = 0; i < litrosEls.length; i++) litrosEls[i].textContent = String(litros);

      var compVal = document.getElementById('local-comp-val');
      var compDet = document.getElementById('local-comp-detail');
      if (compVal && f.avg > 0 && f.nac > 0) {
        var diffAvg = f.avg - f.nac;
        var pct = (diffAvg / f.nac) * 100;
        var sign = diffAvg > 0 ? '+' : '';
        compVal.textContent = sign + fmt(diffAvg) + ' €/L';
        compVal.style.color = diffAvg <= 0 ? 'var(--cheap)' : 'var(--high)';
        if (compDet) {
          var relTxt = diffAvg <= 0 ? 'más barata' : 'más cara';
          compDet.textContent = 'Media local (' + fmt(f.avg) + ' €/L) frente a la media nacional (' + fmt(f.nac) + ' €/L): un ' + Math.abs(pct).toFixed(1).replace('.', ',') + '% ' + relTxt + '.';
        }
      }

      var saveVal = document.getElementById('local-save-val');
      var saveDet = document.getElementById('local-save-detail');
      if (saveVal && f.min > 0 && f.nac > 0) {
        var saveNac = (f.nac - f.min) * litros;
        var saveSpread = (f.max - f.min) * litros;
        if (saveNac >= 0) {
          saveVal.textContent = fmtEur(saveNac);
          saveVal.style.color = 'var(--cheap)';
          if (saveDet) {
            saveDet.textContent = 'En la estación más económica (' + fmt(f.min) + ' €/L) ahorras ' + fmtEur(saveNac) + ' vs la media nacional y hasta ' + fmtEur(saveSpread) + ' frente a la más cara local (' + fmt(f.max) + ' €/L).';
          }
        } else {
          saveVal.textContent = '+' + fmtEur(Math.abs(saveNac));
          saveVal.style.color = 'var(--mid)';
          if (saveDet) {
            saveDet.textContent = 'La más barata (' + fmt(f.min) + ' €/L) está ' + fmtEur(Math.abs(saveNac)) + ' sobre la media nacional, pero ahorras ' + fmtEur(saveSpread) + ' frente a la más cara local (' + fmt(f.max) + ' €/L).';
          }
        }
      }
    } catch (e) {}
  }

  function actualizarTarjetas() {
    var cards = document.querySelectorAll('.station-card');
    if (!cards.length) return;
    var container = cards[0].parentElement;
    var arr = Array.prototype.slice.call(cards);

    var mediaEl = document.getElementById('media-ref');
    var mediaRef = mediaEl ? parseFloat(mediaEl.dataset[fuelKey] || '0') : 0;
    var visibleCount = 0;

    arr.forEach(function (card) {
      var p = parseFloat(card.dataset[fuelKey] || '0');
      var is24 = card.dataset['24h'] === '1';
      var priceEl = card.querySelector('.price-val');
      var diffEl = card.querySelector('.diff-badge');
      if (p > 0 && (!only24h || is24)) {
        card.style.display = '';
        visibleCount++;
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

    var emptyMsg = document.getElementById('no-24h-msg');
    if (emptyMsg) {
      emptyMsg.hidden = visibleCount > 0;
    }

    var mediaValEl = document.getElementById('kpi-media-val');
    if (mediaValEl && mediaRef > 0) mediaValEl.textContent = fmt(mediaRef) + ' €/L';

    actualizarResumenLocal();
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

  if (filter24Btn) {
    filter24Btn.addEventListener('click', function () {
      only24h = !only24h;
      filter24Btn.classList.toggle('active', only24h);
      filter24Btn.setAttribute('aria-pressed', only24h ? 'true' : 'false');
      actualizarTarjetas();
    });
  }

  if (litrosInput) {
    litrosInput.addEventListener('input', function () {
      var v = parseFloat(litrosInput.value || '50');
      litros = isNaN(v) ? 50 : Math.max(1, Math.min(200, v));
      actualizarTarjetas();
    });
  }

  var indiceMunis = null;
  var indiceProvs = null;

  function haversineKm(lat1, lon1, lat2, lon2) {
    var R = 6371;
    var dLat = (lat2 - lat1) * Math.PI / 180;
    var dLon = (lon2 - lon1) * Math.PI / 180;
    var a = Math.sin(dLat / 2) * Math.sin(dLat / 2) +
      Math.cos(lat1 * Math.PI / 180) * Math.cos(lat2 * Math.PI / 180) *
      Math.sin(dLon / 2) * Math.sin(dLon / 2);
    return R * 2 * Math.atan2(Math.sqrt(a), Math.sqrt(1 - a));
  }

  function loadIndices() {
    var p1 = indiceMunis ? Promise.resolve(indiceMunis) : fetch('data/indice_municipios.json')
      .then(function (r) { return r.json(); })
      .then(function (data) { indiceMunis = data; return data; });
    var p2 = indiceProvs ? Promise.resolve(indiceProvs) : fetch('data/indice_provincias.json')
      .then(function (r) { return r.json(); })
      .then(function (data) { indiceProvs = data; return data; })
      .catch(function () { return []; });
    return Promise.all([p1, p2]);
  }

  if (searchInput && searchBox) {
    loadIndices()
      .then(function () { renderSearch(); })
      .catch(function () {});

    function renderSearch() {
      if (!indiceMunis) return;
      var q = (searchInput.value || '').toLowerCase().trim();
      var matches = [];
      for (var i = 0; i < indiceMunis.length; i++) {
        var m = indiceMunis[i];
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

  if (nearMeBtn) {
    nearMeBtn.addEventListener('click', function () {
      if (!navigator.geolocation) {
        if (nearMeStatus) {
          nearMeStatus.hidden = false;
          nearMeStatus.textContent = 'Tu navegador no permite geolocalización. Busca tu municipio o provincia arriba.';
        }
        return;
      }
      nearMeBtn.disabled = true;
      if (nearMeStatus) {
        nearMeStatus.hidden = false;
        nearMeStatus.textContent = 'Detectando tu ubicación para encontrar las gasolineras más baratas...';
      }
      navigator.geolocation.getCurrentPosition(
        function (pos) {
          var uLat = pos.coords.latitude;
          var uLon = pos.coords.longitude;
          loadIndices().then(function (res) {
            var munis = res[0] || [];
            var provs = res[1] || [];
            var bestM = null;
            var bestMDist = Infinity;
            for (var i = 0; i < munis.length; i++) {
              var m = munis[i];
              if (typeof m.lat === 'number' && typeof m.lon === 'number') {
                var d = haversineKm(uLat, uLon, m.lat, m.lon);
                if (d < bestMDist) { bestMDist = d; bestM = m; }
              }
            }
            var bestP = null;
            var bestPDist = Infinity;
            for (var j = 0; j < provs.length; j++) {
              var p = provs[j];
              if (typeof p.lat === 'number' && typeof p.lon === 'number') {
                var dp = haversineKm(uLat, uLon, p.lat, p.lon);
                if (dp < bestPDist) { bestPDist = dp; bestP = p; }
              }
            }
            if (bestM && bestMDist <= 25) {
              if (nearMeStatus) nearMeStatus.textContent = 'Localidad detectada: ' + bestM.n + ' (' + bestM.p + '). Abriendo ranking...';
              window.location.href = 'municipio/' + bestM.s + '.html';
            } else if (bestP) {
              if (nearMeStatus) nearMeStatus.textContent = 'Provincia detectada: ' + bestP.n + '. Abriendo ranking provincial...';
              window.location.href = 'provincia/' + bestP.s + '.html';
            } else if (bestM) {
              window.location.href = 'municipio/' + bestM.s + '.html';
            } else {
              nearMeBtn.disabled = false;
              if (nearMeStatus) nearMeStatus.textContent = 'No se pudo localizar un municipio cercano. Usa el buscador manual.';
            }
          }).catch(function () {
            nearMeBtn.disabled = false;
            if (nearMeStatus) nearMeStatus.textContent = 'Error cargando el índice de municipios. Inténtalo de nuevo.';
          });
        },
        function (err) {
          nearMeBtn.disabled = false;
          if (nearMeStatus) {
            nearMeStatus.hidden = false;
            nearMeStatus.textContent = err && err.code === 1
              ? 'Permiso de ubicación denegado. Puedes buscar tu municipio o código postal manualmente.'
              : 'No pudimos obtener tu ubicación en este momento. Usa el buscador manual.';
          }
        },
        { enableHighAccuracy: false, timeout: 10000, maximumAge: 300000 }
      );
    });
  }

  var contactForm = document.getElementById('ghContactForm');
  if (contactForm) {
    contactForm.addEventListener('submit', function (e) {
      e.preventDefault();
      var nombre = (document.getElementById('c-nombre').value || '').trim();
      var email = (document.getElementById('c-email').value || '').trim();
      var asunto = (document.getElementById('c-asunto').value || 'Consulta GasolineraHoy').trim();
      var mensaje = (document.getElementById('c-mensaje').value || '').trim();
      var fb = document.getElementById('c-feedback');
      var body = 'Nombre: ' + nombre + '\nCorreo: ' + email + '\n\n' + mensaje;
      var mailto = 'mailto:contacto@gasolinashoy.com?subject=' + encodeURIComponent('[GasolineraHoy] ' + asunto) + '&body=' + encodeURIComponent(body);
      window.location.href = mailto;
      if (fb) {
        fb.hidden = false;
        fb.textContent = 'Se ha abierto tu cliente de correo para enviar la consulta a contacto@gasolinashoy.com. Si no se abrió, escríbenos directamente a esa dirección.';
      }
      contactForm.reset();
    });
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
    var st = document.getElementById('cookie-consent-status');
    if (st) st.textContent = val === 'accepted' ? 'Cookies publicitarias y analíticas aceptadas.' : 'Solo cookies técnicas esenciales activas.';
  };
  window.openGhCookieBanner = function () {
    var cb = document.getElementById('ghCookieBanner');
    if (cb) cb.hidden = false;
  };
  var consentStatusEl = document.getElementById('cookie-consent-status');
  if (consentStatusEl) {
    var curConsent = localStorage.getItem('gh_cookie_consent');
    consentStatusEl.textContent = curConsent === 'accepted'
      ? 'Estado actual: cookies publicitarias y analíticas aceptadas.'
      : curConsent === 'rejected'
        ? 'Estado actual: solo cookies técnicas esenciales.'
        : 'Estado actual: pendiente de selección.';
  }
})();
