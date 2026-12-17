/* Shared behaviour for the service pages: theme switch, menu, reveal, year.
   Same logic as the inline script on index.html (without the contact form). */
(function () {
  var themeToggle = document.getElementById('theme-toggle');
  var themeAuto = document.getElementById('theme-auto');
  var colorScheme = window.matchMedia('(prefers-color-scheme: dark)');

  function getSavedTheme() {
    try { return localStorage.getItem('keinstyle-theme'); } catch (e) { return null; }
  }

  function applyTheme(theme) {
    document.body.dataset.theme = theme;
    document.documentElement.dataset.theme = theme;
    if (themeToggle) themeToggle.checked = theme === 'dark';

    var themeColor = document.querySelector('meta[name="theme-color"]');
    if (themeColor) themeColor.content = theme === 'light' ? '#f7f7f5' : '#101110';

    var saved = getSavedTheme();
    var isAuto = saved !== 'light' && saved !== 'dark';
    if (themeAuto) {
      themeAuto.setAttribute('aria-pressed', String(isAuto));
      themeAuto.title = isAuto ? 'Following device appearance' : 'Switch back to device appearance';
    }
  }

  function systemTheme() { return colorScheme.matches ? 'dark' : 'light'; }
  var saved0 = getSavedTheme();
  applyTheme(saved0 === 'light' || saved0 === 'dark' ? saved0 : systemTheme());

  if (themeToggle) themeToggle.addEventListener('change', function () {
    var theme = themeToggle.checked ? 'dark' : 'light';
    try { localStorage.setItem('keinstyle-theme', theme); } catch (e) {}
    applyTheme(theme);
  });

  if (themeAuto) themeAuto.addEventListener('click', function () {
    try { localStorage.removeItem('keinstyle-theme'); } catch (e) {}
    applyTheme(systemTheme());
  });

  function onSystemThemeChange() {
    var s = getSavedTheme();
    if (s !== 'light' && s !== 'dark') applyTheme(systemTheme());
  }
  if (colorScheme.addEventListener) colorScheme.addEventListener('change', onSystemThemeChange);
  else if (colorScheme.addListener) colorScheme.addListener(onSystemThemeChange);

  var year = document.getElementById('year');
  if (year) year.textContent = new Date().getFullYear();

  var revealTargets = document.querySelectorAll('.page-hero-inner, .section-head, .service, .attitude-list li, .step, .stack-item, .work-card, .case-card, .faq-wrap, .socials-grid');
  revealTargets.forEach(function (el) { el.classList.add('reveal'); });
  if ('IntersectionObserver' in window) {
    var revealObserver = new IntersectionObserver(function (entries, observer) {
      entries.forEach(function (entry) {
        if (entry.isIntersecting) {
          entry.target.classList.add('is-visible');
          observer.unobserve(entry.target);
        }
      });
    }, { threshold: 0.12 });
    revealTargets.forEach(function (el) { revealObserver.observe(el); });
  } else {
    revealTargets.forEach(function (el) { el.classList.add('is-visible'); });
  }

  var chips = document.querySelectorAll('[data-filter]');
  if (chips.length) {
    var cards = document.querySelectorAll('.case-card[data-cat]');
    var empty = document.getElementById('case-empty');
    chips.forEach(function (chip) {
      chip.addEventListener('click', function () {
        var f = chip.getAttribute('data-filter');
        chips.forEach(function (c) { c.setAttribute('aria-pressed', String(c === chip)); });
        var shown = 0;
        cards.forEach(function (card) {
          var show = f === 'all' || card.getAttribute('data-cat') === f;
          card.hidden = !show;
          if (show) { shown++; card.classList.add('is-visible'); }
        });
        if (empty) empty.hidden = shown !== 0;
      });
    });
  }

  var menuToggle = document.querySelector('.menu-toggle');
  var mainNavigation = document.getElementById('main-navigation');
  var menuBackdrop = document.getElementById('menu-backdrop');
  function closeMenu() {
    if (!menuToggle || !mainNavigation) return;
    menuToggle.setAttribute('aria-expanded', 'false');
    menuToggle.setAttribute('aria-label', 'Open navigation menu');
    mainNavigation.classList.remove('is-open');
    document.body.classList.remove('menu-open');
  }
  if (menuToggle && mainNavigation) {
    menuToggle.addEventListener('click', function () {
      var isOpen = menuToggle.getAttribute('aria-expanded') === 'true';
      menuToggle.setAttribute('aria-expanded', String(!isOpen));
      menuToggle.setAttribute('aria-label', isOpen ? 'Open navigation menu' : 'Close navigation menu');
      mainNavigation.classList.toggle('is-open', !isOpen);
      document.body.classList.toggle('menu-open', !isOpen);
    });
    mainNavigation.querySelectorAll('a').forEach(function (l) { l.addEventListener('click', closeMenu); });
  }
  if (menuBackdrop) menuBackdrop.addEventListener('click', closeMenu);
  document.addEventListener('keydown', function (e) { if (e.key === 'Escape') closeMenu(); });
  window.addEventListener('resize', function () { if (window.innerWidth > 560) closeMenu(); });
})();
