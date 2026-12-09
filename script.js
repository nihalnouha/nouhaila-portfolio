/* ============ DATA ============ */
const SKILLS = [
  { icon: '◆', title: 'Lakehouse & Big Data', items: ['Azure Databricks', 'Delta Lake', 'Medallion Architecture', 'PySpark / Spark', 'Apache Airflow', 'dbt', 'dlt', 'Snowflake', 'Data Quality', 'Bronze / Silver / Gold'] },
  { icon: '✦', title: 'Generative AI & LLM', items: ['LLMs', 'RAG Pipelines', 'LangChain', 'LangGraph', 'Vector Search (FAISS, ChromaDB)', 'HuggingFace', 'LoRA / QLoRA', 'Ollama', 'NL-to-SQL', 'Prompt Engineering', 'LLM Evaluation'] },
  { icon: '⌘', title: 'Languages & Frameworks', items: ['Python', 'Advanced SQL', 'Pandas', 'NumPy', 'FastAPI', 'Flask', 'TypeScript / Node.js', 'Scikit-learn', 'Git'] },
  { icon: '☁', title: 'Cloud & DevOps', items: ['Microsoft Azure', 'Azure DevOps CI/CD', 'AWS', 'GCP', 'Docker', 'Kubernetes', 'CI/CD'] },
  { icon: '▤', title: 'Databases & Modeling', items: ['PostgreSQL (JSONB)', 'MySQL', 'MongoDB', 'Snowflake', 'Relational Modeling', 'Document Modeling', 'Staging / Intermediate / Marts', 'Power BI'] },
  { icon: '◎', title: 'Observability & Practices', items: ['Prometheus', 'Grafana', 'Anomaly Detection', 'Incident Anticipation', 'Agile / Scrum', 'Jira', 'User Stories', 'Technical Documentation'] }
];

const GRADIENTS = {
  'Data Engineering': 'linear-gradient(135deg,#0f2a5c,#1d4ed8 60%,#0ea5e9)',
  'Generative AI': 'linear-gradient(135deg,#2e1065,#6d28d9 55%,#3b82f6)',
  'Backend & Data Modeling': 'linear-gradient(135deg,#052e2b,#0f766e 55%,#22d3ee)',
  'Data Science': 'linear-gradient(135deg,#3b0a2a,#be185d 55%,#f97316)',
  'Observability': 'linear-gradient(135deg,#1c1917,#b45309 55%,#f59e0b)'
};

