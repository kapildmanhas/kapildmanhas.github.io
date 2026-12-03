# All books shown on the website. Edit here, then run: python3 build.py
COURSE = 'course-dsge.html'
BSE = ('Independent lecture notes structured around the syllabus of the Barcelona School of Economics Executive Education course of the same name; '
       'not official BSE course material.')

BOOKS = [
 ('Macroeconomics', [
  dict(t='Macroeconomics', sub='Growth, Fluctuations, Money, Finance, and Policy', pages='1,448 pages', lvl='Advanced undergraduate', c='#0f2a47',
       d='Modern macroeconomics from first principles: the long run of capital accumulation and ideas; the foundations of consumption, investment, labour markets, fiscal policy and money; the short-run dynamics of inflation, unemployment and stabilisation policy; the open economy; and the financial system.'),
  dict(t='Graduate Macroeconomics: A Primer', sub='Theory, Evidence and Computation', pages='457 pages', lvl='Graduate', c='#16395f',
       d='A first-year graduate course: growth and the Ramsey–Cass–Koopmans model, recursive methods, consumption and asset pricing, search and unemployment, business cycles, monetary and fiscal policy, and the computation and estimation of dynamic models.'),
  dict(t='DSGE Modelling: A Primer', sub='From difference equations to HANK', pages='895 pages', lvl='Graduate', c='#1c4e80',
       d='Dynamic stochastic general equilibrium modelling: the toolkit, households and firms, growth, dynamic programming, asset pricing, RBC and New Keynesian models, optimal policy, open-economy and financial frictions, solution and estimation methods, heterogeneous agents and HANK. Companion to the free DSGE Daily course.',
       link=(COURSE, 'Open the DSGE Daily course')),
  dict(t='Dynamic Macroeconomics: A Case-Based Approach', sub='From the Great Depression to Climate Change', pages='451 pages', lvl='Graduate', c='#7a2e1f',
       d='Dynamic macroeconomics taught through historical episodes, from the Great Depression and the oil shocks to the Volcker disinflation, the Great Recession and climate change, across macroeconomics, macro-finance, corporate finance and climate.'),
  dict(t='New Keynesian DSGE Models', sub='The Canonical Model and Its Variants · Lecture notes for MRes and PhD macroeconomics', pages='910 pages', lvl='MRes and PhD', c='#2f4858',
       d='Derivations, intuition and policy for the New Keynesian model and its variants: Calvo pricing and the three-equation model, determinacy, optimal policy, sticky wages, Smets–Wouters, the open economy, the zero lower bound, financial frictions, search, TANK and HANK, fiscal multipliers, and solution and Bayesian estimation.'),
 ]),
 ('Money and central banking', [
  dict(t='Money, Monetary Policy and Central Banking: A Primer', sub='Theory, Evidence, Computation and Practice', pages='469 pages', lvl='Graduate', c='#5c3d1e',
       d='Why money has value, banks and payments, inflation and seigniorage, New Keynesian policy, credibility, the fiscal theory of the price level, the lower bound, operating frameworks, the lender of last resort, the Reserve Bank of India, and CBDCs and stablecoins.'),
  dict(t='The Future of Money and Payments: A Primer', sub='Money, payments and their digital future', pages='264 pages', lvl='Advanced undergraduate', c='#1f5c4a',
       d='Money and payment systems, central bank digital currencies, stablecoins and the economics of digital payments.'),
 ]),
 ('Banking and finance', [
  dict(t='Banking Economics', sub='Theory, Evidence, and Policy of Financial Intermediation', pages='882 pages', lvl='PhD', c='#0e3a5c',
       d='Why banks fund illiquid loans with demandable deposits, why they are exposed to interest rates and fail together, how they transmit monetary policy and how they should be regulated: from Diamond–Dybvig, Diamond–Rajan and Holmström–Tirole to the deposits channel, bank interest-rate risk, networks and contagion, and optimal capital regulation.'),
  dict(t='Banking, Contracts and Financial Intermediation', sub='A Doctoral Course in Five Books', pages='564 pages', lvl='PhD', c='#3b2f63',
       d='Five books forming a doctoral sequence: the economics of contracts; the theory of intermediation, runs and regulation; empirical methods of banking research applied to sustainable finance; banks in macro-finance and monetary transmission; and the frontier in money, payments and green finance.'),
  dict(t='Information, Incentives and Corporate Finance', sub='Uncertainty, Contracts and the Financing of Firms', pages='812 pages', lvl='PhD', c='#5c4a12',
       d='Expected utility, Bayesian games, signalling and screening, moral hazard, incomplete contracts and mechanism design, applied to corporate finance: Modigliani–Miller, debt overhang, the pecking order, financing constraints, bankruptcy and the bank lending channel.'),
  dict(t='Climate Risk, Valuation, and Investing', sub='Theory, Methods, and Applications for MRes and PhD Students', pages='762 pages', lvl='MRes and PhD', c='#24573a',
       d='Climate finance from first principles to frontier research: the physics of the climate system and carbon budgets, and the tools to measure, price and manage physical and transition risk across equity, corporate and sovereign debt and private markets, with quantitative case studies.'),
  dict(t='Entrepreneurial Finance: A Primer', sub='From the first idea to the exit', pages='181 pages', lvl='Master’s', c='#8a3b12',
       d='Startup valuation, the financing menu, the VC method, term sheets and liquidation waterfalls, control rights, late-stage financing, IPOs and acquisitions, and the private equity industry, seen from both sides of the table.'),
 ]),
 ('International economics', [
  dict(t='International Economics: Trade, Macroeconomics and Finance', sub='Volume I: International Trade · Volume II in draft', pages='706 pages (Vol. I)', lvl='Graduate', c='#0e4d64',
       d='International trade, open-economy macroeconomics and international finance, with solved examples throughout. Portions are adapted from MIT OpenCourseWare 14.581 International Economics I (Spring 2013) under a CC BY-NC-SA 4.0 licence; distributed for non-commercial educational use.'),
  dict(t='International Trade: Theory, Derivations and Evidence', sub='A study text built on MIT 14.581', pages='231 pages', lvl='Graduate', c='#2c5f2d',
       d='A self-study text built on the MIT OpenCourseWare course 14.581 International Economics I (Arnaud Costinot and Dave Donaldson, Spring 2013), expanded and annotated with step-by-step derivations, empirical spotlights and nearly two hundred worked examples and exercises. CC BY-NC-SA; non-commercial educational use.'),
 ]),
 ('Mathematics, statistics and econometrics', [
  dict(t='Mathematics for Economic Theory: A Primer', sub='From Sets to Fixed Points', pages='1,306 pages', lvl='Graduate', c='#4a1f3d',
       d='Topology, analysis, linear algebra, convexity and optimisation for economic theory, built up from sets and proofs to fixed-point theorems.'),
  dict(t='A Primer on Probability and Statistics', sub='From Events and Measures to Estimation and Testing', pages='383 pages', lvl='Graduate', c='#3d405b',
       d='Probability spaces, random variables, expectation, special distributions, limit theorems, sampling, estimation and hypothesis testing.'),
  dict(t='Econometrics: A Doctoral Course in Two Semesters', sub='From probability and least squares to causal inference', pages='248 pages', lvl='PhD', c='#264653',
       d='Probability, estimation, asymptotics, regression, inference, IV, maximum likelihood and GMM; then time series, panel data, limited dependent variables, causal inference, nonparametrics, the bootstrap, and quantile and Bayesian methods, every result derived first without and then with matrices.'),
  dict(t='Panel Data Econometrics', sub='Theory, Derivations, Worked Problems and Applications in Stata, R and Python', pages='1,658 pages', lvl='MRes and PhD', c='#1b4332',
       d='Fixed effects, first differences, random effects, Hausman, Mundlak and Chamberlain, cluster-robust and bootstrap inference, multi-way effects, unbalanced panels and panel IV, with applications in Stata, R and Python.'),
 ]),
 ('Lecture notes in econometrics', [
  dict(t='Nonparametric Methods and Distributional Analysis: A Primer', sub='Kernels, Local Regression, Quantile Regression and Quantile Treatment Effects', pages='410 pages', lvl='Graduate', c='#4a3b2a', d='Study notes on kernel density and regression estimation, local polynomial and local linear methods, regression discontinuity, quantile regression, recentered influence functions, distributional decompositions and quantile treatment effects. Companion study notes to the Barcelona School of Economics course 25P042, Topics in Applied Econometrics; not official BSE course material.'),
  dict(t='Bayesian Macroeconometrics', sub='Bayesian VARs, Time-Varying Parameters, Stochastic Volatility, Large Models and Density Forecasting', pages='434 pages', lvl='PhD', c='#2a3d66', d='Lecture notes with complete derivations, worked examples, exercises and MATLAB implementations. ' + BSE),
  dict(t='Identifying Dynamic Causal Effects in Macroeconomics', sub='Structural VARs, Dynamic Factor Models, External Instruments, LP-IV and Nonlinear Models', pages='391 pages', lvl='PhD', c='#5a2a27', d='Representations, identification and inference, with complete derivations, worked examples, exercises and MATLAB implementations. ' + BSE),
  dict(t='Local Projections in Macroeconomics', sub='Estimation, Inference, Identification and Extensions', pages='263 pages', lvl='PhD', c='#34495e', d='HAC and lag-augmented inference, LP-IV, state dependence, panel local projections, Kitagawa–Oaxaca–Blinder decompositions, and smooth, Bayesian and time-varying local projections. ' + BSE),
  dict(t='Nowcasting and Forecasting with High-Frequency Real-Time Data', sub='Mixed Frequencies, State Space and the Data Flow', pages='127 pages', lvl='PhD', c='#3a5a40', d='Real-time data and revisions, bridge equations, MIDAS, the Kalman filter, dynamic factor models, news, trackers, turning points and machine learning. ' + BSE),
  dict(t='Introduction to Forecasting with Machine Learning', sub='From Linear Benchmarks to Trees, Kernels and Neural Networks', pages='213 pages', lvl='PhD', c='#6b2d5c', d='Evaluation, shrinkage, factors, forests, boosting, Gaussian processes, deep learning, density forecasts, interpretability and text. ' + BSE),
 ]),
 ('Languages', [
  dict(t='Saṃskṛtam: Sanskrit from Zero to Advanced', sub='A complete course in forty chapters', pages='235 pages', lvl='Beginner to advanced', c='#8c3b12', d='Sanskrit from the first letter of Devanagari to reading the Bhagavad Gītā, Kālidāsa and the Upaniṣads in the original: grammar explained clearly, essential vocabulary, dialogues, readings, verb tables, a glossary and hundreds of exercises with answers, in five levels.'),
 ]),
 ('The digital economy', [
  dict(t='Digital Economy, Data and AI', sub='Platforms · Analytics · AI · FinTech · Intellectual Property', pages='456 pages', lvl='Master’s', c='#1d3557',
       d='A complete master’s course on the economics of the digital economy, with graphs drawn from the underlying equations, worked examples and fully solved exercises.'),
  dict(t='The Digital Economy', sub='Theory, Evidence, Market Design and Regulation · Graduate and PhD lecture notes', pages='369 pages', lvl='Graduate and PhD', c='#403d58',
       d='Pricing of information goods, price discrimination and bundling, network effects and two-sided platforms, antitrust, data and privacy, and the design and regulation of digital markets, combining models with the evidence that tests them.'),
 ]),
]
N_BOOKS = sum(len(b) for _, b in BOOKS)

