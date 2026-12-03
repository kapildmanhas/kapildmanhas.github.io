# Interactive courses listed on courses.html. A course appears here once its files are built into courses/SLUG/.
import json, subprocess, os
COURSES = [
 dict(slug='dsge', title='DSGE Daily', book='DSGE Modelling: A Primer', c='#1c4e80',
      d='Dynamic stochastic general equilibrium modelling from difference equations to HANK: households and firms, growth, dynamic programming, asset pricing, RBC and New Keynesian models, optimal policy, open-economy and financial frictions, solution and estimation methods, heterogeneous agents.',
      content='/home/claude/web/content'),
 dict(slug='corpfin', title='Information, Incentives and Corporate Finance', book='Information, Incentives and Corporate Finance', c='#5c4a12',
      d='Expected utility and risk, Bayesian games, adverse selection, signalling and screening, moral hazard, incomplete contracts, mechanism design and auctions, applied to capital structure, financing constraints, bankruptcy and the bank lending channel.',
      content='/home/claude/courses/corpfin/content'),
 dict(slug='climate', title='Climate Risk, Valuation, and Investing', book='Climate Risk, Valuation, and Investing', c='#24573a',
      d='The climate system and carbon budgets, physical and transition risk, regulation and carbon markets, transition finance, climate-adjusted valuation of equity, credit, sovereigns and alternatives, portfolio construction and stewardship.',
      content='/home/claude/courses/climate/content'),
 dict(slug='entfin', title='Entrepreneurial Finance', book='Entrepreneurial Finance: A Primer', c='#8a3b12',
      d='Valuing early-stage ideas, sources of finance, the venture capital model and VC method, fundraising, term sheets, control rights, late-stage financing, exits and the private equity industry.',
      content='/home/claude/courses/entfin/content'),
 dict(slug='intlecon', title='International Economics', book='International Economics: Trade, Macroeconomics and Finance', c='#0e4d64',
      d='Ricardian, factor-proportions and new trade theory, gravity, offshoring and geography, trade policy and the frontiers of trade, the intertemporal open economy, exchange rates, capital flows, crises, sovereign debt and international macroeconomic policy.',
      content='/home/claude/courses/intlecon/content'),
 dict(slug='digital', title='The Digital Economy: Data, Platforms and AI', book='The Digital Economy and Digital Economy, Data and AI', c='#1d3557',
      d='Falling digital costs, pricing information goods, price discrimination and bundling, network effects and two-sided platforms, antitrust and the DMA, data, machine learning and experiments, privacy and AI, search and reputation, auctions and advertising, e-commerce and media, the gig economy, FinTech and crypto, generative AI, intellectual property, cybersecurity and digital trade.',
      content='/home/claude/courses/digital/content'),
 dict(slug='mathecon', title='Mathematics for Economic Theory', book='Mathematics for Economic Theory: A Primer', c='#4a1f3d',
      d='Logic and proof, the real numbers, metric spaces, compactness and sequences, series and continuity, function and vector spaces, linear algebra, differentiation, the inverse and implicit function theorems, optimisation with Lagrange and KKT, convexity and concavity, separation theorems, correspondences and the maximum theorem, and fixed-point theorems with existence of equilibrium.',
      content='/home/claude/courses/mathecon/content'),
 dict(slug='probstat', title='Probability and Statistics', book='A Primer on Probability and Statistics', c='#3d405b',
      d='Describing data, probability spaces and counting, integration and measure, random variables, expectation and moments, special distributions, functions of random variables, stochastic processes and limit theorems, sampling distributions, estimation, and hypothesis testing.',
      content='/home/claude/courses/probstat/content'),
 dict(slug='econometrics', title='Econometrics: A Doctoral Course', book='Econometrics: A Doctoral Course in Two Semesters', c='#264653',
      d='Probability and least squares, multiple regression in matrix form, inference and robust standard errors, GLS and specification, instrumental variables, maximum likelihood and GMM, time series, unit roots and VARs, cointegration, GARCH and panels, limited dependent variables and causal inference, and nonparametrics, the bootstrap, quantile and Bayesian methods.',
      content='/home/claude/courses/econometrics/content'),
]
def live():
    out = []
    for c in COURSES:
        if not os.path.exists(f'/home/claude/site/course-{c["slug"]}.html'): continue
        n = json.loads(subprocess.run(['node', '/home/claude/courses/count.js', c['content']], capture_output=True, text=True).stdout)
        cj = f'/home/claude/courses/{c["slug"]}/course.json'
        if os.path.exists(cj):
            cfg = json.load(open(cj)); n['weeks'] = len(cfg['weeks']); n['price'] = cfg.get('price') or json.load(open('/home/claude/courses/prices.json')).get(c['slug'], 299); n['free'] = cfg.get('free', 2)
        out.append(dict(c, **n))
    return out