const PROJECTS = [
  {
    category: 'Data Engineering',
    title: 'Cloud Lakehouse Architecture — Azure Databricks & Delta Lake',
    img: 'assets/projects/lakehouse.svg',
    flow: ['Sources', 'Bronze', 'Silver', 'Gold', 'Power BI'],
    desc: 'A medallion lakehouse (bronze / silver / gold) on Azure Databricks and Delta Lake: PySpark and SQL pipelines move raw data into cleaned, conformed and business-ready layers, shipped with CI/CD on Azure DevOps and consumed by Power BI dashboards and predictive models.',
    impact: 'Reliable, versioned data layers from raw ingestion to BI and ML, deployed through CI/CD',
    tags: ['Azure Databricks', 'Delta Lake', 'PySpark', 'SQL', 'Azure DevOps', 'Power BI', 'Scikit-learn', 'Medallion'],
    year: '2025',
    details: [
      'Designed the bronze / silver / gold medallion architecture on Azure Databricks with Delta Lake tables (ACID, schema enforcement, time travel).',
      'Built PySpark and SQL transformation pipelines for ingestion, cleaning, deduplication and business aggregation.',
      'Automated build and deployment of notebooks and jobs with Azure DevOps CI/CD.',
      'Exposed gold tables to Power BI dashboards and trained predictive use cases with Scikit-learn.'
    ]
  },
  {
    category: 'Data Engineering',
    title: 'Distributed ETL Pipeline — PySpark, Airflow & Docker',
    img: 'assets/projects/distributed-etl.svg',
    flow: ['Extract', 'PySpark', 'Airflow', 'Load', 'Monitor'],
    desc: 'A distributed ETL pipeline with PySpark processing orchestrated by Apache Airflow, with scheduling and monitoring, running as Dockerized services with supervision and automatic recovery mechanisms.',
    impact: 'Scheduled, monitored and self-recovering pipeline, fully containerized',
    tags: ['PySpark', 'Apache Airflow', 'Docker', 'Python', 'SQL', 'Monitoring'],
    year: '2025',
    details: [
      'Wrote distributed PySpark jobs for large-volume extraction and transformation.',
      'Orchestrated tasks as Airflow DAGs with scheduling, retries, dependencies and alerting.',
      'Containerized every service with Docker, with health checks, supervision and recovery mechanisms.',
      'Added monitoring of runs and data volumes to spot failures and delays early.'
    ]
  },
  {
    category: 'Data Engineering',
    title: 'Unified Data Warehouse — ELT MongoDB → PostgreSQL',
    img: 'assets/projects/data-warehouse.svg',
    flow: ['MongoDB', 'dlt', 'PostgreSQL', 'dbt', 'Marts'],
    desc: 'Centralization of data from many divisions and departments (Excel files, databases, reports, business applications) into one data warehouse, with an ELT pipeline built on dlt, dbt and Airflow and layered modeling (staging, intermediate, marts).',
    impact: 'One trusted source of truth replacing scattered files and siloed applications',
    tags: ['dlt', 'dbt', 'Apache Airflow', 'MongoDB', 'PostgreSQL', 'SQL', 'Python'],
    year: '2026',
    details: [
      'Inventoried heterogeneous sources (Excel, databases, reports, business apps) and defined a common model.',
      'Loaded MongoDB data into PostgreSQL with dlt (incremental loading, schema evolution).',
      'Modeled data in dbt across staging, intermediate and marts layers, with tests and documentation.',
      'Orchestrated and scheduled the whole ELT flow with Apache Airflow.'
    ]
  },
  {
    category: 'Data Science',
    title: 'Sports Analytics Pipeline — Snowflake, dbt & Feature Engineering',
    img: 'assets/projects/sports-analytics.svg',
    flow: ['Raw data', 'Python', 'Snowflake', 'dbt', 'Features'],
    desc: 'Automated data pipelines for a sports company: Python and SQL ingestion, modeling and transformation in Snowflake with dbt, and exploratory analysis and feature engineering for predictive use cases on performance and engagement.',
    impact: 'Fresher, faster data and ready-to-use features for predictive models',
    tags: ['Snowflake', 'dbt', 'Python', 'SQL', 'Pandas', 'Feature Engineering', 'EDA'],
    year: '2025 – 2026',
    details: [
      'Built automated ingestion pipelines in Python and SQL.',
      'Modeled and transformed data in Snowflake with dbt; optimized processing for performance and freshness.',
      'Ran exploratory data analysis with Pandas and SQL on athlete performance and user engagement.',
      'Engineered features for predictive use cases (performance, engagement).'
    ]
  },
  {
    category: 'Backend & Data Modeling',
    title: 'WeSport — Sports Coaching Platform',
    img: 'assets/projects/wesport.svg',
    flow: ['App', 'Node.js', 'PostgreSQL', 'Socket.io', 'FCM'],
    desc: 'Data model and real-time features of a sports coaching platform: PostgreSQL schema with a JSONB multi-axis scoring model, player profiles, badges and level progression; real-time chat over WebSocket / Socket.io and push notifications with FCM and BullMQ.',
    impact: 'Flexible scoring model and real-time engagement features, specified through user stories',
    tags: ['PostgreSQL', 'JSONB', 'Node.js', 'TypeScript', 'Socket.io', 'FCM', 'BullMQ'],
    year: '2026',
    details: [
      'Designed the PostgreSQL schema: player profiles, badges, levels and a JSONB multi-axis scoring model.',
      'Implemented real-time chat with WebSocket / Socket.io.',
      'Set up push notifications with Firebase Cloud Messaging and BullMQ job queues.',
      'Wrote the user stories and technical documentation for the team.'
    ]
  },
  {
    category: 'Observability',
    title: 'High-Availability Cloud Data Platform — Monitoring & Observability',
    img: 'assets/projects/observability.svg',
    flow: ['Services', 'Prometheus', 'Grafana', 'Alerts'],
    desc: 'Contribution to the deployment of a high-availability cloud data platform, with monitoring and observability built on Prometheus and Grafana, and metrics analysis to detect anomalies and anticipate incidents.',
    impact: 'Anomalies spotted from metrics before they turn into incidents',
    tags: ['Prometheus', 'Grafana', 'Cloud', 'Docker', 'Kubernetes', 'Anomaly Detection'],
    year: '2025',
    details: [
      'Contributed to deploying a high-availability cloud data platform.',
      'Set up Prometheus metric collection and Grafana dashboards.',
      'Analyzed metrics to detect anomalies and anticipate incidents.',
      'Defined alert rules for the platform\'s key services.'
    ]
  },
  {
    category: 'Generative AI',
    title: 'NL-to-SQL AI Assistant with Ollama',
    img: 'assets/projects/nl-to-sql.svg',
    flow: ['Question', 'Local LLM', 'SQL', 'Database', 'Answer'],
    desc: 'A natural-language-to-SQL assistant that turns plain-English questions into SQL queries with a locally hosted LLM via Ollama, runs them against a relational database and returns the answer.',
    impact: 'Lets non-technical users query databases in plain English, fully self-hosted',
    tags: ['Python', 'Ollama', 'LLM', 'NL-to-SQL', 'SQL', 'PostgreSQL', 'Prompt Engineering'],
    details: [
      'Gave the LLM the database schema as context to generate correct, dialect-aware SQL.',
      'Validated generated queries (read-only, syntax checks) before execution.',
      'Ran everything locally with Ollama, so no data leaves the machine.',
      'Returned both the SQL and a readable answer to the user.'
    ]
  },
  {
    category: 'Generative AI',
    title: 'RAG Baseline — Technical Document Q&A',
    img: 'assets/projects/rag-baseline.svg',
    flow: ['PDFs', 'Chunks', 'Embeddings', 'FAISS', 'LLM'],
    desc: 'A deliberately simple retrieve-then-answer pipeline: technical PDFs are chunked and embedded into FAISS, and the top-matching passages go to an LLM in a single pass. The baseline the agentic version builds on.',
    impact: 'Grounded answers from technical PDFs with the simplest reliable RAG design',
    tags: ['Python', 'LangChain', 'FAISS', 'HuggingFace', 'FastAPI', 'RAG'],
    details: [
      'Parsed and chunked technical PDFs with overlap to keep context.',
      'Embedded chunks with HuggingFace sentence embeddings and indexed them in FAISS.',
      'Retrieved top-k passages and asked the LLM to answer only from them, citing sources.',
      'Served the pipeline through a FastAPI endpoint.'
    ]
  },
  {
    category: 'Generative AI',
    title: 'Multi-Step RAG Agent for Technical Document Q&A',
    img: 'assets/projects/rag-agent.svg',
    flow: ['Question', 'Agent', 'Retrieve', 'Check', 'Answer'],
    desc: 'The agentic step up from the baseline: a LangChain agent plans, calls a retrieval tool, checks what came back and decides whether to search again before answering — for questions that need several pieces of evidence. Shipped as a Dockerized FastAPI microservice.',
    impact: 'Agentic RAG with tool use, multi-step reasoning and containerized deployment',
    tags: ['Python', 'LangChain', 'FAISS', 'HuggingFace', 'FastAPI', 'Docker', 'Agents'],
    details: [
      'Wrapped vector retrieval as a tool the agent can call several times.',
      'Let the agent reformulate queries and stop once it has enough evidence.',
      'Compared answers against the single-pass baseline on multi-hop questions.',
      'Packaged the service with Docker behind a FastAPI API.'
    ]
  },
  {
    category: 'Generative AI',
    title: 'LLM Fine-Tuning for Domain-Specific NLP',
    img: 'assets/projects/llm-fine-tuning.svg',
    flow: ['Documents', 'Dataset', 'LoRA', 'Model', 'JSON'],
    desc: 'Fine-tuning of pre-trained LLMs with HuggingFace Transformers and LoRA / QLoRA for domain adaptation, and structured information-extraction pipelines from unstructured documents.',
    impact: 'Efficient domain-adapted model producing structured output',
    tags: ['Python', 'HuggingFace', 'LoRA', 'QLoRA', 'PEFT', 'OCR', 'PyTorch'],
    details: [
      'Built an instruction dataset from domain documents (OCR where needed).',
      'Fine-tuned with LoRA / QLoRA to fit training on limited GPU memory.',
      'Constrained outputs to a structured schema for downstream pipelines.',
      'Evaluated the tuned model against the base model on held-out documents.'
    ]
  },
  {
    category: 'Generative AI',
    title: 'LangGraph & RAG Orchestration System',
    img: 'assets/projects/langgraph.svg',
    flow: ['Input', 'LangGraph', 'RAG', 'Agents', 'Report'],
    desc: 'A multi-agent orchestration system using LangGraph for complex AI workflows, with integrated RAG capabilities, automated report generation and cloud deployment.',
    impact: 'Automated end-to-end AI workflow producing structured business reports',
    tags: ['Python', 'LangGraph', 'LangChain', 'RAG', 'FastAPI', 'GCP', 'Docker'],
    details: [
      'Modeled the workflow as a LangGraph state graph with specialized agents.',
      'Plugged RAG retrieval into the agents that need grounding.',
      'Generated structured business reports at the end of the graph.',
      'Deployed the service to the cloud behind a FastAPI API.'
    ]
  },
  {
    category: 'Generative AI',
    title: 'GenAI Drafting Lab — Generating & Evaluating LLM Output',
    img: 'assets/projects/genai-eval.svg',
    flow: ['Source', 'LLM draft', 'Rules', 'LLM judge', 'Score'],
    desc: 'An LLM drafts document sections from public source records, and an evaluation pipeline checks every draft against its source: rule-based checks, a second model as judge, repeated drafts for consistency, and errors planted on purpose to test the checks themselves.',
    impact: 'Drafts checked against their source by an evaluation shown to catch planted errors',
    tags: ['Python', 'LLM Evaluation', 'Prompt Engineering', 'LLM-as-Judge', 'Generative AI'],
    details: [
      'Generated drafts from structured public records with controlled prompts.',
      'Checked each draft with rules (required facts present, no numbers absent from the source).',
      'Used a second model as a judge, and repeated drafts to measure consistency.',
      'Planted errors on purpose to measure how well the checks catch them.'
    ]
  }
];

