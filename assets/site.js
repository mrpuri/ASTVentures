/* AST Ventures — site behaviour */
(function () {
  'use strict';

  // sticky header shadow
  var header = document.querySelector('.header');
  function onScroll() {
    if (!header) return;
    header.classList.toggle('scrolled', window.scrollY > 8);
  }
  onScroll();
  window.addEventListener('scroll', onScroll, { passive: true });

  // mobile nav
  var burger = document.querySelector('.burger');
  var mnav = document.querySelector('.mobile-nav');
  if (burger && mnav) {
    burger.addEventListener('click', function () {
      var open = mnav.classList.toggle('open');
      burger.setAttribute('aria-expanded', open ? 'true' : 'false');
    });
    mnav.addEventListener('click', function (e) {
      if (e.target.tagName === 'A') mnav.classList.remove('open');
    });
  }

  // photo placeholders — a photo fades in only once it has actually loaded, and
  // an <img> whose file isn't there yet is dropped, leaving the initials disc /
  // captioned tile underneath. Add the real file at the src path and it appears.
  // (Without JS the images simply show as normal — see .js rules in styles.css.)
  document.documentElement.classList.add('js');
  document.querySelectorAll('.person-photo img, .shot-img img, .video-thumb img, .wb-qr-img img').forEach(function (img) {
    function fail() {
      // video thumbs carry a smaller YouTube size to fall back to before giving up
      var alt = img.getAttribute('data-fallback');
      if (alt) { img.removeAttribute('data-fallback'); img.src = alt; return; }
      if (img.parentNode) img.parentNode.removeChild(img);
    }
    function ok() {
      // YouTube answers a missing maxres thumbnail with a tiny grey placeholder
      // rather than a 404, so treat an implausibly small image as a miss too
      if (img.getAttribute('data-fallback') && img.naturalWidth < 200) { fail(); return; }
      img.classList.add('is-loaded');
    }
    img.addEventListener('load', ok);
    img.addEventListener('error', fail);
    if (img.complete) { img.naturalWidth > 0 ? ok() : fail(); }
  });

  // videos load only on click — nothing is requested from YouTube before that
  document.querySelectorAll('.video').forEach(function (card) {
    var btn = card.querySelector('.video-thumb');
    if (!btn || !card.dataset.yt) return;
    btn.addEventListener('click', function () {
      var frame = document.createElement('iframe');
      frame.className = 'video-frame';
      frame.src = 'https://www.youtube-nocookie.com/embed/' + card.dataset.yt + '?autoplay=1&rel=0';
      frame.title = btn.getAttribute('aria-label') || 'Video';
      frame.allow = 'accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture';
      frame.allowFullscreen = true;
      btn.replaceWith(frame);
    });
  });

  // reveal on scroll
  var items = document.querySelectorAll('.reveal');
  if ('IntersectionObserver' in window && items.length) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (en.isIntersecting) {
          en.target.classList.add('in');
          io.unobserve(en.target);
        }
      });
    }, { threshold: 0.12, rootMargin: '0px 0px -40px 0px' });
    items.forEach(function (el, i) {
      el.style.transitionDelay = Math.min(i % 4, 3) * 70 + 'ms';
      io.observe(el);
    });
  } else {
    items.forEach(function (el) { el.classList.add('in'); });
  }

  // count-up for stat numbers
  var stats = document.querySelectorAll('[data-count]');
  if ('IntersectionObserver' in window && stats.length) {
    var so = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (!en.isIntersecting) return;
        var el = en.target;
        so.unobserve(el);
        var target = parseFloat(el.getAttribute('data-count'));
        var suffix = el.getAttribute('data-suffix') || '';
        var dec = (String(target).split('.')[1] || '').length;
        var start = null, dur = 1300;
        function tick(ts) {
          if (!start) start = ts;
          var p = Math.min((ts - start) / dur, 1);
          var eased = 1 - Math.pow(1 - p, 3);
          el.textContent = (target * eased).toFixed(dec).replace(/\B(?=(\d{3})+(?!\d))/g, ',') + suffix;
          if (p < 1) requestAnimationFrame(tick);
        }
        requestAnimationFrame(tick);
      });
    }, { threshold: 0.4 });
    stats.forEach(function (el) { so.observe(el); });
  }

  // enquiry forms (schools, colleges, universities, programs, Intellistudio, GCC, contact)
  // → each to its own tab of the Webinar-responses sheet; data-enquiry names the form
  document.querySelectorAll('form[data-enquiry]').forEach(function (form) {
    // honeypot: hidden from people, filled in by bots; the sheet script drops those
    var hp = document.createElement('div');
    hp.className = 'hp'; hp.setAttribute('aria-hidden', 'true');
    hp.innerHTML = '<input name="website" tabindex="-1" autocomplete="off">';
    form.insertBefore(hp, form.firstChild);
    var box = form.querySelector('.form-success') ||
              (form.parentElement && form.parentElement.querySelector('.form-success'));
    var err = document.createElement('p');
    err.className = 'form-err'; err.setAttribute('role', 'alert'); err.hidden = true;
    var btn = form.querySelector('button[type=submit]');
    form.insertBefore(err, btn);

    form.addEventListener('submit', function (e) {
      e.preventDefault();
      err.hidden = true;
      if (!form.checkValidity()) { form.reportValidity(); return; }
      var fields = { form: form.dataset.enquiry };
      new FormData(form).forEach(function (v, k) { fields[k] = v; });
      // older script versions only read name / phone / interest — keep the lead either way
      fields.interest = 'Enquiry: ' + form.dataset.enquiry;
      btn.disabled = true;
      sendToSheet(fields).then(function () {
        btn.disabled = false;
        if (box) {
          box.classList.add('show');
          box.textContent = 'Thanks — your enquiry has been received. The AST team will get back to you within two working days.';
          box.scrollIntoView({ behavior: 'smooth', block: 'center' });
        }
        form.reset();
      }, function () {
        btn.disabled = false;
        err.textContent = 'Could not send — please check your connection and try again, or call +91 97116 68999.';
        err.hidden = false;
      });
    });
  });

  // mark current nav item — and its dropdown group, if it lives in one
  var here = location.pathname.split('/').pop() || 'index.html';
  document.querySelectorAll('.nav a, .mobile-nav a').forEach(function (a) {
    if (a.getAttribute('href') !== here) return;
    a.classList.add('active');
    var group = a.closest('.nav-group');
    if (group) group.querySelector('.nav-trigger').classList.add('active');
  });

  // nav dropdowns — CSS opens them on hover/focus; this adds click/tap and Esc
  document.querySelectorAll('.nav-group').forEach(function (group) {
    var trigger = group.querySelector('.nav-trigger');
    function set(open) {
      group.classList.toggle('open', open);
      trigger.setAttribute('aria-expanded', open ? 'true' : 'false');
    }
    trigger.addEventListener('click', function (e) {
      e.stopPropagation();
      set(!group.classList.contains('open'));
    });
    group.addEventListener('keydown', function (e) {
      if (e.key === 'Escape') { set(false); trigger.focus(); }
    });
    document.addEventListener('click', function (e) {
      if (!group.contains(e.target)) set(false);
    });
  });

  // storage can be blocked (private mode, strict settings) — never let that break the page
  function store(key, val) {
    try { if (val === undefined) return localStorage.getItem(key); localStorage.setItem(key, val); }
    catch (e) { return null; }
  }

  // ad attribution — keep the first utm_source / utm_campaign a visitor arrived with,
  // so a lead from the Instagram ad is still credited if they browse before submitting
  var utm = {};
  (function () {
    var q = new URLSearchParams(location.search);
    if (q.get('utm_source')) {
      utm = { source: q.get('utm_source'), campaign: q.get('utm_campaign') || '' };
      if (!store('ast-utm')) store('ast-utm', JSON.stringify(utm));
    }
    try { utm = JSON.parse(store('ast-utm')) || utm; } catch (e) {}
  })();

  // Every form posts to the Apps Script web app named on <body data-sheet> (SHEET_URL in
  // build_site.py). no-cors means the reply can't be read, so a request that goes out counts as
  // success and only a network failure rejects. With no URL set it resolves straight away.
  var SHEET = document.body.getAttribute('data-sheet') || '';
  function sendToSheet(fields) {
    if (!SHEET) return Promise.resolve();
    var body = new URLSearchParams();
    Object.keys(fields).forEach(function (k) { body.append(k, fields[k]); });
    body.append('page', location.pathname.split('/').pop() || 'index.html');
    body.append('utm_source', utm.source || '');
    body.append('utm_campaign', utm.campaign || '');
    return fetch(SHEET, { method: 'POST', mode: 'no-cors', body: body });
  }

  // ---------- lead popup (home page) ----------
  var pop = document.getElementById('lead-pop');
  if (pop) {
    var KEY = 'ast-lead-pop', WEEK = 7 * 864e5;
    var state = store(KEY);   // 'done' | dismissal timestamp
    var eligible = state !== 'done' && !(state && Date.now() - Number(state) < WEEK);
    var form = pop.querySelector('form'), err = pop.querySelector('.lead-pop-err');
    var lastFocus = null, shown = false;

    function open() {
      if (shown || !eligible) return;
      shown = true;
      lastFocus = document.activeElement;
      pop.hidden = false;
      document.documentElement.classList.add('pop-open');
      requestAnimationFrame(function () { pop.classList.add('is-open'); });
      setTimeout(function () { pop.querySelector('input').focus(); }, 60);
    }
    function close(remember) {
      pop.classList.remove('is-open');
      document.documentElement.classList.remove('pop-open');
      setTimeout(function () { pop.hidden = true; }, 250);
      if (remember) store(KEY, String(Date.now()));
      if (lastFocus && lastFocus.focus) lastFocus.focus();
    }
    pop.querySelectorAll('[data-close]').forEach(function (el) {
      el.addEventListener('click', function () { close(true); });
    });
    pop.addEventListener('keydown', function (e) {
      if (e.key === 'Escape') { close(true); return; }
      if (e.key !== 'Tab') return;   // keep focus inside the dialog
      var f = [].filter.call(pop.querySelectorAll('a[href],button,input,select'),
        function (el) { return el.offsetParent !== null; });
      if (!f.length) return;
      if (e.shiftKey && document.activeElement === f[0]) { e.preventDefault(); f[f.length - 1].focus(); }
      else if (!e.shiftKey && document.activeElement === f[f.length - 1]) { e.preventDefault(); f[0].focus(); }
    });

    // trigger: 12 seconds in, or half-way down the page — whichever comes first
    if (eligible) {
      setTimeout(open, 12000);
      window.addEventListener('scroll', function onS() {
        var h = document.documentElement.scrollHeight - innerHeight;
        if (h > 0 && scrollY / h > 0.5) { window.removeEventListener('scroll', onS); open(); }
      }, { passive: true });
    }

    form.addEventListener('submit', function (e) {
      e.preventDefault();
      err.hidden = true;
      var name = form.querySelector('#lp-name').value.trim(),
          phone = form.querySelector('#lp-phone').value.trim(),
          interest = form.querySelector('#lp-interest').value;
      var msg = !name ? 'Please enter your name.'
        : !/^(\+?91[\s-]?)?[6-9]\d{4}[\s-]?\d{5}$/.test(phone) ? 'Please enter a valid 10-digit mobile number.'
        : !interest ? 'Please choose a course.' : '';
      if (msg) { err.textContent = msg; err.hidden = false; return; }

      var d = pop.dataset;
      if (SHEET) {
        // → "Leads" tab
        var btn = form.querySelector('button[type=submit]');
        btn.disabled = true;
        sendToSheet({ name: name, phone: phone, interest: interest,
                      website: form.querySelector('#lp-website').value })   // honeypot
          .then(done, function () {
            btn.disabled = false;
            err.textContent = 'Could not send — please check your connection and try again.';
            err.hidden = false;
          });
      } else {
        // no sheet configured: hand the enquiry over on WhatsApp instead
        var text = 'Hi AST, I would like to know about your AI courses.\nName: ' + name +
                   '\nMobile: ' + phone + '\nInterested in: ' + interest;
        window.open('https://wa.me/' + d.wa + '?text=' + encodeURIComponent(text), '_blank', 'noopener');
        done();
      }
    });
    function done() {
      store(KEY, 'done');
      form.hidden = true;
      pop.querySelector('.lead-pop-link').hidden = true;
      pop.querySelector('.lead-pop-sub').hidden = true;
      pop.querySelector('.lead-pop-done').hidden = false;
    }
  }

  // ---------- webinar: one-tap UPI button — the QR's own UPI link, with the amount added ----------
  var pay = document.getElementById('webinar-pay');
  if (pay && pay.dataset.upiUri) {
    var ub = pay.querySelector('.wb-upi-btn');
    ub.href = pay.dataset.upiUri + '&am=' + encodeURIComponent(pay.dataset.amount) +
              '&tn=' + encodeURIComponent('Agentic & Generative AI webinar');
    ub.hidden = false;
  }

  // ---------- webinar: agent "terminal" — each step is a real Track A class ----------
  var term = document.querySelector('[data-term]');
  if (term) {
    var STEPS = [
      ['/ask', [['user: when is my DBMS exam, and what should I revise?'], ['planning… this needs 2 tools', 'dim'], ['◆ breaks the question into steps', 'ok']]],
      ['/retrieve', [['searching syllabus PDFs in ChromaDB…'], ['3 chunks found · Unit 3 (normalisation), Unit 4 (transactions)', 'dim'], ['◆ RAG over your own notes · week 2', 'ok']]],
      ['/tool', [['calling MCP server: class-timetable…'], ['DBMS · Fri 18 Dec · 10:00 AM · Room 204', 'dim'], ['◆ agents that use tools · week 3', 'ok']]],
      ['/answer', [['DBMS is on 18 Dec at 10 AM. Revise Unit 3 and 4 —'], ['sources: syllabus p.12, p.19 · timetable', 'dim'], ['◆ cited answers, no guessing', 'ok']]],
      ['/approve', [['send a revision reminder to WhatsApp? [y/n]'], ['waiting for a human…', 'dim'], ['◆ human-in-the-loop · week 3', 'ok']]],
      ['/deploy', [['building Docker image… pushing… live ✓'], ['public URL ready · FastAPI + Docker', 'dim'], ['◆ deployed with a public URL · week 4', 'ok']]]
    ];
    var cmd = term.querySelector('[data-term-cmd]'), outBox = term.querySelector('[data-term-out]');
    var keys = term.querySelectorAll('[data-step]'), cur = 0, auto = null;
    function show(i) {
      cur = i;
      cmd.textContent = STEPS[i][0];
      outBox.innerHTML = '';
      STEPS[i][1].forEach(function (l, n) {
        var p = document.createElement('p');
        p.className = 'term-line' + (l[1] ? ' ' + l[1] : '');
        p.style.animationDelay = (n * 0.28) + 's';
        p.textContent = l[0];
        outBox.appendChild(p);
      });
      keys.forEach(function (k) { k.classList.toggle('on', +k.dataset.step === i); });
    }
    keys.forEach(function (k) {
      k.addEventListener('click', function () { clearInterval(auto); show(+k.dataset.step); });
    });
    show(0);
    if (!matchMedia('(prefers-reduced-motion: reduce)').matches)
      auto = setInterval(function () { show((cur + 1) % STEPS.length); }, 3800);
  }

  // ---------- webinar: track tabs (arrow keys move between them) ----------
  document.querySelectorAll('[data-tabs]').forEach(function (box) {
    var tabs = [].slice.call(box.querySelectorAll('[role=tab]'));
    function select(t) {
      tabs.forEach(function (x) {
        var on = x === t;
        x.setAttribute('aria-selected', on); x.tabIndex = on ? 0 : -1;
        document.getElementById(x.getAttribute('aria-controls')).hidden = !on;
      });
    }
    tabs.forEach(function (t, i) {
      t.addEventListener('click', function () { select(t); });
      t.addEventListener('keydown', function (e) {
        var d = e.key === 'ArrowRight' ? 1 : e.key === 'ArrowLeft' ? -1 : 0;
        if (d) { var n = tabs[(i + d + tabs.length) % tabs.length]; select(n); n.focus(); }
      });
    });
  });

  // ---------- webinar: reserve a seat (→ Leads tab), then WhatsApp carries name + slot ----------
  var wa = document.getElementById('wb-wa');
  var reserve = document.getElementById('wb-reserve');
  var held = { name: '', phone: '' };
  function slotNow() { return (document.querySelector('input[name=wb-slot]:checked') || {}).value || ''; }
  function setWa() {
    if (!wa) return;
    var text = "Hi, I've paid ₹499 for the Agentic & Generative AI live webinar.\n" +
               'Slot: ' + slotNow() + ' IST\nName: ' + held.name +
               (held.phone ? '\nMobile: ' + held.phone : '') + '\n(Payment screenshot attached)';
    wa.href = 'https://wa.me/919711668999?text=' + encodeURIComponent(text);
  }
  if (wa) {
    document.querySelectorAll('input[name=wb-slot]').forEach(function (r) { r.addEventListener('change', setWa); });
    setWa();
  }
  if (reserve) {
    var rErr = reserve.querySelector('.form-err'), rBtn = reserve.querySelector('button[type=submit]');
    var step = document.getElementById('wb-reserve-step');
    reserve.addEventListener('submit', function (e) {
      e.preventDefault();
      rErr.hidden = true;
      var name = reserve.querySelector('#wr-name').value.trim(),
          phone = reserve.querySelector('#wr-phone').value.trim();
      var msg = !name ? 'Please enter your name.'
        : !/^(\+?91[\s-]?)?[6-9]\d{4}[\s-]?\d{5}$/.test(phone) ? 'Please enter a valid 10-digit mobile number.' : '';
      if (msg) { rErr.textContent = msg; rErr.hidden = false; return; }
      rBtn.disabled = true;
      sendToSheet({ form: 'webinar', name: name, phone: phone, slot: slotNow(),
                    interest: 'Agentic & Generative AI webinar (₹499)',
                    website: reserve.querySelector('[name=website]').value })   // honeypot
        .then(function () {
          held = { name: name, phone: phone };
          setWa();
          store('ast-lead-pop', 'done');   // they've given their number — no home-page popup later
          step.querySelector('[data-held-name]').textContent = name.split(' ')[0];
          step.querySelector('[data-held-slot]').textContent = slotNow();
          reserve.hidden = true;
          step.querySelector('.wb-held').hidden = false;
          step.classList.add('is-held');
          var pay = document.getElementById('webinar-pay');
          if (pay && innerWidth < 941) pay.scrollIntoView({ behavior: 'smooth', block: 'start' });
        }, function () {
          rBtn.disabled = false;
          rErr.textContent = 'Could not send — check your connection and try again. You can still pay and send the screenshot below.';
          rErr.hidden = false;
        });
    });
  }

  // ---------- trainings: seat-booking popup (details → sheet, then ₹500 QR + WhatsApp) ----------
  var seat = document.getElementById('seat-pop');
  if (seat) {
    var sForm = seat.querySelector('form'), sErr = seat.querySelector('.lead-pop-err');
    var sLast = null, booked = null;
    function sOpen(e) {
      if (e) e.preventDefault();
      sLast = document.activeElement;
      seat.hidden = false;
      document.documentElement.classList.add('pop-open');
      requestAnimationFrame(function () { seat.classList.add('is-open'); });
      setTimeout(function () { var f = seat.querySelector('.seat-step:not([hidden]) input:not([tabindex="-1"]), .seat-step:not([hidden]) a'); if (f) f.focus(); }, 60);
    }
    function sClose() {
      seat.classList.remove('is-open');
      document.documentElement.classList.remove('pop-open');
      setTimeout(function () { seat.hidden = true; }, 250);
      if (sLast && sLast.focus) sLast.focus();
    }
    document.querySelectorAll('[data-seat-open]').forEach(function (b) { b.addEventListener('click', sOpen); });
    seat.querySelectorAll('[data-close]').forEach(function (b) { b.addEventListener('click', sClose); });
    seat.addEventListener('keydown', function (e) {
      if (e.key === 'Escape') { sClose(); return; }
      if (e.key !== 'Tab') return;
      var f = [].filter.call(seat.querySelectorAll('a[href],button,input,select'), function (el) { return el.offsetParent !== null; });
      if (!f.length) return;
      if (e.shiftKey && document.activeElement === f[0]) { e.preventDefault(); f[f.length - 1].focus(); }
      else if (!e.shiftKey && document.activeElement === f[f.length - 1]) { e.preventDefault(); f[0].focus(); }
    });
    if (location.hash === '#book-seat') sOpen();

    function showPay() {
      seat.querySelector('[data-step="1"]').hidden = true;
      var st2 = seat.querySelector('[data-step="2"]');
      st2.hidden = false;
      st2.querySelector('[data-seat-name]').textContent = booked.name.split(' ')[0];
      var upi = st2.querySelector('.seat-upi');
      if (seat.dataset.upiUri) {
        upi.href = seat.dataset.upiUri + '&am=' + seat.dataset.amount + '&tn=' + encodeURIComponent('AST training seat booking');
        upi.hidden = false;
      }
      var text = "Hi, I've paid ₹500 to book a training seat.\nName: " + booked.name +
                 '\nUniversity / college: ' + booked.college + '\nTrack: ' + booked.track +
                 '\nPreferred location: ' + booked.centre + '\nMobile: ' + booked.phone + '\n(Payment screenshot attached)';
      st2.querySelector('.seat-wa').href = 'https://wa.me/919711668999?text=' + encodeURIComponent(text);
      seat.querySelector('.lead-pop-card').scrollTop = 0;
    }

    sForm.addEventListener('submit', function (e) {
      e.preventDefault();
      sErr.hidden = true;
      var v = function (id) { return sForm.querySelector(id).value.trim(); };
      var d = { name: v('#sp-name'), college: v('#sp-uni'), phone: v('#sp-phone'), track: v('#sp-track'), centre: v('#sp-loc') };
      var msg = !d.name ? 'Please enter the student\'s name.'
        : !d.college ? 'Please enter your university or college.'
        : !/^(\+?91[\s-]?)?[6-9]\d{4}[\s-]?\d{5}$/.test(d.phone) ? 'Please enter a valid 10-digit mobile number.' : '';
      if (msg) { sErr.textContent = msg; sErr.hidden = false; return; }
      var btn = sForm.querySelector('button[type=submit]');
      btn.disabled = true;
      sendToSheet({ form: 'booking', name: d.name, college: d.college, phone: d.phone, track: d.track, centre: d.centre,
                    training: 'Seat booking (₹500)', interest: 'Training seat booking (₹500)',
                    website: sForm.querySelector('#sp-website').value })   // honeypot
        .then(function () {
          booked = d;
          store('ast-lead-pop', 'done');
          showPay();
        }, function () {
          btn.disabled = false;
          sErr.textContent = 'Could not send — check your connection and try again.';
          sErr.hidden = false;
        });
    });
  }

  // savings estimator — every figure derives from the visible inputs
  document.querySelectorAll('[data-estimator]').forEach(function (est) {
    var WEEKS_PER_MONTH = 52 / 12;
    var HOURS_PER_FTE_MONTH = 48 * WEEKS_PER_MONTH;   // six-day, 48-hour week
    var inputs = {};
    est.querySelectorAll('[data-in]').forEach(function (el) { inputs[el.dataset.in] = el; });
    function v(k) { return parseFloat(inputs[k].value); }
    function out(k, text) { var o = est.querySelector('[data-out="' + k + '"]'); if (o) o.textContent = text; }
    function res(k, text) { var o = est.querySelector('[data-res="' + k + '"]'); if (o) o.textContent = text; }
    function trim(s) { return s.replace(/\.0+$/, '').replace(/(\.\d*?)0+$/, '$1'); }
    function inr(n) {   // Indian grouping, lakh / crore for large sums
      if (n >= 1e7) return '₹' + trim((n / 1e7).toFixed(n >= 1e8 ? 1 : 2)) + ' crore';
      if (n >= 1e5) return '₹' + trim((n / 1e5).toFixed(n >= 1e6 ? 1 : 2)) + ' lakh';
      return '₹' + Math.round(n).toLocaleString('en-IN');
    }
    function update() {
      var staff = v('staff'), hours = v('hours'), cost = v('cost'),
          billing = v('billing') * 1e5, days = v('days'), share = v('share') / 100;
      out('staff', staff); out('hours', hours); out('cost', inr(cost));
      out('billing', inr(billing)); out('days', days); out('share', Math.round(share * 100) + '%');

      var freed = staff * hours * WEEKS_PER_MONTH * share;            // hours / month
      var perHour = cost / HOURS_PER_FTE_MONTH;
      var yearly = freed * perHour * 12;
      var cash = billing / 30 * days;                                  // one-time working capital

      res('hours', '~' + Math.round(freed).toLocaleString('en-IN'));
      res('people', (freed / HOURS_PER_FTE_MONTH).toFixed(1));
      res('money', inr(yearly));
      res('cash', inr(cash));
    }
    Object.keys(inputs).forEach(function (k) { inputs[k].addEventListener('input', update); });
    update();
  });
})();
