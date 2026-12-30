(() => {
  'use strict';

  const prefersReducedMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  /* ------------------------------------------------------------------------
     1. Sticky Navbar Scroll State & Mobile Navigation Drawer
     ------------------------------------------------------------------------ */
  const navbar = document.getElementById('navbar');
  const navToggle = document.getElementById('navToggle');
  const mobileDrawer = document.getElementById('mobileDrawer');

  const syncNavbar = () => {
    if (!navbar) return;
    navbar.classList.toggle('is-scrolled', window.scrollY > 24);
  };
  window.addEventListener('scroll', syncNavbar, { passive: true });
  syncNavbar();

  if (navToggle && mobileDrawer) {
    navToggle.addEventListener('click', () => {
      const open = mobileDrawer.classList.toggle('is-open');
      navToggle.setAttribute('aria-expanded', String(open));
      mobileDrawer.setAttribute('aria-hidden', String(!open));
    });

    mobileDrawer.querySelectorAll('a').forEach((link) => {
      link.addEventListener('click', () => {
        mobileDrawer.classList.remove('is-open');
        navToggle.setAttribute('aria-expanded', 'false');
        mobileDrawer.setAttribute('aria-hidden', 'true');
      });
    });
  }

  /* ------------------------------------------------------------------------
     2. Interactive Neural Mesh Canvas (Hero Background)
     ------------------------------------------------------------------------ */
  const canvas = document.getElementById('neuralCanvas');
  if (canvas && !prefersReducedMotion) {
    const ctx = canvas.getContext('2d');
    let width = 0;
    let height = 0;
    let nodes = [];
    const mouse = { x: -9999, y: -9999 };

    const initCanvas = () => {
      const rect = canvas.parentElement.getBoundingClientRect();
      const dpr = Math.min(window.devicePixelRatio || 1, 2);
      width = rect.width;
      height = rect.height;
      canvas.width = width * dpr;
      canvas.height = height * dpr;
      ctx.setTransform(dpr, 0, 0, dpr, 0, 0);

      const count = Math.min(Math.max(Math.floor((width * height) / 17000), 26), 68);
      nodes = Array.from({ length: count }, () => ({
        x: Math.random() * width,
        y: Math.random() * height,
        vx: (Math.random() - 0.5) * 0.42,
        vy: (Math.random() - 0.5) * 0.42,
        r: Math.random() * 1.8 + 1.1,
      }));
    };

    const draw = () => {
      ctx.clearRect(0, 0, width, height);

      for (let i = 0; i < nodes.length; i += 1) {
        const n = nodes[i];
        n.x += n.vx;
        n.y += n.vy;

        if (n.x < 0 || n.x > width) n.vx *= -1;
        if (n.y < 0 || n.y > height) n.vy *= -1;

        const dxm = n.x - mouse.x;
        const dym = n.y - mouse.y;
        const distM = Math.hypot(dxm, dym);
        if (distM < 130 && distM > 1) {
          n.x += (dxm / distM) * 0.65;
          n.y += (dym / distM) * 0.65;
        }

        for (let j = i + 1; j < nodes.length; j += 1) {
          const m = nodes[j];
          const dist = Math.hypot(n.x - m.x, n.y - m.y);
          if (dist < 145) {
            const alpha = (1 - dist / 145) * 0.24;
            ctx.strokeStyle = `rgba(56, 189, 248, ${alpha.toFixed(3)})`;
            ctx.lineWidth = 1;
            ctx.beginPath();
            ctx.moveTo(n.x, n.y);
            ctx.lineTo(m.x, m.y);
            ctx.stroke();
          }
        }

        ctx.fillStyle = 'rgba(125, 211, 252, 0.72)';
        ctx.beginPath();
        ctx.arc(n.x, n.y, n.r, 0, Math.PI * 2);
        ctx.fill();
      }

      window.requestAnimationFrame(draw);
    };

    initCanvas();
    draw();

    window.addEventListener('resize', initCanvas);
    canvas.parentElement.addEventListener('mousemove', (e) => {
      const rect = canvas.getBoundingClientRect();
      mouse.x = e.clientX - rect.left;
      mouse.y = e.clientY - rect.top;
    });
    canvas.parentElement.addEventListener('mouseleave', () => {
      mouse.x = -9999;
      mouse.y = -9999;
    });
  }

  /* ------------------------------------------------------------------------
     3. Rotating Hero Focus Label
     ------------------------------------------------------------------------ */
  const rotatingEl = document.getElementById('rotatingRole');
  if (rotatingEl && !prefersReducedMotion) {
    try {
      const roles = JSON.parse(rotatingEl.dataset.roles || '[]');
      let idx = 0;
      if (roles.length > 1) {
        setInterval(() => {
          rotatingEl.classList.add('is-switching');
          setTimeout(() => {
            idx = (idx + 1) % roles.length;
            rotatingEl.textContent = roles[idx];
            rotatingEl.classList.remove('is-switching');
          }, 220);
        }, 3200);
      }
    } catch (_) {
      // keep static fallback
    }
  }

  /* ------------------------------------------------------------------------
     4. Interactive Hero CLI Terminal
     ------------------------------------------------------------------------ */
  const terminalForm = document.getElementById('terminalForm');
  const terminalInput = document.getElementById('terminalInput');
  const terminalOutput = document.getElementById('terminalOutput');

  const COMMANDS = {
    help:
      'Available commands: whoami, education, skills, projects, contact, clear',
    whoami:
      'Milan Magrati — AI Engineer.\nSpecialized in LLM architectures, autonomous agents, deep learning, and Django-powered AI web applications.',
    education:
      'Degree: Bachelor of Engineering in Information Technology (B.E. IT)\nFocus: Artificial Intelligence, Machine Learning, Algorithms, Software Engineering & Distributed Systems.',
    skills:
      'AI/ML: PyTorch, Transformers, RAG, LangGraph, Computer Vision, Eval Pipelines\nWeb/Systems: Python, Django, FastAPI, HTML5, CSS3, JavaScript, Docker, PostgreSQL, Qdrant',
    projects:
      '1) AetherRAG — Hybrid Graph & Multi-Agent RAG (-62% latency)\n2) OptiPulse — Real-Time Vision Transformer Inspector (64 FPS edge)\n3) EvalForge — LLM Observability & Drift Telemetry (10k+ evals/hr)\n4) Synthetix — Autonomous Research & Code Copilot',
    contact:
      'Scroll to #contact or click "Let\'s Talk" in the header to send a message directly into Django.',
  };

  const appendTerminalEntry = (cmdText, responseText) => {
    if (!terminalOutput) return;
    const line = document.createElement('div');
    line.className = 'term-line';
    line.innerHTML = `<span class="term-prompt">$</span><span class="term-cmd"></span>`;
    line.querySelector('.term-cmd').textContent = cmdText;
    terminalOutput.appendChild(line);

    if (responseText) {
      const resp = document.createElement('div');
      resp.className = 'term-response';
      resp.textContent = responseText;
      terminalOutput.appendChild(resp);
    }

    terminalOutput.scrollTop = terminalOutput.scrollHeight;
  };

  const runTerminalCommand = (rawCmd) => {
    const cmd = rawCmd.trim().toLowerCase();
    if (!cmd) return;

    if (cmd === 'clear') {
      if (terminalOutput) {
        terminalOutput.innerHTML =
          '<div class="term-hint">Console cleared. Type <code>help</code> or click a quick command below.</div>';
      }
      return;
    }

    if (Object.prototype.hasOwnProperty.call(COMMANDS, cmd)) {
      appendTerminalEntry(cmd, COMMANDS[cmd]);
      if (cmd === 'projects') {
        document.getElementById('projects')?.scrollIntoView({ behavior: 'smooth' });
      } else if (cmd === 'contact') {
        document.getElementById('contact')?.scrollIntoView({ behavior: 'smooth' });
      }
    } else {
      appendTerminalEntry(
        rawCmd,
        `Command not found: "${rawCmd}". Try "help", "whoami", "education", "skills", or "projects".`
      );
    }
  };

  if (terminalForm && terminalInput) {
    terminalForm.addEventListener('submit', (e) => {
      e.preventDefault();
      runTerminalCommand(terminalInput.value);
      terminalInput.value = '';
    });

    document.querySelectorAll('.term-chip').forEach((chip) => {
      chip.addEventListener('click', () => {
        runTerminalCommand(chip.dataset.cmd || '');
      });
    });
  }

  /* ------------------------------------------------------------------------
     5. Skills & Projects Interactive Filtering
     ------------------------------------------------------------------------ */
  const setupFilter = (btnAttr, itemAttr) => {
    const buttons = document.querySelectorAll(`[${btnAttr}]`);
    const items = document.querySelectorAll(`[${itemAttr}]`);

    buttons.forEach((btn) => {
      btn.addEventListener('click', () => {
        const target = btn.getAttribute(btnAttr);
        buttons.forEach((b) => {
          const active = b === btn;
          b.classList.toggle('is-active', active);
          b.setAttribute('aria-selected', String(active));
        });

        items.forEach((item) => {
          const match = target === 'all' || item.getAttribute(itemAttr) === target;
          item.classList.toggle('is-hidden', !match);
        });
      });
    });
  };

  setupFilter('data-skill-filter', 'data-skill-category');
  setupFilter('data-project-filter', 'data-project-category');

  /* ------------------------------------------------------------------------
     6. Project Architecture Deep-Dive Modal
     ------------------------------------------------------------------------ */
  const modal = document.getElementById('projectModal');
  const projectsDataEl = document.getElementById('projectsData');
  let projectsMap = new Map();

  if (projectsDataEl) {
    try {
      const list = JSON.parse(projectsDataEl.textContent || '[]');
      projectsMap = new Map(list.map((p) => [p.slug, p]));
    } catch (_) {
      projectsMap = new Map();
    }
  }

  const closeModal = () => {
    if (!modal) return;
    modal.classList.remove('is-open');
    modal.setAttribute('aria-hidden', 'true');
    document.body.style.overflow = '';
  };

  const openModal = (slug) => {
    const project = projectsMap.get(slug);
    if (!modal || !project) return;

    document.getElementById('modalCategory').textContent = `// ${project.category}`;
    document.getElementById('modalMetric').textContent = project.metric;
    document.getElementById('modalTitle').textContent = project.title;
    document.getElementById('modalTagline').textContent = project.tagline;
    document.getElementById('modalProblem').textContent = project.problem;

    const hlList = document.getElementById('modalHighlights');
    hlList.innerHTML = '';
    (project.highlights || []).forEach((h) => {
      const li = document.createElement('li');
      li.textContent = h;
      hlList.appendChild(li);
    });

    const techContainer = document.getElementById('modalTech');
    techContainer.innerHTML = '';
    (project.tech || []).forEach((t) => {
      const span = document.createElement('span');
      span.className = 'tech-tag';
      span.textContent = t;
      techContainer.appendChild(span);
    });

    const ghBtn = document.getElementById('modalGithubBtn');
    if (project.github) {
      ghBtn.href = project.github;
      ghBtn.style.display = 'inline-flex';
    } else {
      ghBtn.style.display = 'none';
    }

    modal.classList.add('is-open');
    modal.setAttribute('aria-hidden', 'false');
    document.body.style.overflow = 'hidden';
  };

  document.querySelectorAll('.js-open-project').forEach((btn) => {
    btn.addEventListener('click', () => openModal(btn.dataset.slug));
  });

  document.querySelectorAll('[data-close-modal]').forEach((el) => {
    el.addEventListener('click', closeModal);
  });

  document.addEventListener('keydown', (e) => {
    if (e.key === 'Escape' && modal?.classList.contains('is-open')) {
      closeModal();
    }
  });

  /* ------------------------------------------------------------------------
     7. Scroll Reveal & Nav Scroll-Spy
     ------------------------------------------------------------------------ */
  const revealEls = document.querySelectorAll('.reveal');
  if ('IntersectionObserver' in window && !prefersReducedMotion) {
    const observer = new IntersectionObserver(
      (entries) => {
        entries.forEach((entry) => {
          if (entry.isIntersecting) {
            entry.target.classList.add('is-visible');
            observer.unobserve(entry.target);
          }
        });
      },
      { threshold: 0.12, rootMargin: '0px 0px -30px 0px' }
    );
    revealEls.forEach((el) => observer.observe(el));
  } else {
    revealEls.forEach((el) => el.classList.add('is-visible'));
  }

  const sections = document.querySelectorAll('main section[id]');
  const navLinks = document.querySelectorAll('.nav-links .nav-link');
  if (sections.length && navLinks.length && 'IntersectionObserver' in window) {
    const spy = new IntersectionObserver(
      (entries) => {
        entries.forEach((entry) => {
          if (entry.isIntersecting) {
            const id = entry.target.getAttribute('id');
            navLinks.forEach((link) => {
              link.classList.toggle('is-active', link.getAttribute('href') === `#${id}`);
            });
          }
        });
      },
      { rootMargin: '-35% 0px -55% 0px' }
    );
    sections.forEach((sec) => spy.observe(sec));
  }

  /* ------------------------------------------------------------------------
     8. Copy Email Button
     ------------------------------------------------------------------------ */
  const copyBtn = document.getElementById('copyEmailBtn');
  if (copyBtn) {
    copyBtn.addEventListener('click', async () => {
      const value = copyBtn.dataset.copy || '';
      try {
        await navigator.clipboard.writeText(value);
        copyBtn.textContent = 'Copied!';
        setTimeout(() => {
          copyBtn.textContent = 'Copy';
        }, 1800);
      } catch (_) {
        copyBtn.textContent = 'Email Ready';
      }
    });
  }

  /* ------------------------------------------------------------------------
     9. Django AJAX Contact Form Submission
     ------------------------------------------------------------------------ */
  const contactForm = document.getElementById('contactForm');
  const submitBtn = document.getElementById('contactSubmitBtn');
  const feedbackEl = document.getElementById('formFeedback');

  if (contactForm && submitBtn && feedbackEl) {
    contactForm.addEventListener('submit', async (e) => {
      e.preventDefault();

      // Clear previous errors
      contactForm.querySelectorAll('.field-error').forEach((el) => {
        el.textContent = '';
      });
      feedbackEl.className = 'form-feedback';
      feedbackEl.textContent = '';

      const csrfToken = contactForm.querySelector('[name=csrfmiddlewaretoken]')?.value || '';
      const payload = {
        name: contactForm.name.value.trim(),
        email: contactForm.email.value.trim(),
        subject: contactForm.subject.value.trim(),
        message: contactForm.message.value.trim(),
      };

      submitBtn.disabled = true;
      submitBtn.classList.add('is-loading');

      try {
        const response = await fetch(contactForm.action, {
          method: 'POST',
          headers: {
            'Content-Type': 'application/json',
            'X-CSRFToken': csrfToken,
          },
          body: JSON.stringify(payload),
        });

        const data = await response.json();

        if (response.ok && data.ok) {
          feedbackEl.className = 'form-feedback is-success';
          feedbackEl.textContent = data.message;
          contactForm.reset();
        } else if (data.errors) {
          Object.entries(data.errors).forEach(([field, msg]) => {
            const errEl = contactForm.querySelector(`[data-error-for="${field}"]`);
            if (errEl) errEl.textContent = msg;
          });
          feedbackEl.className = 'form-feedback is-error';
          feedbackEl.textContent = 'Please check the highlighted fields and try again.';
        } else {
          feedbackEl.className = 'form-feedback is-error';
          feedbackEl.textContent = data.error || 'Could not send message. Please try again.';
        }
      } catch (_) {
        feedbackEl.className = 'form-feedback is-error';
        feedbackEl.textContent = 'Network error. Please verify the Django server is running.';
      } finally {
        submitBtn.disabled = false;
        submitBtn.classList.remove('is-loading');
      }
    });
  }
})();
