/* Beacon motion layer (GSAP; an IntersectionObserver starts each part once).
   Every element is fully visible in the markup; these tweens only animate *from* a hidden state, so the page
   reads whole without script and under reduced motion. Each tween runs once; nothing loops, nothing is
   scrubbed to the scroll, and the page scroll itself is never touched. */
(() => {
  const gsap = window.gsap;
  if (!gsap) return;
  const EASE = 'expo.out';           // settles without overshoot
  /* Each part stays fully drawn until it is about to scroll on screen; only then is its tween built (which sets
     the hidden start) and paused, and it plays once the part is well in view. Nothing is tied to the scroll
     position: it plays once at its own speed and both observers let go. */
  const io = 'IntersectionObserver' in window;
  const whenSeen = (el, make, margin = '0px 0px -20% 0px') => {
    if (!io) return;
    let anim = null;
    const arm = new IntersectionObserver((es) => {
      if (!es.some((e) => e.isIntersecting)) return;
      arm.disconnect();
      anim = make(); anim.pause(0);
      const go = new IntersectionObserver((gs) => {
        if (gs.some((g) => g.isIntersecting)) { anim.play(); go.disconnect(); }
      }, { rootMargin: margin });
      go.observe(el);
    }, { rootMargin: '0px 0px 25% 0px' });
    arm.observe(el);
  };

  const mm = gsap.matchMedia();

  mm.add('(prefers-reduced-motion: no-preference)', () => {
    /* 1. Section headings: each word rises out of its own line mask, once. */
    document.querySelectorAll('[data-split]').forEach((h) => {
      if (h.dataset.splitDone) return;
      h.dataset.splitDone = '1';
      const walk = (node) => {
        [...node.childNodes].forEach((n) => {
          if (n.nodeType === 3) {
            const frag = document.createDocumentFragment();
            n.textContent.split(/(\s+)/).forEach((part) => {
              if (!part) return;
              if (/^\s+$/.test(part)) { frag.append(part); return; }
              const mask = document.createElement('span'); mask.className = 'sw';
              const inner = document.createElement('span'); inner.className = 'sw__i'; inner.textContent = part;
              mask.append(inner); frag.append(mask);
            });
            n.replaceWith(frag);
          } else if (n.nodeType === 1 && !n.classList.contains('sw')) walk(n);
        });
      };
      walk(h);
      whenSeen(h, () => gsap.from(h.querySelectorAll('.sw__i'), { yPercent: 110, duration: 0.9, ease: EASE, stagger: 0.035 }), '0px 0px -12% 0px');
    });

    /* 2. Card groups arrive together, a short stagger, once. */
    document.querySelectorAll('[data-stagger]').forEach((g) => {
      whenSeen(g, () => gsap.from(g.children, { y: 28, opacity: 0, duration: 0.8, ease: EASE, stagger: 0.08 }));
    });

    /* 3. Home hero: a search turns into a call, the call into a WhatsApp note. Plays once on load. */
    const flow = document.querySelector('[data-flow]');
    if (flow) {
      const q = flow.querySelector('.flow__q');
      const text = q ? q.textContent : '';
      const tl = gsap.timeline({ delay: 0.55, defaults: { ease: EASE } });
      tl.from(flow.querySelector('.flow__search'), { y: 18, opacity: 0, duration: 0.6 });
      if (q) {
        const o = { n: 0 };
        tl.add(() => { q.textContent = ''; }, 0);
        tl.to(o, { n: text.length, duration: text.length * 0.045, ease: 'none', onUpdate: () => { q.textContent = text.slice(0, Math.round(o.n)); }, onComplete: () => { q.textContent = text; } });
      }
      tl.from(flow.querySelector('.flow__hit'), { y: 22, opacity: 0, duration: 0.7 }, '+=0.15')
        .from(flow.querySelector('.flow__ring'), { y: 22, opacity: 0, duration: 0.7 }, '+=0.25')
        .add(() => flow.classList.add('is-ringing'))
        .from(flow.querySelector('.flow__msg'), { y: 22, opacity: 0, duration: 0.7 }, '+=0.9')
        .from(flow.querySelector('.flow__wa'), { y: 22, opacity: 0, duration: 0.7 }, '+=0.45')
        .add(() => flow.classList.remove('is-ringing'));
    }

    /* 4. Websites hero: the phone site builds itself block by block, then an enquiry lands. */
    const build = document.querySelector('[data-build]');
    if (build) {
      gsap.timeline({ delay: 0.5, defaults: { ease: EASE } })
        .from(build.querySelector('.build__phone'), { y: 30, opacity: 0, duration: 0.8 })
        .from(build.querySelectorAll('.build__block'), { y: 16, opacity: 0, duration: 0.6, stagger: 0.14 }, '-=0.35')
        .from(build.querySelector('.build__toast'), { x: 24, opacity: 0, duration: 0.7 }, '+=0.3');
    }

    /* 5. Map pack: the other listings settle, then yours is picked out. */
    document.querySelectorAll('[data-pack]').forEach((p) => {
      whenSeen(p, () => gsap.timeline({ defaults: { ease: EASE } })
        .from(p.querySelectorAll('.pack__row'), { y: 20, opacity: 0, duration: 0.7, stagger: 0.12 })
        .add(() => p.classList.add('is-picked')), '0px 0px -30% 0px');
    });

    /* 6. A day of calls: the line draws down and each call takes its place. */
    document.querySelectorAll('[data-day]').forEach((d) => {
      whenSeen(d, () => gsap.timeline({ defaults: { ease: EASE } })
        .from(d.querySelector('.day__line'), { scaleY: 0, transformOrigin: '50% 0%', duration: 1.4, ease: 'power2.inOut' })
        .from(d.querySelectorAll('.day__row'), { x: -14, opacity: 0, duration: 0.6, stagger: 0.22 }, 0.15), '0px 0px -30% 0px');
    });

    /* 7. Project tracker: the bar fills to where the project stands. */
    document.querySelectorAll('[data-track]').forEach((t) => {
      whenSeen(t, () => gsap.timeline({ defaults: { ease: EASE } })
        .from(t.querySelector('.track__fill'), { scaleX: 0, transformOrigin: '0% 50%', duration: 1.3, ease: 'power2.inOut' })
        .from(t.querySelectorAll('.track__row'), { y: 14, opacity: 0, duration: 0.6, stagger: 0.12 }, 0.2), '0px 0px -30% 0px');
    });

    /* 8. Search mock: the query types itself when it comes into view. */
    document.querySelectorAll('[data-type-on-view]').forEach((s) => {
      const q = s.querySelector('.serp__bar span');
      if (!q) return;
      const text = q.textContent, o = { n: 0 };
      whenSeen(s, () => gsap.timeline()
        .add(() => { q.textContent = ''; })
        .to(o, { n: text.length, duration: text.length * 0.04, ease: 'none', onUpdate: () => { q.textContent = text.slice(0, Math.round(o.n)); }, onComplete: () => { q.textContent = text; } })
        .from(s.querySelectorAll('.serp__place, .serp__result'), { y: 16, opacity: 0, duration: 0.6, ease: EASE, stagger: 0.12 }));
    });

    /* 9. Tool icons: they come in as a set. */
    document.querySelectorAll('[data-tools]').forEach((t) => {
      whenSeen(t, () => gsap.from(t.querySelectorAll('.tool'), { y: 18, opacity: 0, scale: 0.92, duration: 0.6, ease: EASE, stagger: 0.05 }));
    });
  });
})();
