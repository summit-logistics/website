{
  const nav = document.querySelector('.nav');
  const menu = document.querySelector('.menu');
  if (nav && menu) {
    menu.addEventListener('click', () => {
      const open = nav.classList.toggle('open');
      menu.setAttribute('aria-expanded', String(open));
    });
  }
  const yr = document.getElementById('yr');
  if (yr) yr.textContent = String(new Date().getFullYear());

  const form = document.getElementById('quote');
  if (form) {
    const to = form.dataset.to;
    const err = document.getElementById('q-err');
    const done = document.getElementById('q-done');
    const out = document.getElementById('q-text');
    const mail = document.getElementById('q-mail');
    const val = id => document.getElementById(id).value.trim();
    const picked = id => [...document.querySelectorAll('#' + id + ' input:checked')].map(i => i.value).join(', ');
    form.addEventListener('submit', e => {
      e.preventDefault();
      const name = val('q-name'), company = val('q-company'), email = val('q-email');
      if (!name || !company || !/^\S+@\S+\.\S+$/.test(email)) {
        err.textContent = 'Please add your name, company and a valid email address.';
        err.style.color = '#B3261E';
        document.getElementById(!name ? 'q-name' : !company ? 'q-company' : 'q-email').focus();
        return;
      }
      err.textContent = 'Estimates are fine at this stage.';
      err.style.color = '';
      const rows = [
        ['Name', name], ['Company', company], ['Email', email], ['Phone', val('q-phone')], ['Website', val('q-web')],
        ['Products', picked('q-products')], ['Services', picked('q-services')],
        ['Parcels a year', val('q-parcels')], ['Stock to hold', val('q-stock')], ['Busiest months', val('q-peak')],
        ['Returns rate', val('q-returns')], ['Notes', val('q-msg')]
      ].filter(r => r[1]);
      const body = 'Hello Summit Logistics,\n\nWe would like a quote for 3PL services.\n\n' + rows.map(r => r[0] + ': ' + r[1]).join('\n') + '\n\nThanks,\n' + name;
      out.textContent = body;
      mail.href = 'mailto:' + to + '?subject=' + encodeURIComponent('3PL quote request: ' + company) + '&body=' + encodeURIComponent(body);
      done.classList.add('on');
      done.scrollIntoView({ block: 'nearest', behavior: 'smooth' });
    });
    document.getElementById('q-copy').addEventListener('click', async ev => {
      const b = ev.currentTarget;
      try { await navigator.clipboard.writeText(out.textContent); b.textContent = 'Copied'; }
      catch (x) { b.textContent = 'Select the text above to copy'; }
      setTimeout(() => { b.textContent = 'Copy enquiry'; }, 2500);
    });
  }
}

// Gentle reveal as sections scroll into view
(() => {
  if (!document.documentElement.classList.contains('rv')) return;
  window.__rv = true;
  const els = document.querySelectorAll('main .band .head, main .grid > *, main .steps li, main .split > *, main .post .board, main .svc article, main .faq > div, main .facts > div');
  const io = new IntersectionObserver(entries => entries.forEach(e => {
    if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); }
  }), { rootMargin: '0px 0px -6% 0px' });
  els.forEach((el, i) => {
    const sib = el.parentElement ? Array.prototype.indexOf.call(el.parentElement.children, el) : 0;
    el.style.setProperty('--d', (sib % 5) * 80 + 'ms');
    el.classList.add('reveal');
    io.observe(el);
  });
})();