def cover(b):
    return (f'<div class="cover" style="--c:{b["c"]}"><span class="cv-au">Kapil D. Manhas</span>'
            f'<span class="cv-t">{b["t"]}</span><span class="cv-rule"></span></div>')

def book_card(b):
    link = f'<div class="btns"><a class="btn ghost" href="{b["link"][0]}">{b["link"][1]}</a></div>' if b.get('link') else ''
    return (f'<article class="book">{cover(b)}<div><p class="kicker">Book / Lecture notes · {b["lvl"]} · {b["pages"]}</p><h3>{b["t"]}</h3>'
            f'<p class="bsub">{b["sub"]}</p><p>{b["d"]}</p>{link}</div></article>')

def shelf():
    return '<div class="shelf">' + ''.join(f'<a class="shelfbook" href="books.html#b{gi}" title="{bk["t"]}">{cover(bk)}</a>'
                                          for gi, (g, bs) in enumerate(BOOKS) for bk in bs) + '</div>'

def books_page():
    idx = ''.join(f'<a href="#b{i}">{g}</a>' for i, (g, _) in enumerate(BOOKS))
    groups = ''.join(f'<div class="areahead" id="b{i}"><h2>{g}</h2><span>{len(bs)}</span></div><div class="books">'
                     + ''.join(book_card(b) for b in bs) + '</div>' for i, (g, bs) in enumerate(BOOKS))
    return f'''<div class="pagehead"><div class="wrap"><p class="eyebrow">Textbooks and lecture notes</p><h1>Textbooks and Lecture Notes</h1><p>{N_BOOKS} textbooks, primers and doctoral lecture notes in macroeconomics, money and central banking, banking and finance, international economics, mathematics and econometrics, and the digital economy, each with worked examples and solved exercises.</p></div></div>
<section style="padding-top:40px"><div class="wrap">
  <nav class="tindex noprint">{idx}</nav>
  {groups}
</div></section>'''
