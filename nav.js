(function () {
  var dd = document.querySelector('.nav-dd');
  if (dd) {
    var btn = dd.querySelector('.nav-dd-btn');
    function set(open) {
      dd.classList.toggle('open', open);
      btn.setAttribute('aria-expanded', open ? 'true' : 'false');
    }
    btn.addEventListener('click', function (e) {
      e.stopPropagation();
      set(!dd.classList.contains('open'));
    });
    document.addEventListener('click', function (e) {
      if (!dd.contains(e.target)) set(false);
    });
    document.addEventListener('keydown', function (e) {
      if (e.key === 'Escape') {
        set(false);
        btn.focus();
      }
    });
  }

  var path = (window.location.pathname.split('/').pop() || 'index.html').toLowerCase();
  var links = document.querySelectorAll('.nav-container a[href]');
  for (var i = 0; i < links.length; i++) {
    var href = (links[i].getAttribute('href') || '').toLowerCase();
    if (href === path) {
      links[i].setAttribute('aria-current', 'page');
      links[i].classList.add('is-active');
    }
  }
})();