const EXPERIENCE = [
  {
    date: 'Sep 2026 – Present',
    role: 'Data Engineer',
    company: 'Ministry of the Interior (Province)',
    loc: 'Morocco',
    points: [
      'Centralized data from divisions and departments (Excel files, databases, reports, business applications) into a unified data warehouse.',
      'Built an ELT pipeline MongoDB → PostgreSQL (dlt, dbt, Airflow): layered modeling (staging, intermediate, marts), orchestration and scheduling.'
    ],
    tags: ['dlt', 'dbt', 'Airflow', 'MongoDB', 'PostgreSQL']
  },
  {
    date: 'Feb 2025 – Sep 2026',
    role: 'Data Engineer (Freelance)',
    company: 'Ilyara Sport',
    loc: 'Casablanca, Morocco',
    points: [
      'Built automated data pipelines (Python, SQL); modeled and transformed data with Snowflake and dbt; optimized processing for performance and freshness.',
      'Exploratory analysis and feature engineering (Python, Pandas, SQL) for predictive use cases (performance, engagement).'
    ],
    tags: ['Python', 'SQL', 'Snowflake', 'dbt', 'Pandas']
  },
  {
    date: 'Mar 2025 – Sep 2025',
    role: 'Cloud Data Engineer Intern',
    company: 'INEOS Tech Forward',
    loc: 'Morocco',
    points: [
      'Contributed to deploying a high-availability cloud data platform.',
      'Set up monitoring and observability (Prometheus, Grafana) and analyzed metrics to detect anomalies and anticipate incidents.'
    ],
    tags: ['Cloud', 'Prometheus', 'Grafana', 'Observability']
  }
];

const ROLES = ['Data Engineer', 'Azure Databricks Engineer', 'Lakehouse Architect', 'AI & LLM Engineer'];

/* ============ HELPERS ============ */
const $ = (s, el = document) => el.querySelector(s);
const esc = (s) => String(s).replace(/[&<>"]/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
const tagsHtml = (list, max = Infinity) => {
  const shown = list.slice(0, max).map((t) => `<span class="tag">${esc(t)}</span>`).join('');
  const rest = list.length - max;
  return shown + (rest > 0 ? `<span class="tag more">+${rest}</span>` : '');
};
const coverHtml = (p) => `
  <div class="cover${p.img ? ' has-img' : ''}" style="background:${GRADIENTS[p.category]}">
    <span class="cover-label">${esc(p.category)}</span>
    ${p.img
      ? `<img class="cover-img" src="${esc(p.img)}" alt="${esc(p.title)} illustration" loading="lazy" />`
      : `<div class="cover-flow">${p.flow.map((n) => `<span class="cover-node">${esc(n)}</span>`).join('<span class="cover-arrow">→</span>')}</div>`}
  </div>`;
const IMPACT_ICON = '<svg viewBox="0 0 24 24" width="15" height="15" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"><path d="M22 12h-4l-3 9L9 3l-3 9H2"/></svg>';

/* ============ RENDER ============ */
function renderSkills() {
  $('#skillsGrid').innerHTML = SKILLS.map((s) => `
    <div class="skill-card reveal">
      <div class="skill-head"><div class="skill-ico">${s.icon}</div><h3>${esc(s.title)}</h3></div>
      <div class="tags" data-all='${esc(JSON.stringify(s.items))}'>${tagsHtml(s.items, 8)}</div>
    </div>`).join('');
  document.querySelectorAll('#skillsGrid .tag.more').forEach((m) =>
    m.addEventListener('click', () => {
      const box = m.parentElement;
      box.innerHTML = tagsHtml(JSON.parse(box.dataset.all));
    })
  );
}

function renderProjects() {
  const cats = ['All', ...new Set(PROJECTS.map((p) => p.category))];
  $('#filters').innerHTML = cats.map((c, i) => `<button class="filter${i === 0 ? ' active' : ''}" data-cat="${esc(c)}">${esc(c)}</button>`).join('');
  $('#projectsGrid').innerHTML = PROJECTS.map((p, i) => `
    <article class="project reveal" data-cat="${esc(p.category)}" data-i="${i}" tabindex="0">
      ${coverHtml(p)}
      <div class="project-body">
        <h3>${esc(p.title)}</h3>
        <p class="project-desc">${esc(p.desc)}</p>
        <div class="impact">${IMPACT_ICON}<span>${esc(p.impact)}</span></div>
        <div class="tags">${tagsHtml(p.tags, 5)}</div>
        <div class="project-foot">
          <a class="mini-btn" href="https://github.com/nihalnouha" target="_blank" rel="noopener" onclick="event.stopPropagation()">Code on request</a>
          <button class="mini-btn primary">Details →</button>
        </div>
      </div>
    </article>`).join('');

  $('#filters').addEventListener('click', (e) => {
    const b = e.target.closest('.filter');
    if (!b) return;
    document.querySelectorAll('.filter').forEach((f) => f.classList.toggle('active', f === b));
    document.querySelectorAll('.project').forEach((p) => {
      p.classList.toggle('hide', b.dataset.cat !== 'All' && p.dataset.cat !== b.dataset.cat);
    });
  });
  $('#projectsGrid').addEventListener('click', (e) => {
    const card = e.target.closest('.project');
    if (card) openModal(PROJECTS[card.dataset.i]);
  });
  $('#projectsGrid').addEventListener('keydown', (e) => {
    const card = e.target.closest('.project');
    if (card && (e.key === 'Enter' || e.key === ' ')) { e.preventDefault(); openModal(PROJECTS[card.dataset.i]); }
  });
}

function renderTimeline() {
  $('#timeline').innerHTML = EXPERIENCE.map((x) => `
    <div class="tl-item reveal">
      <div class="tl-card">
        <div class="tl-date">${esc(x.date)}</div>
        <h3>${esc(x.role)}</h3>
        <div class="tl-company">${esc(x.company)}</div>
        <div class="tl-loc">${esc(x.loc)}</div>
        <ul>${x.points.map((p) => `<li>${esc(p)}</li>`).join('')}</ul>
        <div class="tags">${tagsHtml(x.tags)}</div>
      </div>
    </div>`).join('');
}

/* ============ MODAL ============ */
const modal = $('#modal');
function openModal(p) {
  $('#modalBody').innerHTML = `
    ${coverHtml(p)}
    <div class="modal-content">
      <h3 id="modalTitle">${esc(p.title)}</h3>
      <p>${esc(p.desc)}</p>
      <h4>Impact</h4>
      <div class="impact">${IMPACT_ICON}<span>${esc(p.impact)}</span></div>
      <h4>What I built</h4>
      <ul>${p.details.map((d) => `<li>${esc(d)}</li>`).join('')}</ul>
      <h4>Tech stack</h4>
      <div class="tags">${tagsHtml(p.tags)}</div>
    </div>`;
  modal.classList.add('open');
  modal.setAttribute('aria-hidden', 'false');
  document.body.style.overflow = 'hidden';
}
function closeModal() {
  modal.classList.remove('open');
  modal.setAttribute('aria-hidden', 'true');
  document.body.style.overflow = '';
}
modal.addEventListener('click', (e) => { if (e.target.closest('[data-close]')) closeModal(); });
document.addEventListener('keydown', (e) => { if (e.key === 'Escape') closeModal(); });

/* ============ TYPING ============ */
function typeLoop() {
  const el = $('#typed');
  let r = 0, c = 0, del = false;
  (function tick() {
    const word = ROLES[r];
    c += del ? -1 : 1;
    el.textContent = word.slice(0, c);
    let wait = del ? 45 : 90;
    if (!del && c === word.length) { wait = 1800; del = true; }
    else if (del && c === 0) { del = false; r = (r + 1) % ROLES.length; wait = 350; }
    setTimeout(tick, wait);
  })();
}

/* ============ NAV / THEME / REVEAL ============ */
function setupNav() {
  const nav = $('#nav');
  const links = [...document.querySelectorAll('.nav-links a')];
  const sections = links.map((a) => document.querySelector(a.getAttribute('href')));
  const onScroll = () => {
    nav.classList.toggle('scrolled', window.scrollY > 10);
    const y = window.scrollY + 120;
    let current = -1;
    sections.forEach((s, i) => { if (s && s.offsetTop <= y) current = i; });
    links.forEach((a, i) => a.classList.toggle('active', i === current));
  };
  window.addEventListener('scroll', onScroll, { passive: true });
  onScroll();

  $('#menuBtn').addEventListener('click', () => $('#navLinks').classList.toggle('open'));
  links.forEach((a) => a.addEventListener('click', () => $('#navLinks').classList.remove('open')));

  $('#themeToggle').addEventListener('click', () => {
    const next = document.documentElement.getAttribute('data-theme') === 'dark' ? 'light' : 'dark';
    document.documentElement.setAttribute('data-theme', next);
    try { localStorage.setItem('theme', next); } catch (err) {}
  });
}

function setupReveal() {
  const io = new IntersectionObserver((entries) => {
    entries.forEach((e) => { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); } });
  }, { threshold: 0.08 });
  document.querySelectorAll('.reveal').forEach((el) => io.observe(el));
}

function setupForm() {
  $('#contactForm').addEventListener('submit', (e) => {
    e.preventDefault();
    const f = new FormData(e.target);
    const body = `${f.get('message')}\n\n— ${f.get('name')} (${f.get('email')})`;
    window.location.href = `mailto:elhaounouhaila@gmail.com?subject=${encodeURIComponent(f.get('subject'))}&body=${encodeURIComponent(body)}`;
  });
}

renderSkills();
renderProjects();
renderTimeline();
setupNav();
setupReveal();
setupForm();
typeLoop();
$('#year').textContent = new Date().getFullYear();
