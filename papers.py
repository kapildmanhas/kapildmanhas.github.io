# All papers shown on the website. Edit titles/abstracts here, then run: python3 build.py
# area: research-area key (see AREAS in build.py).
PAPERS = [('Work in progress',
  [{'t': 'When Google Changes the Measure: The Reliability of Google Trends around India’s Demonetization and Lockdown',
    'co': 'with Manoj Bhatt',
    'note': 'Revised and extended version of the paper presented at the 2nd SEBI–NISM International Conference (2021)',
    'ab': 'Google Trends is widely used to measure how economies respond to shocks, especially where official data are sparse. We test its reliability around India’s demonetization of November 2016 '
          'and COVID-19 lockdown of March 2020, using 34 queries downloaded directly from Google and official output, price and labour-market series. We show that the standard comparison with the '
          'previous year attributes to an event almost all of an unrelated change that begins just before it, including a change in how Google classifies searches. Downloads made on the same day '
          'agree closely, but four of eight estimates from an earlier download are not reproduced in both sign and size. Two topics, Employment and Naukri.com, fall to zero from the week before '
          'demonetization while the corresponding search terms do not, an artefact that the comparison reads as a fall of 4.3 standard deviations. The pre-event gap is not flat for any of the 34 '
          'queries around demonetization and for 30 around the lockdown. Job searches date the lockdown’s labour-market shock correctly, but state search responses are not significantly correlated '
          'with state official responses. Output growth broke in late 2018 and early 2019, before the labour market.',
    'area': 'markets'},
   {'t': 'Monetary Policy, Innovation and Environmental Expenditure: Evidence from Indian Firms',
    'co': 'with Saskia ter Ellen and Jan Willem van den End',
    'note': '',
    'ab': 'We study how monetary policy shocks affect firms’ innovation, measured by research and development (R&amp;D) and environmental expenditure. Using the high-frequency monetary policy shocks '
          'for the Reserve Bank of India of Lakdawala and Sengupta (2025) and data on 7,500 listed Indian non-financial firms over 2003–2025, we find that both types of expenditure are lower one '
          'year after a contractionary shock: environmental expenditure falls about 28 per cent and R&amp;D expenditure 10 per cent per 100 basis points, or about 9 and 3 per cent after a surprise '
          'of one standard deviation (31 basis points). The R&amp;D response reflects mainly news about the future path of policy rates and is concentrated among mid-sized firms, whereas the largest '
          'firms, which account for most corporate R&amp;D, respond less. Firms with a higher share of bank debt reduce R&amp;D less. We find no evidence that environmental expenditure responds less '
          'in the more tightly regulated industries. Weighting each announcement by the share of the fiscal year that remains after it brings more of the decline into the year of the shock and '
          'enlarges the two-year loss of R&amp;D. A narrative shock built from press expectations on the same announcement dates confirms the decline in R&amp;D in all four dynamic estimators and '
          'that in environmental expenditure in three of them.'},
   {'t': 'The Local Costs of Armed Conflict in Jammu and Kashmir Are Harder to Measure Than They Seem',
    'co': '',
    'note': '',
    'ab': 'Armed conflict is thought to harm many parts of development at once, yet estimates often rest on one conflict data source and one design. I relate conflict deaths to fourteen '
          'pre-specified outcomes in the 22 districts of Jammu and Kashmir, India, in 2000–2026. Deaths come from two separately coded sources: a news-based compilation (SATP) and the UCDP '
          'Georeferenced Event Dataset. Most estimated effects are not significant. Some nulls are tight: with 95 percent confidence, a typical rise in a district’s violence changes bank deposits by '
          '−1.0 to 2.1 percent. Those for new firms and schools are not. Three pre-specified effects stand out; all are fragile. For a typical rise, the share of rural roads finished within three '
          'years falls by 3.9 percentage points, from 46 percent; this holds without militant deaths, not with district-specific trends. Credit falls by 4.7 percent with both sources (p = 0.025 and '
          '0.056), but not without militant deaths or with trends. Valley tourism falls with violence in the news-based and official series, not significantly in the event data. Credit in '
          'neighbouring districts rises a year before the violence: not a spillover. The measurable local effects of conflict here are small or not robust.'},
   {'t': 'Did Money Follow the Moving Capital of Jammu and Kashmir?',
    'co': '',
    'note': '',
    'ab': 'For about 150 years, Jammu and Kashmir’s government moved twice a year between Srinagar and Jammu. The High Court questioned its cost of at least INR 200 crore a year. The practice ended '
          'in 2021 and resumed in November 2025, defended as good for Jammu’s economy. When the capital moved, did money move with it? Banks count money where the account is kept, not where it is '
          'spent, so deposits move only if employees move accounts or local sellers keep the money. Deposits for every Indian district, 2004–2026, show no sign of either. While the capital moved, '
          'the summer rise in Srinagar’s deposits relative to Jammu’s was 1.1 percent larger than after it stopped; 41 percent of district pairs elsewhere in India show a change at least as large. '
          'The 95 percent confidence interval rules out relocated balances above INR 787 crore, 0.6 percent of the region’s deposits. Pilgrim and tourist controls do not change this. Spending may '
          'have moved: Srinagar’s summer premium in air travel, and in the number of digital payments in 2018, was larger in move years. Neither survives correction for multiple testing. Any '
          'economic case for the move must rest on spending, not on bank balances.'},
   {'t': 'Terrain Explains Only Part of Why Hill Roads Cost More: Evidence from India',
    'co': '',
    'note': '',
    'ab': 'Hill regions are thought to pay more for infrastructure because of terrain. India’s rural roads programme builds similar roads under common rules in every state, allowing a test. Using '
          '162,745 road works, I separate the part of each road’s cost per kilometre that terrain predicts from the rest. Of the variation in cost left after year, surface, type and length, terrain '
          'accounts for about 3 percent and state differences for about 21 percent. Across states, it explains 16 to 48 percent of the variation in cost levels. I had predicted less than a quarter; '
          'with road weights, that prediction failed. Roads in Jammu and Kashmir, the Himalayan state with the largest premium, cost 56 percent more per kilometre than similar roads in Himachal '
          'Pradesh, an equally rugged neighbour, and 65 percent more within 25 kilometres of their border. Jammu and Kashmir paid more per recorded unit of work, such as 52 percent more per drainage '
          'work, and built more protection works. Controlling for measured slope, rainfall and landslide exposure leaves the gap unchanged; conflict is unrelated to cost. The gap fell from 103 to 21 '
          'percent, mostly after a 2015 change in funding shares; this timing is only suggestive.'},
   {'t': 'Internet Shutdowns and Banking: Evidence from Jammu and Kashmir',
    'co': '',
    'note': '',
    'ab': 'Modern banking depends on the internet. Governments sometimes have to shut down the internet, and such shutdowns can disrupt banking. This paper studies the impact on banking of the '
          'internet shutdown in Jammu and Kashmir from August 2019 to February 2021, one of the longest on record. Using official banking data, I compare Jammu and Kashmir with other Indian states, '
          'and the Kashmir Valley with the Jammu division. Account growth slowed sharply: in the year to March 2020, the number of deposit accounts grew by about 2 percent, against about 6 percent a '
          'year in 2017–19, a sharper slowdown than in any of 22 comparison states. Deposits, credit and branches, however, showed no clear change. In the Kashmir Valley, where phone calls, text '
          'messages and normal banking were also disrupted for one to five months, deposits fell about 4 percent behind the Jammu division’s, mostly in July–September 2019, when branches barely '
          'functioned for several weeks. The Valley fell behind by a similar amount during the unrest of 2016, when there was no communications blackout. The clearest cost of the shutdown is '
          'therefore slower account growth, not lost deposits.'},
   {'t': 'More Companies, Not More Industry: Evidence from Jammu and Kashmir',
    'co': '',
    'note': '',
    'ab': 'A rising number of new companies is often read as a sign that a region is industrialising. After 2019, India ended the special constitutional status of Jammu and Kashmir, opened its land '
          'market to buyers from the rest of the country and launched an industrial incentive scheme. I compare every company registered there in 2016–2023, and bank credit by borrower occupation to '
          '2026, with 20 other states. New companies per person more than doubled. Relative to comparison states, the change after the reforms ranges from 12 percent lower to 58 percent higher, '
          'depending on the comparison, and is not statistically robust. New manufacturing companies rose 63 percent relative to comparison states, but other new companies rose almost as much. The '
          'mix did not shift toward land- or capital-intensive activities: under four definitions, these grew 6 to 17 percent less than other companies, never significantly. By paid-up capital, '
          'gains were clearest among the smallest companies. Industrial credit, industrial loan accounts and credit per account did not change measurably. In a model of firm entry, this pattern fits '
          'a fall in costs common to all firms better than cheaper land. More companies did not mean a measurable shift toward industry.'},
   {'t': 'Who Keeps Lending When Shocks Hit? Evidence from Jammu and Kashmir',
    'co': '',
    'note': '',
    'ab': 'When violence or a disaster strikes a region, firms and households need their banks most. This paper asks which banks keep lending: a regional bank with deep local ties, or national banks '
          'that can draw on funds from elsewhere. I study Jammu and Kashmir, where a bank majority-owned by the region’s governments provides about 59 percent of commercial bank credit, alongside '
          'national public-sector banks. I first compile a dated, sourced series of the region’s shocks from 1988 to 2026. Using official bank data for 2010–2026, I then compare the credit growth of '
          'lenders in the same district, sector and year. After violence, and after the floods of September 2014, the regional bank’s credit grew at about the same rate as that of the national '
          'public-sector banks. The data rule out a relative fall of more than about 8 percent in the flood year. Elsewhere in India, in districts hit by extreme rainfall, private banks’ credit grew '
          'about 8 percent less than public-sector banks’ credit when weighted by credit volume. With equal weights the gap is about 1 percent and not significant. A simple model shows when a '
          'regional bank should lend more or less after a local shock.'},
   {'t': 'When Should Oil Importers Smooth Fuel Prices?',
    'co': '',
    'note': '',
    'ab': 'Many oil-importing emerging economies keep world oil prices from reaching retail fuel prices. I ask when this is optimal and how it should interact with monetary policy. In a small open '
          'economy with hand-to-mouth households, the optimal insulation of the retail price trades off insurance for these households against the distortion and fiscal cost of the price wedge, and '
          'its value rises with the square of their fuel budget share. Fuel and monetary policy are separable when hand-to-mouth income is acyclical, while strict headline-inflation targeting '
          'creates a separate motive to smooth. I then estimate an open-economy New Keynesian model of India in which firms buy energy at wholesale and households at retail prices. Deregulation made '
          'wholesale prices follow world prices but left retail smoothing unchanged. For petrol and diesel, insurance justifies far less smoothing than India practises, and smoothing does not '
          'relieve monetary policy.'},
   {'t': 'Measuring Stress in Indian Money Markets: A Dynamic Factor Approach',
    'co': '',
    'note': '',
    'ab': 'I build a weekly index of money market stress for India, 2006–2026, following Carpenter et al. (2014). In Indian data a single common factor of money market spreads measures system '
          'liquidity rather than stress, so I estimate separate dislocation and liquidity factors. A three-state Markov-switching model dates extreme stress to 2007, late 2008 and 2013; the 2018 '
          'non-bank credit event and the 2023–24 liquidity deficit do not register. Interbank stress passes through to certificate of deposit spreads, mainly in 2008, but not to commercial paper '
          'spreads, which instead track mutual fund debt selling and liquidity.'},
   {'t': 'Financing the Next Stage: Export Earnings, Entrenchment, and Development Transitions in India and Large Emerging Economies',
    'co': '',
    'note': '',
    'ab': 'Why does a successful development strategy sometimes finance its own successor and sometimes build the coalition that blocks it? I develop a dynamic political-economy model in which an '
          'incumbent strategy generates three stocks at once: transferable capabilities, which accrue with learning time; a fund of foreign exchange for the next stage, which accrues with export '
          'earnings; and the political influence of incumbents, which also accrues with earnings. The transition to the next stage requires both financing and political acceptance. The model yields '
          'a closed-form characterisation of the transition date and four main results, among others. First, the set of export-earnings levels at which the transition occurs as soon as it is '
          'financeable is an interval: export success accelerates the transition up to a threshold and then delays or prevents it. Second, the threshold rises with transferable learning, with the '
          'state’s capture of earnings, and with the portability of incumbents’ assets into the next stage, and falls with the concentration of rents. Third, a transitory windfall compresses '
          'calendar time relative to learning time; it reduces political slack when incumbents’ rents ride on export earnings and can raise it when rents come from domestic protection. Fourth, a '
          'crisis triggers the transition only when it both weakens incumbents and is accompanied by financing. I document the sequences of India, China, Indonesia, Brazil, and Korea from the '
          'earliest available observations in the Penn World Table and the World Development Indicators, and I test the windfall prediction in a panel of 115 countries: over the decade beginning '
          'with a positive terms-of-trade windfall of 1 percent of GDP, TFP grows 1.2 log points more where primary commodities are 10 percent of exports and 0.8 log points less where they are 90 '
          'percent, an interaction robust to pre-trend controls and trimming, though alternative mechanisms predict a similar pattern. A quantitative illustration for India shows that the 1980s '
          'pro-business turn cut the political shock needed for the 1991 crisis to trigger reform by about two-thirds, and that the effect of AI on India’s next transition depends on whether '
          'financing or politics binds.'},
   {'t': 'Learning, Credibility and Inflation Expectations in India',
    'co': '',
    'note': '',
    'ab': 'After India notified a 4 per cent inflation target in 2016, the expectations of its professional forecasters stopped responding to inflation news but settled above the target. I build a '
          'microfounded New Keynesian model with a flexible-price food sector in which forecasters learn about average inflation, give partial weight to an announced, falling objective that they may '
          'perceive with a bias, revise their forecasts slowly and respond to news. A lower learning gain makes expectations less responsive to food shocks on impact but not in total, and lengthens '
          'any gap to the target; credibility reduces both, and it decides when stabilising non-food rather than headline inflation is better. Estimated on Reserve Bank of India surveys with a '
          'news-based inflation sentiment index, the model fits professional expectations where pure learning fails. Credibility was low during the 2014–2016 transition and about 0.9 after it, '
          'forecasts close about half of the remaining gap each quarter, and news moves them. Their level, about 0.6 point above the target, is precisely estimated and reflects mainly a perceived '
          'target above 4 per cent. About half of households’ much larger gap reflects inflation they perceive to be higher than measured.'},
   {'t': 'Heat, Rain, and Regional Food Inflation: Evidence from Indian States',
    'co': '',
    'note': '',
    'ab': 'How do local weather shocks move consumer prices within a single monetary union? I combine monthly consumer price indices for 21 Indian states (2014–2025) with gridded daily rainfall and '
          'temperature from the India Meteorological Department and with state crop output. Panel local projections with state-by-calendar-month and month fixed effects identify how a state’s prices '
          'respond to its own weather relative to other states in the same month. To guard against selective reporting, I define a family of 28 tests and adjust them for multiple testing using wild '
          'cluster bootstrap and randomization inference. Short-run effects on perishable prices survive. Unusually hot months raise vegetable and food prices, effects that survive every adjustment. '
          'A monthly rainfall surplus equal to five percent of normal annual rainfall raises vegetable prices by 0.86 percent and the headline index by 0.072 percent on average over three months, '
          'effects that survive most adjustments. Monsoon deficits lower kharif crop yields by two to four percent per ten points of deficit, but their effect on the same state’s food prices is not '
          'robust. Heat-wave effects on cereal inflation in annual data fail a pre-season placebo test.'},
   {'t': 'Firm-Level Uncertainty and the Transmission of Monetary Policy: Theory and Evidence from India',
    'co': '',
    'note': '',
    'ab': 'A rate cut works only if firms invest, and a firm that is uncertain about future demand has good reason to wait. This paper shows that this option to wait does more than delay investment: '
          'it makes investment less sensitive to the interest rate itself. A model of irreversible investment delivers this result in closed form and a sharp test: uncertainty dampens the response '
          'of capital to monetary policy permanently but the response to demand shocks only temporarily, and the dampening vanishes when capital is reversible. We take this test to India, combining '
          '3,100 listed firms over 2010–2026 with high-frequency monetary policy surprises from overnight indexed swap rates, the first such evidence outside the United States. Firms facing '
          'persistently high uncertainty raise their capital stock significantly less on impact after an easing. Among financially unconstrained firms and business-group affiliates before the '
          'pandemic, the gap persists and grows over three years, the model’s signature of the interest-rate channel. The effect is masked when uncertainty is measured noisily or confounded with '
          'financial constraints, and it weakens after 2020. The power of monetary policy over investment therefore depends on how uncertainty is distributed across firms.'},
   {'t': 'Identifying Policy Uncertainty Shocks and Their Macro-Financial Transmission in India',
    'co': '',
    'note': '',
    'ab': 'Measuring policy uncertainty and identifying an exogenous shock to it are different problems. This paper studies how the choice of identification changes the measured macro-financial '
          'effects of policy uncertainty shocks in India, using monthly data for 2006–2026, a source-verified chronology of 59 policy events and only macroeconomic and aggregate financial data. '
          'Three findings stand out. First, event-date instruments are relevant only when they contain Union Budgets: Budget months give a first-stage F-statistic of 13.1, whereas political, central '
          'bank, unscheduled and low-exposure events are irrelevant (F ≤ 1.4). The proxy structural vector autoregression therefore rests on events with possible direct effects on asset prices. '
          'Second, narrative sign restrictions deliver a robust impact decline in equity prices of about 1.7% per standard deviation, against 0.9% under a recursive ordering, but much of this comes '
          'from the sign restriction itself; the three narrative episodes raise the posterior probability of an equity decline from 0.59 to 0.74 when only the uncertainty response is '
          'sign-restricted. Third, global variables explain about 7% of the shock’s variance (4% adjusted), mainly through global policy uncertainty, and none of 24 tests of equal transmission of '
          'the global-associated and domestic components survives a false-discovery-rate correction. Beyond equity prices, the robust responses are a rise in India VIX, slower bank credit growth and '
          'net equity purchases by mutual funds; responses of industrial production, the exchange rate and mutual fund category flows are fragile.'},
   {'t': 'Priced Before the Bids: IPO Underpricing in India',
    'co': '',
    'note': '',
    'ab': 'Indian IPOs publish investor demand in real time, yet the offer price must lie within a band fixed at least two working days before bidding opens. Using 635 mainboard IPOs listed between '
          '2010 and 2026, matched to price bands, offer-for-sale amounts, and complete exchange price histories, we show that this sequencing shapes how Indian issuers leave money on the table. Of '
          'the IPOs with band data, 93 percent are priced exactly at the top of a band whose median width is 5.3 percent. Listing gains are near zero for the least-subscribed issues and reach 53.7 '
          'percent for the most-subscribed. Market movements after the band is announced pass through to listing gains roughly one for one, while movements in the month before the announcement have '
          'no effect once subscription is held fixed. Wider bands weaken the link between demand and underpricing. Heavily demanded issues do not later underperform, which is hard to reconcile with '
          'investor overreaction. Correcting for delisted firms, IPOs underperform the market over three years, with a three-factor alpha of −0.59 percent per month. Issuers left Rs. 1.3 lakh crore, '
          '13 percent of proceeds, on the table.'},
   {'t': 'When Do the Data Identify Hysteresis? Evidence from Emerging Economies',
    'co': '',
    'note': '',
    'ab': 'Recent Bayesian semi-structural estimates for advanced economies find that close to half of each year’s output gap passes into potential output. I ask when such estimates reflect the data '
          'rather than the prior. Applying one model, one prior and one data source to 22 emerging economies, I find that the data leave the hysteresis elasticity close to its prior in 10 of them, '
          'India among them, and move it in 9 cases towards larger and in 3 towards smaller hysteresis. Monte Carlo experiments explain the asymmetry: in samples of typical length, large hysteresis '
          'is detected reliably whereas small hysteresis is hard to tell from moderate, so evidence for hysteresis is easier to obtain than evidence against it. A steeper Phillips curve helps only '
          'modestly. Across economies, the precision of the estimate rises with the number of recession years in the sample, while the Phillips-curve slope and the composition of inflation shocks do '
          'not predict it. Averages of country estimates in which the prior dominates mostly reproduce the prior mean.'},
   {'t': 'Who Is the Adjustable-Rate Borrower Now?',
    'co': '',
    'note': '',
    'ab': 'The monetary tightening that began in late 2021 left many households paying mortgage rates fixed years earlier, while the reserves that central banks had created to buy government bonds '
          'repriced at once. This paper asks how such a shift in who bears interest-rate changes affects the control of inflation and the independence of the central bank. In a model in which rate '
          'changes redistribute cash flow among borrowing households, saving households and the consolidated public sector, and the central bank weighs the cost of financing the government’s '
          'interest bill, inflation outcomes depend on a single ratio: the government’s floating-rate exposure relative to the economy’s overall sensitivity to the policy rate. Longer household rate '
          'fixation and reserve-financed balance sheets each raise this ratio and reinforce each other. A higher ratio raises the pass-through of cost-push shocks and the fiscal cost of '
          'disinflation, makes overriding a strictly independent central bank attractive to the government once shocks are large, and raises the welfare cost of a mandate that ignores fiscal costs. '
          'When the treasury does not adjust and its interest payments flow to savers, tightening can raise demand.'},
   {'t': 'Mortgages and the Politics of Inflation',
    'co': '',
    'note': '',
    'ab': 'Official price indices exclude the cost of borrowing, yet households experience higher interest payments as a higher cost of living, and mortgage contracts determine how quickly those '
          'payments rise after a monetary tightening. This paper asks how mortgage design shapes the electoral consequences of interest-rate increases set by independent central banks. In a model of '
          'retrospective voting, voters infer the competence of the government from changes in their living standards and cannot separate the part caused by interest rates. Punishment of incumbents '
          'rises with household rate exposure up to a threshold and falls beyond it, is larger after long periods of stable rates, and arrives sooner where mortgages reprice faster. Rate exposure '
          'also makes elections worse at retaining competent governments and gives incumbents a motive to press the central bank to delay increases. The gap between felt and official inflation leads '
          'voters to infer that the political establishment is out of touch, which raises support for populist parties at given official inflation. Publishing a cost-of-living index that includes '
          'interest costs, with that component shown separately, weakens all of these channels.'},
   {'t': 'Does Resource Nationalism Make Countries Richer?',
    'co': '',
    'note': '',
    'ab': 'Governments of mineral-rich countries increasingly ban exports of unprocessed ore to force processing at home, and judge the result by output and exports. This paper asks when such bans '
          'make a country richer. In a model of an exhaustible resource in which a ban forces ore to be sold to partly foreign-owned processors at a bargained domestic price below the world price, '
          'the gain in output per unit of ore exceeds the gain in national wealth by the profits sent abroad, including the rent transferred through the markdown, plus the opportunity cost of '
          'processing labor, net of any learning spillover. On a given extraction path, a ban raises wealth only if retained processing margins, wage premia and learning exceed the part of the '
          'markdown that leaves the country. Output targets accelerate depletion and can turn a wealth-raising ban into a wealth-reducing one; an extraction subsidy equal to the markdown plus the '
          'national gain per unit restores the wealth-maximizing path. In a stylized calibration, bans raise the present value of sector output by 52 to 90 percent while national wealth changes by '
          'between a 71 percent loss and a 9 percent gain.'},
   {'t': 'Wholesale Funding and Monetary Policy Transmission: A Market-Power Threshold, with Evidence from Indian States',
    'co': '',
    'note': '',
    'ab': 'Does wholesale funding strengthen or weaken the transmission of monetary policy to bank credit? This paper shows that the question has no unconditional answer. In a micro-founded model of '
          'a bank that finances loans with administered-rate transaction deposits, priced term deposits over which it holds market power, and wholesale funds with costly access, pass-through of a '
          'policy-rate change to the shadow cost of funds, and hence to credit, is an incidence ratio of funding-supply and loan-demand slopes. Wholesale access dampens transmission exactly when the '
          'bank substitutes toward wholesale funding after a tightening, and when wholesale rates over-react to policy there is a market-share threshold below which wholesale funding amplifies '
          'transmission and above which it buffers it. Aggregation across banks gives the exposures a regional test requires. Two applications to Indian states over 2005–2025 with high-frequency '
          'Reserve Bank surprises follow. With bank-level exposures of headquartered banks, credit growth exhibits the predicted conditional sign pattern, with an estimated zero-crossing near the '
          'median market-share exposure. With credit-weighted exposures of the banks serving each state and a local concentration index for 31 states, wholesale exposure enters with the amplifying '
          'sign and concentration with the dampening sign, but the threshold cannot be identified at bank-group resolution. The evidence is consistent with the mechanism and does not establish it.'},
   {'t': 'Two Climate Shocks, One Central Bank',
    'co': '',
    'note': '',
    'ab': 'In the United States, a rise in climate policy uncertainty lowers output and raises consumer prices. I ask whether this holds in India, where food and beverages carried a weight of 45.86 '
          'percent in the 2012-base consumer price index, the series in which the Reserve Bank of India’s inflation target was defined until 2026, and where most news about climate policy concerns '
          'international negotiations. I build a news-based index of climate policy uncertainty from 9.2 million articles in the <i>Times of India</i> and the <i>Hindustan Times</i>, following '
          'Gavriilidis, Känzig, Raghavan, and Stock (2026), and a series of weather shocks from India Meteorological Department data, and I estimate the effects of both shocks jointly. Weather '
          'shocks act as food-supply shocks: food prices rise by about one percent after sixteen months, core prices and industrial output do not respond, and the policy repo rate is about 20 basis '
          'points higher after two years. Climate policy uncertainty does not act as a supply shock: over the second year, core prices are 0.25 percent lower and industrial output is not lower. The '
          'core-price result rests on a recursive identification and is not robust to the narrowest dictionary. The shock is followed by an appreciation of the rupee, but not by lower fuel prices. '
          'In state data, the food-price response to weather comes mainly from the national shock; local weather moves mainly vegetable prices.'},
   {'t': 'When Do Daily Data Help Nowcast? Calendar Timing, Volatility and Optimal Mixed-Frequency Weights',
    'co': '',
    'note': '',
    'ab': 'Daily financial prices arrive weeks before national accounts, yet their value for GDP nowcasts is disputed. This paper derives the optimal weights on daily, weekly and monthly indicators '
          'when every indicator is a noisy, asynchronously published measurement of the same daily innovations and GDP averages daily activity. The weights on daily growth indicators form a tent '
          'that peaks on the first day of the target quarter and vanishes after two quarters; a monthly release lowers, and can reverse, the weight on daily data for that month; evaluation on '
          'retrospectively aligned data overstates accuracy by the welfare value of eliminating publication lags; and the weight on every indicator, and the accuracy it buys, rises with the variance '
          'of innovations. In pseudo-real-time nowcasts of United States GDP for 2000–2026, tent-weighted equity, dollar and oil-price returns cut the error of an autoregression by 53 to 64 percent '
          'in recession quarters from day 70 and leave it essentially unchanged in expansions. Investment, consumption and four-quarter growth show the same contrast, and monthly production and '
          'employment show no gains. Old equity returns carry no information, the largest coefficient falls on the first month of the target quarter, and release-driven reweighting is not detected.'},
   {'t': 'More News, Not More Information: Text, Coverage and Volatility in Real-Time Nowcasting',
    'co': '',
    'note': '',
    'ab': 'Text is increasingly used to nowcast GDP, but market prices and official statistics already measure much of what news reports. This paper models news text as a noisy measurement of the '
          'same daily innovations to activity that markets and statistics measure, with noise made of a tone component common to all articles and an article-specific component, and lets a news '
          'producer choose coverage. Text adds information except in a knife-edge case in which its noise is a scaled copy of market noise, and beyond that correlation its optimal coefficient is '
          'negative. Its precision saturates in the number of articles. Monthly text indices built from the same daily corpus add information only if the daily lag weights are misspecified. '
          'Coverage, and with it the relative weight on text, rises with volatility, and the market under-provides coverage that policymakers value. In United States data, news coverage of the '
          'economy rises with equity volatility, with an elasticity of about 0.3 in two archives spanning 1993–2026. Yet adding the San Francisco Fed’s daily news sentiment index to market and '
          'monthly data does not improve pseudo-real-time GDP nowcasts over 2000–2026, in expansions or recessions, and its estimated weight does not rise with coverage.'},
   {'t': 'Fragmentation Builds Its Own Constituency: Political Lock-In and Irreversible Trade Blocs',
    'co': '',
    'note': '',
    'ab': 'Trade restrictions introduced as temporary measures often outlive the conditions that produced them. This paper asks when a temporary disruption of multilateral trade becomes irreversible '
          'and which economic force makes it so. In a dynamic model, countries choose between a multilateral regime that offers network gains and a regional regime built on relationship-specific '
          'investment, and each government weighs household welfare against contributions from organized sectors in a common-agency lobbying game. A loss of institutional credibility can trigger '
          'collective exit. Where multilateral trade remains the lower-cost arrangement, exit is reversible without organized interests: sunk costs, coordination problems, and lost trust delay a '
          'return but never prevent it, because trust recovers under continued compliance. Irreversibility arises when regional investment enlarges the sectors that profit from fragmentation. Above '
          'a threshold stock of regional capital, which falls as these interests grow, no country returns, although households strictly prefer multilateralism, and lock-in can occur even with fully '
          'reversible capital. Credibility and political economy are complements: once such a constituency exists, a return offered after trust has been depleted can fail even before the critical '
          'duration. Reversals become less likely the longer fragmentation lasts, and restoring credibility alone cannot undo lock-in.'},
   {'t': 'Broken Banks, Blunt Rates',
    'co': '',
    'note': '',
    'kw': 'E44, E52, E58, G21, G28',
    'ab': 'When banks are impaired, does monetary easing still expand credit, and does repairing their balance sheets change the answer? I study a model with heterogeneous banks that face '
          'occasionally binding capital requirements, price deposits with market power, hold assets and liabilities that reprice at different speeds, recognise losses with a lag, and compete with '
          'non-bank lenders. A capital-constrained bank transmits policy only through the effect of the policy rate on its capital, whose sign depends on repricing, deposit franchises, securities '
          'valuation and loss recognition. Aggregate transmission depends on the distribution of usable capital, not its average, and varies continuously with it. Recapitalisation weakly raises '
          'credit and, when constrained banks transmit less than unconstrained ones, strengthens transmission only if it leaves banks above their requirement. With welfare built from preferences and '
          'resource costs, bank distress can call for higher or lower policy rates, and recapitalisation rather than the policy rate absorbs distress beyond a repair boundary set by the cost of '
          'public funds. In a two-group version, optimal policy is smooth below that boundary and generically kinked at it, and can be discontinuous when a large bank has a capital hole. A '
          'calibration to Indian institutions illustrates the magnitudes.'},
   {'t': 'Prices or Quantities? Bank Creditors and Revealed Asset Quality',
    'co': '',
    'note': '',
    'ab': 'Indian banks post their deposit rates; depositors choose how much to place at them, while wholesale lenders price their claims directly. When the Reserve Bank of India’s 2015–16 Asset '
          'Quality Review revealed large differences in banks’ stressed assets, banks with larger increases in reported non-performing assets did not raise their deposit rates (the increase is not '
          'significant in any of 72 specifications), but their deposits grew more slowly and their wholesale borrowing became more expensive. The deposit-rate result is not explained by supervisory '
          'restrictions under Prompt Corrective Action or by the mix of current and savings deposits. A model of Indian deposit pricing (sticky rates on current and savings deposits, uniform card '
          'rates on retail term deposits, and separately priced bulk deposits) calibrated to the estimates predicts that a bank whose owner does not bear depositors’ losses would have raised its '
          'average deposit cost by 0.25–0.35 percentage points; the estimates are inconsistent with this except under the least favourable assumptions. Opacity carries no deposit-rate discount, '
          'contrary to recent theory. Deposit quantities and wholesale funding costs, not deposit rates, reflect bank-specific risk. The quantity and borrowing-cost estimates are less precise once '
          'pre-review fundamentals are controlled for, and rates are average costs on outstanding balances.'},
   {'t': 'Do Branch Mandates Work? Evidence from the Reserve Bank of India’s Unbanked-Village Roadmap',
    'co': '',
    'note': '',
    'ab': 'On 31 December 2015 the Reserve Bank of India (RBI) ordered banks to open a brick-and-mortar branch by March 2017 in every village of more than 5,000 people that had none. Banks told the '
          'RBI that such branches were unviable, and by October 2019 only 7.1 per cent of the eligible villages I observe had a branch. I ask whether the order nonetheless changed where banks opened '
          'branches, and whether the effect survived the RBI’s May 2017 decision to let a business-correspondent outlet count as a bank presence. Linking 147,496 bank branches to 592,355 Census '
          'villages, a regression discontinuity design at 5,000 residents shows that the order raised the probability that an unbanked village received its first branch in 2016–19 by 4.0 percentage '
          'points, about 3.0 times the 2.0 per cent rate just below the threshold. The discontinuity is absent in every year from 2010 to 2015, is largest in 2016 and 2017, and is 0.1 percentage '
          'points in 2019, after the deadline had passed and an outlet could satisfy the order. It is positive and significant for public-sector, regional rural and small finance banks and not '
          'significant for private-sector banks, which opened 47 per cent of all new branches in 2016–19. There is no evidence that mandated branches displaced openings in neighbouring villages. Low '
          'aggregate compliance therefore does not show that the mandate failed to move banks: it moved them while only a branch counted as compliance, and among the banks that were allotted '
          'villages.'},
   {'t': 'Bank-Branch Mandates, Banking Outlets, and Maternal Health in India',
    'co': '',
    'note': '',
    'ab': 'Regulators that want banks in underserved places often legislate where branches must open, and later relax what counts as compliance. I study both steps in India. In December 2015 the '
          'Reserve Bank of India directed banks to open a brick-and-mortar branch in every village of more than 5,000 people that lacked one; in May 2017 it redefined a bank presence as a “banking '
          'outlet”, which a business-correspondent kiosk could satisfy. Linking 147,496 geocoded bank branches to 592,355 Census villages, a regression discontinuity design shows that crossing the '
          '5,000 threshold raised the probability that an unbanked village received its first branch in 2016–19 by 4.0 percentage points, roughly tripling it from 2.0 per cent. The effect is absent '
          'in every pre-policy year, peaks in 2016–17, and fades after the redefinition; only 7.1 per cent of eligible villages had a branch by October 2019. I then ask whether the branches opened '
          'in this period, when account ownership was already near-universal, are associated with maternal health. Across 633 districts and three rounds of the National Family Health Survey, '
          'districts that gained more rural branches did not improve faster between 2015–16 and 2019–21 on institutional delivery, delivery costs, health insurance, child nutrition or women’s '
          'account ownership; confidence intervals exclude associations larger than 0.14 standard deviations. Over the longer horizon to 2023–24, branch expansion is associated with small gains in '
          'antenatal care. Village-specific mandates move branches while they bind, but the marginal brick-and-mortar branch is not a binding constraint on maternal health care once accounts are '
          'universal.'},
   {'t': 'Ageing Depositors and Monetary Transmission in India',
    'co': '',
    'note': '',
    'ab': 'Indian bank deposits are increasingly held by older savers. In June 2026, individuals aged 60 and above made up 11.5 per cent of the population but held 40.6 per cent of individual '
          'deposits and 49.8 per cent of individual term deposits. Of every ₹100 they held in savings and term deposits, ₹68 was in term (fixed) deposits; for those aged 18 to 39 it was ₹40. This '
          'article asks whether an older depositor base makes deposit costs less responsive to the policy rate. The evidence suggests it does not. Older savers do not move between savings and term '
          'deposits more than younger savers when rates change. But term-deposit rates follow the repo rate while savings rates barely move, so the deposits of older savers reprice more: for every '
          '100 basis points of tightening, the average rate on their deposits rises by about 49 basis points, against 29 basis points for those aged 18 to 39. By 2036, the share of Indians aged 60 '
          'and above is projected to rise from 11.5 to 15.0 per cent, lifting their share of individual term deposits from about 50 to 55 per cent; at today’s savings patterns, this raises the '
          'response of the average rate on individual deposits to 100 basis points of tightening only slightly, from about 40 to 41 basis points.'},
   {'t': 'Averaging Monsoon Rainfall Hides Village Droughts and Erases Their Effect on Farm Credit',
    'co': '',
    'note': '',
    'lab': 'Summary',
    'ab': 'How much village drought is lost when monsoon rainfall is averaged over districts, subdivisions or states, and how does that change what we learn about drought’s economic effects? Using '
          'the IMD 0.25-degree rainfall grid for 1971–2025 and 587,694 villages, each assigned the drought status of its own grid cell, I find that averaged indicators miss 32 per cent (district), '
          '60 per cent (subdivision) and 67 per cent (state) of the village population in drought over the 2001–2025 monsoons. In 2024, when all-India rainfall was 108 per cent of normal, 20 per '
          'cent of the village population lived in grid cells with rainfall 20 per cent or more below normal, and a subdivision drought indicator missed 94 per cent of them. Estimated effects shrink '
          'accordingly, keeping about 0.66, 0.45 and 0.41 of the true effect at the three scales, and the fall in farm investment credit after a drought, measured across 608 districts in 2015–2026, '
          'disappears at the subdivision and state scales. The loss is avoidable with existing data: classifying each village’s own rainfall first and taking the share of a unit’s villages in '
          'drought keeps about 90 per cent of the signal or more at every scale.'},
   {'t': 'Pricing the First Rung: AI, Entry-Level Jobs and Optimal Hiring Subsidies',
    'co': '',
    'note': '',
    'ab': 'Entry-level jobs produce output and the general skill that makes workers productive later. When young workers cannot finance that skill and employers cannot recover it, private hiring '
          'ignores part of a first job’s social value. We study how policy should correct this as generative AI takes over entry-level tasks. In an overlapping-generations model, the efficient '
          'instrument is a hiring subsidy, or training finance, priced at the unappropriated value of the skill a first job creates. AI can raise that price while lowering the efficient number of '
          'junior jobs, which is why levies on AI use and tradable headcount credits fail: a levy helps only when AI substitutes strongly for juniors and never reaches the optimum; headcount credits '
          'are subsidies priced by the target and over-protect whenever efficient junior employment is below full employment. When public funds are costly, the subsidy should fall below that value '
          'by an amount governed by payments to hires that would occur anyway, so the design of eligibility and financing becomes central. Credit schemes capped at the value of the skill can achieve '
          'the efficient allocation off budget, but only if firms cannot avoid their baselines. Indian data and India’s first-job incentive illustrate the rules.'},
   {'t': 'Markets Learn by Growing: Information Capacity and the Architecture of Finance',
    'co': '',
    'note': '',
    'ab': 'Germany and the United States have the same income per head, yet securities markets supply a third of external finance in one and three-quarters in the other, and the gap has persisted '
          'for decades. This paper argues that such differences arise because a securities market’s capacity to evaluate what it finances is not an institutional constant but an outcome of its own '
          'size. Households allocate wealth between a bank that finances a standardized technology under moral hazard and a market that finances innovative projects; investors with heterogeneous '
          'costs decide whether to become informed; a noisy rational-expectations price aggregates their signals; and free entry converts the resulting risk premium into innovative investment. '
          'Because risk-bearing capacity scales with the wealth committed to the market, the value of a signal rises with market size even though private information remains a strategic substitute, '
          'and market size and information capacity are complements at the level of the architecture. Bank and market finance coexist, and the market share rises with development in three stages. '
          'Informed investors produce a public good, impose costs on other investors, and extract rents from issuers; the net externality is negative in thin markets and can become positive in deep '
          'ones, so the constrained-efficient Pigouvian instrument is a tax at low participation and a subsidy at high participation. When the feedback from market size to information is strong, '
          'identical economies sustain different architectures, and the stable ones remain stable when participation and information adjust jointly at any speeds. The mechanism weakens continuously '
          'as wealth outside the market becomes pledgeable against market positions.'},
   {'t': 'Bank Bailouts Re-imagined: A Case for Socially-Driven Decisions',
    'co': '',
    'note': '',
    'ab': 'This paper develops a theoretical model to quantify the social value of banks and provides a framework for evaluating the justification for bailouts. In economies such as India, where '
          'commercial banks are required to allocate 40% of their net time and demand liabilities (NTDL) to priority sectors (including self-help groups (SHGs), agriculture, micro, small, and medium '
          'enterprises (MSMEs), women entrepreneurs, etc.), the social contribution of banks is significant. I formulate a theoretical model incorporating these contributions inter alia, and argue '
          'that bailouts should be contingent upon a bank exceeding a minimum threshold of social value. Consequently, the common argument that taxpayer funds should not be used to bail out banks '
          'due to the reckless lending practices of profit-driven managers may not always be justified. Instead, the role of banks in fostering economic growth and development should be carefully '
          'considered before making bailout decisions.'},
   {'t': 'Banking Concentration and Financial Inclusion',
    'co': '',
    'note': '',
    'lab': 'Proposal',
    'ab': 'The study proposes to look into the relationship between financial inclusion and banking concentration at the inter-country level as well as inter-state level for India. The authors '
          'conjecture the relationship to be ambiguous. Further, the study wishes to explore whether the usual reasons considered as impediments to financial inclusion viz. literacy and GDP (GSDP in '
          'the case of Indian states) really exhibit the same relation vis-à-vis financial inclusion as our a posteriori understanding or not. Since the literature on the relationship between '
          'financial inclusion and banking concentration is relatively thin, our contribution from this study will be three-fold. First, to evoke a debate on the relationship between financial '
          'inclusion and banking concentration. Second, to provide empirical evidence on the synergies and trade-offs between financial inclusion and banking concentration. Third, it will also help '
          'us understand the banking consolidation process, and whether the Narasimham committee recommendations are in conformity with the requirements of the scenario.'},
   {'t': 'The Shadow Price of Non-Performing Assets: Banking Technology, Regulatory Constraints and Hidden Stress in India',
    'co': '',
    'note': '',
    'ab': 'How much performing credit does a bank give up for each rupee of non-performing assets (NPAs)? I recover this marginal opportunity cost, the shadow price of NPAs, from a stochastic '
          'translog hyperbolic distance frontier estimated on 880 bank-years for 52 Indian commercial banks, FY2005–FY2025. The main findings are as follows. First, the data reject the by-product '
          'technology usually imposed in bank-efficiency work, in which bad loans are a weakly disposable joint output of lending, at least when combined with revenue-maximising behaviour. In 88% of '
          'bank-years, NPAs instead behave as a resource-absorbing output that crowds out performing loans. At the frontier, the median bank forgoes Rs 1.21 of performing loans for each marginal '
          'rupee of gross NPAs, roughly 10 paise of interest income a year. This is close to the benchmark of one at which an NPA does nothing but lock up the funds that financed it. The '
          'funds-locked component estimated from the frontier tracks the decline in statutory pre-emption, and the residual workout component accounts for the whole (statistically imprecise) gap '
          'between public-sector banks (1.05) and private banks (1.49). Second, a model of a capital-constrained bank implies a separation result: the technological shadow price does not depend on '
          'the multiplier on the capital requirement, which works through lending instead. Consistent with this, capital buffers explain none of the within-bank variation in the shadow price, while '
          'the Prompt Corrective Action regime, which made constraints bind, is associated with sharply lower lending. Third, because only recognised NPAs are observed, the measured shadow price '
          'also loads on stress that has not yet been recognised. It rises with restructured standard assets and, with conventional errors, predicts next year’s slippages. But restructuring '
          'disclosures absorb this predictive power, and it does not survive either bootstrap inference that accounts for the estimated frontier or out-of-sample testing. The NPA ratio is an '
          'incomplete statistic for the economic burden of impaired assets, but the shadow price is at most a diagnostic.'},
   {'t': 'Assessing the Impact of the Abrogation of Articles 370 and 35A on Tourist Arrivals in Jammu and Kashmir', 'co': 'with A. Jamwal', 'note': '', 'ab': ''},
   {'t': 'Do Recessions Scar India’s Potential Output?',
    'co': '',
    'note': '',
    'ab': 'Recent semi-structural estimates find that roughly half of each year’s output gap passes into potential output. I take the framework, priors and data source behind those estimates to '
          'India, an economy outside their sample, and ask what Indian data alone say. They say little: the posterior of the potential-output hysteresis elasticity (median 0.27, 90% interval [0.04, '
          '0.62]) is almost the prior, although the same data narrow the interest-rate, inflation-persistence and shock-volatility parameters substantially. The potential-output block is weakly '
          'identified because India’s Phillips curve is flat and supply shocks dominate inflation. Monte Carlo experiments show that a sample of India’s size would move the posterior if hysteresis '
          'were very small or very large. The long-run costs of demand and monetary shocks, and the size of India’s output gap around crises, therefore rest on the prior rather than the data.',
    'area': 'policy'},
   {'t': 'Text-Based Monetary Policy Surprises: Separating Central Bank News from Press Sentiment',
    'co': '',
    'note': '',
    'ab': 'Text-based monetary policy surprises compare a central bank’s statement with prior press coverage. I construct them for 153 Reserve Bank of India announcements (2003–2025) from two '
          'newspapers and split each into parts driven by the RBI’s tone and by the press’s tone. The surprise is unrelated to announcement-day swap-rate target surprises and precedes lower '
          'industrial production. That response, and those of share prices and the rupee, are significant at most horizons only for the press part; the RBI part lowers consumer prices. Such '
          'surprises mix central bank news with press sentiment.',
    'area': 'policy'},
   {'t': 'Measuring India’s Monetary Policy Shocks Against the Rule in Force',
    'co': '',
    'note': '',
    'ab': 'Measured against the reaction function of the policy regime in force, a monetary tightening by the Reserve Bank of India (RBI) lowers prices, output and credit. Across five estimation '
          'methods, a shock of one standard deviation (17 basis points per quarter) lowers consumer prices by 0.25–0.4% after a year, and real GDP by 0.4–1.5% after two years; wholesale prices fall '
          'by more, and bank credit is about 1% lower after two years in the methods that include it. The rule in force matters: the RBI’s reaction function changed across five regimes between 1998 '
          'and 2026, from a multiple-indicator approach with a managed exchange rate to flexible inflation targeting. A rule whose responses differ by regime explains 71% of the variance of policy '
          'changes, against 40% for one rule, and one rule treats the largely systematic cuts of 1998–2003 as the largest shocks of the sample. The shock is the residual of the regime-dependent '
          'rule, estimated for every RBI decision from April 1998 to October 2026 on the effective policy rate and the forecasts available before each decision, and it is not predictable from past '
          'data. The price decline is identified mainly from the crisis years 2007–09 and 2020–22, the output decline is precise only on average over the second and third years, and the data do not '
          'support different effects of easing and tightening.',
    'area': 'policy'},
   {'t': 'Sectoral Productivity Shocks and the Path of GDP in India',
    'co': '',
    'note': '',
    'ab': 'In an efficient economy, the effect of a sector’s productivity on gross domestic product (GDP) in the year it changes is the sector’s Domar weight, its gross output relative to GDP. With '
          'capital accumulation, part of that effect arrives in later years, and how much depends on the economy’s networks of intermediate inputs and investment. I apply the dynamic decomposition '
          'of Domar weights of Ho et al. (2026) to India, using the India KLEMS productivity accounts for 11 sectors over fiscal years 1982 to 2023 and an investment network built from input–output '
          'tables. Ninety per cent of the Domar weight of construction and 72 per cent of that of durable manufacturing reflect future effects through investment; for agriculture and public services '
          'the shares are 11 and 3 per cent. Local projections support the impact prediction for goods-producing sectors, whose impact effects sum to 72 per cent of their Domar weights, but not for '
          'services. A productivity shock to agriculture, isolated with monsoon rainfall, raises GDP growth by 0.29 percentage points per point on impact and lowers it by 0.34 points the next year; '
          'shocks to durable manufacturing persist.',
    'area': 'development'},
   {'t': 'Service-Led Growth or Service Absorption?',
    'co': '',
    'note': '',
    'ab': 'Between 2017 and 2024, employment in consumer services grew fastest in India’s poorest states while national structural change stalled. We ask whether that growth reflects rising '
          'productivity in those services. Using seven rounds of the Periodic Labour Force Survey and official state accounts, we apply a recent demand-inversion method that infers service '
          'productivity from employment shares and income, without service price data. Taken at face value, the method attributes 48 percent of the welfare gain from productivity growth to consumer '
          'services, concentrated in lagging states such as Odisha, Jharkhand, and Bihar. We then test the method’s identifying assumption against real service output per worker from the state '
          'accounts, a measure the method never uses. Across 21 states the two measures are negatively rank-correlated, whereas the same comparison for agriculture is positive. The disagreement is '
          'larger where service employment shifted toward very small enterprises and away from regular wage jobs. When service productivity is disciplined by the state accounts, the contribution of '
          'consumer services to welfare becomes negative. Inferring service productivity from employment shares therefore requires independent output data wherever service employment grows faster '
          'than income.',
    'area': 'development'},
   {'t': 'Source-Dependent Uncertainty and Sectoral Equity Returns in India',
    'co': 'with Sonal Yadav',
    'note': '',
    'ab': 'Events that raise the probability of a disruption to world oil supply and events that raise the probability of a collapse in world activity both increase global uncertainty, but they move '
          'the expected oil price in opposite directions and should therefore affect an oil importer’s sectors differently. Building on Bettendorf (2026), who distinguish supply-side from '
          'demand-side uncertainty by the joint movement of gold and oil futures prices around unanticipated events, this paper asks whether the two sources have different effects on Indian sectoral '
          'equity returns. A compact rare-disaster asset-pricing model with two sources of uncertainty derives the commodity-price signs that the measurement uses and predicts, in preference-free '
          'form, that energy intensity raises exposure to supply-side uncertainty while demand exposure raises exposure to demand-side uncertainty. We construct the two indices for thirty-two events '
          'between 2012 and 2023 under an explicit timing protocol and estimate the responses of the NIFTY 50, sixteen NSE sector indices and forty-three constituents at daily and monthly frequency, '
          'with inference built for few events. The market falls on demand-side shocks within two trading days, a result that survives random-date placebos but depends on the pandemic events; the '
          'ten-year government bond yield falls on demand-side shocks and, less precisely, rises on supply-side shocks. Across sectors, the point estimates have the predicted pattern, with metals '
          'and energy gaining relative to the market on supply-side shocks and losing on demand-side shocks, and cyclical sectors losing most on demand-side shocks, but once inference accounts for '
          'the number of events and the number of sectors, only the metals contrast and the demand-side losses of banks and autos remain distinguishable from chance. The evidence supports source '
          'dependence in the aggregate and bond-market responses and is suggestive, not decisive, for the sectoral mechanism.',
    'area': 'markets'},
   {'t': 'Source-Dependent Uncertainty, Liquidity Creation, and the Regulation of Financial Intermediation',
    'co': '',
    'note': '',
    'ab': 'Empirical work increasingly separates uncertainty shocks that originate on the supply side of the economy from those that originate on the demand side. This paper asks whether the '
          'distinction matters for the liquidity that financial intermediaries should hold and for liquidity regulation. We study a Diamond–Dybvig economy with privately observed liquidity needs and '
          'hidden retrading, in which intermediaries choose their liquid-asset share before an aggregate state is revealed. Supply-side uncertainty is a mean-preserving spread in the return on the '
          'long asset; demand-side uncertainty is a mean-preserving spread in the fraction of agents needing early consumption. The two enter optimality conditions through different primitives. '
          'Under constant relative risk aversion above unity, supply-side uncertainty lowers the constrained-efficient liquid share, while demand-side uncertainty raises it if and only if early '
          'consumers are a minority; under logarithmic utility neither affects it, yet demand-side uncertainty raises privately chosen liquidity. Competitive equilibria always underprovide '
          'liquidity. A liquidity floor conditioned on the composition of uncertainty implements the constrained optimum, whereas a floor conditioned only on total uncertainty, such as total '
          'variance, does so only in a knife-edge case, and a constant floor is dominated by a source-contingent one. The results yield testable predictions for identification schemes that separate '
          'the two sources.',
    'area': 'banking'},
   {'t': 'Non-Farm Jobs and State Services, Not Industry Clusters: Regional Inequality in India',
    'co': '',
    'note': '',
    'ab': 'In 2011, consumption per person in the typical district of Punjab or Tamil Nadu was 62 to 83 percent higher than in Bihar or Odisha. Since these states share one national government and '
          'legal system, the gap must come from something else. This paper asks whether prosperity across India’s 640 districts follows how many workers have left farming, the presence of industry '
          'clusters, or the state government that serves the district. Districts with more workers in non-farm jobs are richer: a one-standard-deviation higher non-farm share goes with about 7 '
          'percent higher consumption per person within the same state and about 6 percent between neighbouring districts, and the job structure of 1991 predicts consumption in 2011 almost as well. '
          'Once that structure is known, measured industry clusters carry no premium: their association with consumption lies between −1 and +1 percent, and they do not predict later growth in '
          'non-farm jobs. State borders matter most for what state governments supply. Compared with neighbours in the same state, neighbours on opposite sides of a state border differ by a third '
          'more in consumption, three times as much in government bus services and four times as much in hours of electricity, but no more in latitude. Government buses jump more at borders than '
          'private buses; schools do not. After three states were split in 2000, access to paved roads rose on the new-state side within a decade. Policies that promote industry clusters target a '
          'feature that, as measured here, is not associated with prosperity.',
    'area': 'development'},
   {'t': 'Sufficiency, Status, and the Decision–Experience Wedge',
    'co': '',
    'note': '',
    'ab': 'Welfare analysis usually measures well-being with the utility function that explains choices. This paper studies a competitive economy in which basic needs satiate, status is valued '
          'concavely relative to a reference group, and households weigh status more heavily when choosing than when experiencing it, a wedge derived from projection bias. Status spending is a game '
          'of strategic complements; bounded curvature makes its equilibrium unique. For any nonnegative comparison network, a larger wedge weakly raises output and weakly lowers every household’s '
          'experienced utility, strictly under stated conditions; when some households underweight status, the ranking can fail, and the network decides who gains. Beyond a threshold, consumerism '
          'pulls poorer households below sufficiency. Its marginal welfare cost equals status spending weighted by marginal status utility and network exposure, which output measures only when '
          'status utility is linear. With balanced comparisons and common experienced weights, the first best has no status spending and a uniform tax implements it; otherwise the least-watched '
          'households should buy status. The share of the wedge in the decision weight is point-identified from an exposure shock and a windfall under cardinal measurement and exclusion '
          'restrictions; its sign is identified with ordinal data.',
    'area': 'welfare'},
   {'t': 'Paying to Leave: Prepayment Fees, Bank Competition, and Monetary Transmission',
    'co': '',
    'note': '',
    'ab': 'Lenders in many bank-dominated economies charge a fee when a borrower repays a loan early in order to refinance with another lender. In 2025 the Reserve Bank of India restricted such fees '
          'on floating-rate loans to individuals and small firms, citing loan clauses that deter switching, yet in the same year rates on outstanding loans fell almost as much as rates on new loans. '
          'This paper develops a model in which the prepayment fee is a contract term chosen by the lender, set within competition for borrowers and a stochastic path for the policy rate. When '
          'lenders can reprice existing loans, the fee raises their rate one-for-one and leaves refinancing unchanged; it raises lifetime margins only if lenders cannot discount new loans freely and '
          'borrowers underweight the fee. On fixed-rate loans the fee blocks the pass-through of moderate rate cuts. Privately optimal fees exceed the social optimum when easing coincides with weak '
          'demand. Free entry of lenders does not discipline the pricing of existing borrowers. A ban confined to floating-rate loans leaves their pass-through unchanged and can reduce aggregate '
          'pass-through by shifting lending toward fixed-rate products.',
    'area': 'banking'},
   {'t': 'The Viṣāda Scale and the Yukta Balance Scale: Gita-Inspired Measures with Economic Foundations',
    'co': '',
    'note': '',
    'ab': 'Survey questions that ask whether people sleep, work or relax too much or too little record the sign of a gap between actual and right amounts, and that sign carries economic information. '
          'This paper develops two instruments grounded in the Bhagavad Gita and in standard economic models. The Yukta Balance Scale measures with bipolar items whether a person’s eating, '
          'recreation, effort and sleep lie below, at or above the right level. In a time-allocation model with bliss points, optimal behaviour implies that all deviations share a sign, whereas '
          'present bias implies excess in temptation activities together with deficiency in investment activities. Mixed signs therefore bound, from below, the share of people misallocating time by '
          'their own standard. The Vis.āda Scale measures paralysis under conflict between role-based duty and attachment. In a random-utility model whose parameters correspond to its subscales, '
          'attachment raises deferral only when inaction appears less harmful than action after omissions are discounted, and seeking counsel differs from blame-shifting delegation in the '
          'responsibility retained. The paper specifies item pools, scoring rules and a validation protocol, and proposes three studies that test these predictions. The instruments have not yet been '
          'administered.',
    'area': 'welfare'},
   {'t': 'Announced, Stalled, or Gone Dark? The Fate of Investment Projects in India',
    'co': '',
    'note': '',
    'ab': 'Announced investment projects are widely used as a leading indicator of capital formation. I follow 110,976 Indian projects announced between 2004 and 2026, compare two vintages of the '
          'same project database, and link projects to district rainfall and to their owners’ balance sheets. Three findings emerge. First, recorded completion is low and falling: half of the '
          'projects announced in 2004–2015 were completed within ten years, and nearly a third disappeared from the data without a recorded outcome; a validation pilot shows that some of these were '
          'in fact completed. Second, real-time information is unreliable: the pipeline of outstanding projects in 2016 was revised by half in number a decade later, and conversion rates estimated '
          'in real time over-predicted subsequent completions by three-quarters, an error that project-level information reduces substantially. Third, within-state monsoon deficits raise the '
          'probability that projects under construction stall, without reducing eventual completion, as a sequential investment model with transitory cost shocks predicts. Owners’ financial distress '
          'slows completion.',
    'area': 'firms'},
   {'t': 'Optimal Pricing in a Regulated Three-Sided Payment Platform',
    'co': '',
    'note': '',
    'ab': 'India’s Unified Payments Interface processed 241.6 billion payments in 2025–26 without charging merchants or consumers, although its operating costs exceed public support by an order of '
          'magnitude. In October 2026 India introduced a 0.4 percent fee on merchant payments above 2,000 rupees and exempted small merchants. I ask how a regulator that finances the platform’s '
          'deficit at a social cost should set consumer and merchant fees and pay the banks that operate it, when merchants’ benefits are private and banks’ reliability is not contractible. On each '
          'side the optimal fee equals cost, minus a discount for network and digitization spillovers, plus a markup for costly public funds; a lower bound against sham transactions turns free tiers '
          'into corner solutions. Because a fixed acceptance cost makes small merchants’ acceptance more responsive, optimal merchant rates rise with size under an increasing hazard rate. '
          'Reimbursing banks’ costs removes their incentive to invest in reliability. In a calibration, zero fees are optimal at a moderate cost of public funds, and the notified fee raises its '
          'revenue at a welfare cost 54 percent above the optimal schedule.',
    'area': 'payments'},
   {'t': 'Small Payments Move First: How UPI Displaced Debit Cards but Not Credit Cards',
    'co': '',
    'note': '',
    'ab': 'India’s Unified Payments Interface (UPI), a zero-fee account-to-account payment rail, rose from 41 to 87 per cent of digital payment transactions between November 2019 and August 2026. '
          'Over the same period debit-card payments fell by three-quarters while credit-card payments, accepted at the same terminals, rose more than threefold. I explain this divergence with a '
          'payment-choice model in which a cheaper rail takes the smallest payments each card used to carry, and takes the widest range of payment sizes from the card that draws on the same bank '
          'balance. Using 82 months of instrument-level data from the Reserve Bank of India, I first show that co-movement with UPI identifies no substitution elasticity, and then test the model on '
          'timing, shocks and the composition of surviving payments. Debit cards tracked credit cards through the 2020 lockdown and diverged from late 2021. The real average debit-card payment '
          'nearly doubled as debit volume fell, while the real tickets of credit cards and of bank transfers through the National Electronic Funds Transfer and Real Time Gross Settlement systems '
          'fell. A truncated lognormal distribution with stable dispersion accounts for the debit-card path. In bank-level data, debit-card payments fell and their real average rose at 37 of 40 '
          'banks. Transaction counts overstate the displacement of incumbents measured in value.',
    'area': 'payments'},
   {'t': 'Why UPI Has Not Sped Up Monetary Transmission',
    'co': '',
    'note': '',
    'ab': 'Do instant payments strengthen monetary transmission? India’s Unified Payments Interface made payments free and nearly universal. A quarterly model of deposit pricing, estimated before '
          'UPI mattered and with every UPI channel switched off, predicts the cost-of-deposits response to the 2022–23 tightening almost exactly (0.57, against 0.56); letting UPI make banks closer '
          'substitutes over-predicts it (0.72). A model of payment choice shows that free payments change deposit pricing only if they change the rate sensitivity of deposit demand. Across 38 banks, '
          'neither pass-through nor that sensitivity is significantly related to customers’ UPI use. Payments have become free; savings have not become mobile.',
    'area': 'payments'},
   {'t': 'Free Payments, Costly Acceptance and Cash Held as Savings',
    'co': '',
    'note': '',
    'ab': 'Between 2018–19 and 2025–26 the number of payments made through India’s Unified Payments Interface (UPI) rose from 5.4 billion to 241.6 billion a year and the number of ATM withdrawals '
          'fell by 46 per cent, yet currency in circulation rose by 94 per cent. This paper asks what determines, when digital payment is free to use but costly for merchants to accept, how many '
          'merchants accept it, how much cash households keep, and whether the bank balances it moves become more or less costly for banks to price below the policy rate. In a monetary search model, '
          'merchants pay a per-period cost to accept UPI and nothing per payment, households hold cash both to pay merchants who do not accept and to keep savings out of view of the tax authorities, '
          'and banks with market power set the rate on current and savings account (CASA) deposits. No household uses UPI until the share of accepting merchants exceeds the ratio of the CASA spread '
          'to the policy rate; above that share, acceptance decisions are strategic complements and adoption can jump. Wider acceptance lowers the cash held and withdrawn for payments but not the '
          'cash held as savings, so currency and withdrawals can move in opposite directions. UPI widens the CASA spread if and only if it makes CASA demand less elastic to the spread; in a '
          'numerical illustration it does, and pass-through of the policy rate to the CASA rate falls from 0.91 to 0.78 as acceptance rises from 0.6 to 0.95.',
    'area': 'payments'},
   {'t': 'Cash, Code, and the Central Bank: Payment Heterogeneity, Informality, and Monetary Transmission in India',
    'co': '',
    'note': '',
    'ab': 'In India, digital payment and cash have expanded together, and cash use is concentrated among informal workers and their customers. This paper asks whether how households are paid and pay '
          'changes the timing, size and incidence of monetary transmission. I develop a New Keynesian model with three household types: savers, digitally paid households that live hand to mouth, and '
          'cash households that spend part of each quarter’s income in the following quarter. Formal and informal firms differ in price flexibility, wage payment and access to credit. In a reduced '
          'form, the delay in spending cash income lowers the impact effect of a real-rate change and adds persistence without changing the cumulative effect, and it widens the region of determinacy '
          'under active rules. Calibrated to India, cash households dampen the response of output because informal prices adjust quickly. In the nested two-agent model, in which digital users are '
          'savers, a shift from cash to digital payment strengthens transmission, but most of the effect reflects access to saving rather than the payment instrument. Formalization accounts for '
          'about half of the stronger impact response and most of the stronger cumulative response projected between 2016 and 2035.',
    'area': 'payments'},
   {'t': 'Not All Uncertainty Is Alike for an Oil Importer',
    'co': '',
    'note': '',
    'ab': 'Emerging-market studies treat a rise in global uncertainty as one shock. For an oil importer it is two. We date 226 global uncertainty events from one-day rises in the VIX of at least '
          'fifteen percent over 2001–2026 and classify each by the direction of the Brent price over the event window, following the gold-and-oil identification used for the United States: 47 '
          'supply-type, 129 demand-type. Local projections on monthly and quarterly Reserve Bank of India data give three results. Supply-type and demand-type events move India’s trade balance in '
          'opposite directions: twelve months on, the cumulative balance is lower by 2.5 percent of reserves after the former and higher by 0.7 percent after the latter. Reserves, the real exchange '
          'rate, and portfolio inflows fall after both, but four to six times more after supply-type events. Holding the contemporaneous oil-price change fixed removes about a quarter of the trade '
          'contrast and leaves the capital-account contrast essentially unchanged. Because demand-type events outnumber supply-type events nearly three to one, a pooled uncertainty proxy implies '
          'that uncertainty improves India’s trade balance, which is true of most events and false of the ones that drain reserves.',
    'area': 'markets'},
   {'t': 'Understaffed Banks Lend Less, Not Worse',
    'co': '',
    'note': '',
    'ab': 'This paper asks: does a shortage of loan officers make a bank’s loans worse, or only fewer? In a model where a bank chooses its lending and its monitoring officers, a shortage of officers '
          'reduces lending and leaves its default rate unchanged if default is equally elastic in lending and in workload (loans per officer), and within bounds set by the lending margin otherwise. '
          'With linear default, the shortage raises default only under a lending mandate. A hiring cap also makes workload rise in credit booms, so workload and later bad loans move together '
          'although more officers would not reduce default. Indian data on bank groups (FY1997–FY2025) and 86 banks (FY2004–FY2025) show that credit growth predicts later increases in non-performing '
          'assets and that public sector banks’ workload relative to private banks rises in booms. Faster staff growth at public sector banks than at other banks is followed by more bad loans, '
          'rejecting the view that their staffing was set only by an exogenous hiring cap; among public sector banks, the association is negative but imprecise. Banks that lost more staff in the '
          '2000–01 voluntary retirement scheme lent less, given earlier staff trends, with no robust change in loan quality.',
    'area': 'banking'},
   {'t': 'Care Needs and the Double Burden: How Working Women in India Find Time for Paid Work',
    'co': '',
    'note': '',
    'ab': 'India’s measured female labor force participation has risen sharply since 2017–18, but women still do most unpaid care work. This paper asks where the time for women’s paid work comes '
          'from. In a household model in which norms keep husbands’ time from substituting for wives’ care time, each hour of paid work is taken partly from care and partly from the woman’s rest and '
          'leisure, and the care share rises with care needs. Diaries from India’s Time Use Surveys of 2019 and 2024 support these predictions. Across three research designs, an hour of paid work '
          'displaces 23.5 to 35.3 minutes of a woman’s unpaid care work, so at least 22 minutes are added to her working day. The care share rises from one third to one half with an infant, husbands '
          'barely respond, and employed women are four times as likely as employed men to be time-poor.',
    'area': 'welfare'},
   {'t': 'Weather as a National Food-Supply Shock: Food Prices, Agricultural Labourers, and Monetary Policy in India',
    'co': '',
    'note': '',
    'ab': 'Food carries close to half of the weight in India’s consumer price index and more than two-thirds in the index for agricultural labourers. This paper asks how weather extremes move food '
          'prices, whose prices they move, and how the central bank responds. Weather shocks are the unpredictable part of monthly indices of extreme heat, cold, drought, and excess rain built from '
          'India Meteorological Department station and gridded data. In local projections over 2001–2025, a one-standard-deviation weather shock raises wholesale food prices by 1.1 percent and '
          'food-grain prices by 1.0 percent on average in the second year, while the prices of manufactured products do not move. The consumer prices paid by agricultural labourers rise by 0.6 '
          'percent, and by 0.35 percent relative to those paid by industrial workers, in line with the larger share of food in their budgets. In the consumer price index targeted by the Reserve Bank '
          'of India (2011–2025), food prices peak about 1 percent higher after 16 months, core prices and industrial output do not respond, and the policy rate is about 20 basis points higher after '
          'two years. Across states, the food-price response comes mainly from weather across the country rather than in the state itself; only vegetable prices respond strongly to local weather. '
          'Weather extremes thus act as a national food-supply shock whose cost falls disproportionately on rural labourers. A second climate shock, uncertainty about climate policy measured from '
          '9.2 million Indian newspaper articles, does not raise prices.',
    'area': 'climate'},
   {'t': 'When Does Irrigation Insure?',
    'co': '',
    'note': '',
    'ab': 'Irrigation is promoted as insurance against drought, which presumes that water arrives when rainfall fails, yet canals, reservoirs and shared aquifers often deliver least in those years. '
          'In the model, crop water combines rainfall with installed capacity scaled by a weather-dependent delivery reliability. The marginal product of capacity is larger in drier states if and '
          'only if the rainfall elasticity of reliability is small relative to the curvature of the yield response and the rainfall share of crop water; under constant curvature this defines a '
          'critical capacity beyond which capacity is destabilizing. When delivery collapses in the driest states, strongly risk-averse farmers invest less than an expected-profit maximizer, and '
          'competitive development of a shared aquifer can reverse irrigation’s insurance value. In US counties over 1970–2018, irrigation removes 65 per cent of the drought loss in sorghum yields '
          'and 90 per cent in soybean yields, but less where it relies on surface water, whose delivery moves with rainfall. Across 29 Indian states, irrigation dampens the rainfall sensitivity of '
          'coarse cereal yields less where the shared aquifer is congested, a pattern robust to placebo tests. Appraisals that value water at average returns understate the benefits of improving '
          'dry-year delivery.',
    'area': 'climate'},
   {'t': 'When Does Bank Capital Matter for Monetary Policy? Evidence from India',
    'co': '',
    'note': '',
    'ab': 'Whether bank capital shapes how monetary policy reaches lending should depend on how capital rules are enforced, how losses are recognised and whether the state stands behind banks. I '
          'study this using India’s sequence of regulatory regimes, 60 banks over 2002–2025, local projections that compare banks within the same year, and a dynamic model of bank capital with '
          'supervisory enforcement, valuation losses on securities and sovereign support. Under Basel II, better-capitalised banks contracted less after tightening and expanded more after easing. '
          'After the 2017 tightening of enforcement the asymmetry between these responses rose significantly on impact, through a fall in the tightening differential, as lower valuation pass-through '
          'would imply; at longer horizons the change is imprecisely estimated. Among bank characteristics, only capital shows a significant change, and the rise is not confined to banks exposed to '
          'the 2017 enforcement triggers. Estimated on simulated banks with the same regressions, the calibrated model predicts the composition of the impact change but, with the pass-through values '
          'the data support, explains at most about 4 percent of its size, or about a tenth if enforcement is not allowed to fall. Multi-period loans and a convex cost of capital shortfalls do not '
          'close the gap, and in the calibrated model even a perfect measure of capital would yield a post-2017 asymmetry of only about half the estimate. Capital differentials in lending responses '
          'are therefore regime-specific and only partly reflect binding capital constraints.',
    'area': 'banking'},
   {'t': 'When the Bank Is Sick: Parent Distress and the Supply of Life Insurance in India',
    'co': '',
    'note': '',
    'ab': 'Between fiscal years 2015 and 2020, Indian life insurers owned by banks gained market share, while the five whose parent banks’ gross non-performing asset ratios rose most during the '
          'Reserve Bank’s Asset Quality Review lost it, although their own solvency ratios were well above the regulatory minimum. We ask whether distress at a parent bank lowers the supply of '
          'insurance by the life insurer it owns, and through which channel. In a model in which writing a policy consumes statutory capital and the parent supplies both the branch network and '
          'capital, parent distress lowers new business if and only if the loss of customer flow and of capital support exceeds the parent’s incentive to earn fee income, and a joint fall in new '
          'business and in the solvency ratio cannot occur without a capital channel. In monthly data on 22 private life insurers from 2011 to 2019, each percentage point by which the parents’ '
          'non-performing asset ratio rose between March 2015 and March 2018 is associated with 3.8 log points lower first-year premium after November 2015, relative to other bank-owned insurers, '
          'with no differential trend before the review and an effect that grows through 2019. With eight bank-owned insurers, exact permutation tests give two-sided p-values of 0.16 for the average '
          'effect and 0.12 after recognition was complete. The solvency ratio falls with parent distress, as a capital channel requires, but imprecisely. A bank parent, commonly treated as a source '
          'of strength for its subsidiaries, also transmits its own distress to insurance supply.',
    'area': 'banking'},
   {'t': 'Who Bears Carbon Risk? Carbon Exposure, Wage Insurance, and Energy-Efficiency Policy in India',
    'co': '',
    'note': '',
    'ab': 'Emerging economies increasingly regulate energy-intensive industry through intensity standards and carbon prices, but it is unclear whether the carbon risk that markets price is '
          'fundamental to firms, and whether firms shift it to workers. I develop a benchmark model in which diversified owners price policy risk and risk-averse workers are paid through contracts '
          'conditioned only on realized cash flow. It implies that a firm’s idiosyncratic risk depends on its distance from its industry’s carbon intensity rather than its level, and that wage '
          'pass-through is positive only when carbon risk is priced. Using emissions built from physical energy disclosures, mandatory until FY2014, for 5,783 Indian firms over FY2003–FY2016, I find '
          'that carbon intensity predicts cash-flow volatility across firms but not within industry-years. There, distance rather than level is modestly associated with risk: significantly in '
          'scale-free measures; in physical units, marginally in the full sample but significantly among firms added after the original analysis and among firms observed in consecutive years, where '
          'instrumenting distance with its lags to address measurement error raises the estimate. Firm shocks pass through mainly to employment; wage pass-through is small, with no significant '
          'carbon gradient. Around India’s Perform, Achieve and Trade scheme, an apparent rise in risk among designation-size firms is shared by large firms in uncovered sectors and grows with firm '
          'size, a confound that evaluations of threshold-based energy-efficiency standards must address. Labor’s share of value added does not change.',
    'area': 'climate'},
   {'t': 'Who Fills the Gap? State-Bank Distress and the Limits of Local Credit Substitution',
    'co': '',
    'note': '',
    'ab': 'When a dominant group of lenders contracts, do other lenders restore credit to the markets it served? I study this question in the distress of India’s public sector banks after the 2015 '
          'Asset Quality Review. I build a panel of credit and loan accounts by lender group for 3,523 district–activity markets from 2010 to 2023. I develop a model in which outside lenders take on '
          'rationed borrowers only after costly screening, lend only up to pledgeable value, learn from screening and share a regional lending capacity, and map it into a decomposition that '
          'separates the credit a market loses because it relied on the contracting lender from the local responses of each lender group. Markets that relied on public sector banks had credit gaps '
          'that persisted through 2023. Private and foreign banks replaced a growing share of the decline in public sector bank credit and regional rural banks a stable share, but public sector '
          'banks withdrew further from the markets they dominated, and net substitution is statistically indistinguishable from zero. Loan accounts did not fall, but average loan size did. '
          'Substitution was stronger where competitors were present locally and drew lending from other districts of the same state.',
    'area': 'banking'},
   {'t': 'Who Finances the Capex? Sources of Funds and Sectoral Investment in India, 2011–2026',
    'co': '',
    'note': '',
    'ab': 'Between 2015 and 2021 Indian non-financial firms went through a deep deleveraging, and by the mid-2020s leverage had fallen well below its mid-2010s peak while debt-service capacity had '
          'roughly doubled. This paper asks two questions about the investment cycle that followed: which sources of finance go together with corporate capital formation across sectors, and whether '
          'balance-sheet strength still predicts investment once the repair is largely complete. We combine five industry-level datasets: RBI’s annual study of private limited companies by sector '
          '(2010-11 to 2023-24), its quarterly results of listed companies for 45 industries (December 2011 to June 2026), industry-wise bank credit, borrower-level external commercial borrowings '
          '(ECBs) tagged by purpose, and sector-wise equity issuance. We estimate standard investment equations with sector and time fixed effects and read the coefficients as conditional '
          'associations, not causal effects. Four results stand out. First, within a sector, fixed-asset growth moves with growth in total borrowings (elasticity about 0.19) and in net worth (about '
          '0.16). Whether the debt comes from banks or from non-bank sources makes no difference, and the borrowing link is stronger in more leveraged sectors. Second, among listed firms, higher '
          'interest coverage predicts faster growth in the capital stock four to eight quarters later. This predictive power is concentrated in the years before 2021-22 and is statistically absent '
          'afterwards, once median coverage had nearly doubled. Third, interest expense and depreciation rise together when projects are commissioned, but debt growth does not lead capital-stock '
          'growth. Fourth, the sectoral allocation of market finance (equity issuance, IPO fresh capital and capex-linked ECBs) and of bank credit since 2022-23 does not line up with listed-company '
          'capital-stock growth across sectors. Balance-sheet repair therefore looks like a permissive condition that has largely been met, rather than the force driving the current investment '
          'cycle, which is concentrated in a few sectors.',
    'area': 'firms'},
   {'t': 'Whose Rain Sets Your Prices?',
    'co': '',
    'note': '',
    'ab': 'Indian food markets are integrated across states, so the rain that sets a household’s food prices falls largely on other states’ farms. A spatial equilibrium model with trade costs and '
          'weather-dependent harvests interprets monthly consumer prices for eight food groups in twenty-two states in 2014–2024. The model has a unique equilibrium, predicts that home and imported '
          'supply shortfalls move prices equally to first order, and gives the incidence of a harvest failure in closed form. Local projections with commodity-by-month fixed effects show that '
          'rainfall deficits in supplier states raise consumer food prices with a lag that peaks after nine to ten months; a one-standard-deviation imported shock raises prices by about 0.65 '
          'percent; this is significant at five percent with clustered errors, ten percent under randomization inference. Milk, eggs and sugar show no positive response, and home and imported '
          'coefficients cannot be distinguished, though equality is not established. Identification comes mainly from differences between regions. In the calibrated model, other states bear 8 to 49 '
          'percent of the net loss from a harvest failure in the largest producing state. Supplier rainfall does not improve out-of-sample forecasts, and local food prices are only weakly associated '
          'with household inflation expectations.',
    'area': 'climate'},
   {'t': 'Why Rural Women Enter Work through the Farm',
    'co': '',
    'note': '',
    'ab': 'This paper asks why the gender gap in farm work widened in rural India, builds a model of work choice around the regularities in the data, and tests the model on observations not used to '
          'build it. Women’s employment nearly doubled between 2017–18 and 2023–24, and four-fifths of the increase was family-farm work, much of it part-time. Across regions, a rise in women’s '
          'employment raises the share of employed women who farm. The relationship holds under usual-status and hours-based measures and is not an artefact of sampling noise. A choice model in '
          'which family-farm work and home time are close substitutes for women, and farm and non-farm work are close substitutes for men, produces this relationship, which the standard model with '
          'independent tastes rules out. With its parameters fixed on the early survey rounds, the model predicts the slopes in later rounds and the difference between cultivating and other '
          'households. In quarterly state data released afterwards, its qualitative prediction holds, but the slope exceeds the prediction. The model implies that welfare gains read from women’s '
          'rising employment are overstated and that more employment for women narrows the gap only through non-farm work.',
    'area': 'welfare'},
   {'t': 'Does Public Debt Buy Itself? Bank Liquidity Rules and Fiscal Transmission',
    'co': 'with Ivy Sabuga',
    'note': '',
    'ab': 'Many banking systems require banks to hold government securities in proportion to their deposits. Because government spending creates deposits, such a rule turns part of every deficit '
          'into mandated demand for the debt that financed it. We model this feedback in general equilibrium. A binding requirement absorbs part of new issuance and lowers the yield at which the '
          'rest is placed. It also taxes deposits, so private borrowers share in the lower yield only to the extent that depositors compare deposit rates with government yields. A slack requirement '
          'has no effect at the margin. Tightening a binding requirement raises welfare only if non-bank investors demand a premium for holding government debt above a threshold, which is 39 to 47 '
          'percentage points at our baseline. In India, each rupee of deficit spending adds 0.23 rupees to bank deposits, and 38 per cent of the resulting fall in the government yield reaches bank '
          'borrowers. Banks near the floor held two-thirds of deposits in 2011 and less than five per cent from 2018, and holdings did not fall when the floor was cut. On our calibration the mandate '
          'absorbed half a per cent of deficits over 2001–2025.',
    'area': 'banking'},
   {'t': 'Who Pays for Bad Weather? Rainfall, Own Revenues and the Limits of Fiscal Insurance in Indian States',
    'co': '',
    'note': '',
    'ab': 'Subnational governments bear much of the fiscal risk from weather, yet the transfers they receive are typically set in advance. I study how rainfall shocks reach Indian state budgets and '
          'what this implies for fiscal insurance. A model of a state government that smooths spending under a fiscal rule characterizes when the rule binds, how much of a revenue shock reaches '
          'spending, and the welfare value of insurance; it also shows that transfers indexed to rainfall, unlike transfers indexed to revenue, insure states without weakening tax collection. Using '
          'budget accounts for twenty-six states between 2004-05 and 2022-23, I find that rainfall moves states’ own tax revenue with a lag of one to two years, more strongly in states with rain-fed '
          'agriculture, while central transfers do not respond. A twenty percent rainfall shortfall lowers own tax revenue by about 2.6 percent after two years. The estimate survives bootstrap, '
          'randomization and spatially robust inference but is weaker within regions. Relief spending rises after wet years, and there is no robust response of public investment. Because revenue '
          'risk is small relative to spending, the welfare gain from full insurance is below a tenth of a percent of spending per year.',
    'area': 'climate'},
   {'t': 'Do Public Bank Mergers Cut Costs? Theory and Evidence from India’s 2017–2020 Consolidation Wave',
    'co': '',
    'note': '',
    'ab': 'Between 2017 and 2020 the Government of India merged twenty public sector banks into six, arguing that larger banks would be more efficient. This paper asks what the consolidation '
          'delivered. I develop a model of a state-owned bank that merges under employment protection: duplicated overhead can be eliminated, but redundant staff leave only through attrition. The '
          'model shows that merger effects can be identified against unmerged banks and gives sharp predictions for costs, headcount, margins and the composition of costs, together with a welfare '
          'criterion. I test these predictions on a bank-level panel for 2010–2025, using a staggered difference-in-differences design with exact randomisation inference and synthetic '
          'difference-in-differences, and I separate merger effects from the COVID-19 shock. Operating costs fell by about 0.2 percentage points of assets, roughly a tenth of their pre-merger level, '
          'with no change in headcount, margins or profitability. Margins bound productivity gains below eight percent. Costs fell proportionally across labour and non-labour items, which rejects '
          'pure overhead consolidation. Ownership-level consolidation without changes in employment rules yields limited efficiency gains.',
    'area': 'banking'},
   {'t': 'Quotas and the Last Mile: India’s Unbanked-Rural-Centre Rule and the Placement of Bank Outlets',
    'co': '',
    'note': '',
    'ab': 'Since 2011 the Reserve Bank of India has required banks to open at least a quarter of their new outlets in unbanked rural centres: centres with fewer than ten thousand inhabitants that '
          'have no banking outlet. In 2017 the rule switched its population reference from the 2001 to the 2011 Census and began to count outlets run by business correspondents. This registered '
          'report proposes to estimate how the rule shapes where banks place outlets. A model of outlet choice under a placement quota shows that the quota acts as a shadow subsidy to unbanked rural '
          'centres. It predicts a discontinuity in outlet openings at the population cutoff that is absent for already-banked centres and for regions where the cutoff does not apply. The design '
          'combines a regression discontinuity at the cutoff with a difference in discontinuities across the two policy regimes. This removes other policies tied to the same threshold. The paper '
          'specifies hypotheses, estimators, validity tests, multiple-testing corrections and simulated power before any outcome data are examined. The answers will inform the design of access '
          'mandates in India and elsewhere.',
    'area': 'inclusion'},
   {'t': 'Openness Needs Partners: Language Conflict, Migration and Federal Language Policy in India',
    'co': '',
    'note': '',
    'ab': 'Disputes over language recur in India’s non-Hindi states and now unfold on social media. This paper develops a theory of how such a dispute changes engagement across languages in a '
          'multilingual federation. Users in communities defined by state and language choose whether to engage with content in another language. Engagement is two-sided, so its value rises with the '
          'openness of the other side, and openness is costly when language identity is politically salient. Because a contact between two communities counts identically from either side, the '
          'Hindi-speaking public has few contacts per member with any single regional language. A rise in natives’ salience lowers openness among natives, Hindi-speaking migrants and the '
          'regional-language diaspora, while the per-capita response of the Hindi-speaking public is small unless national actors raise its own salience. Migration raises natives’ openness at low '
          'migrant shares and lowers it above a threshold set by perceived threat. Strong complementarities can make temporary disputes permanent; feeds organised by language can remove this '
          'possibility. Equilibrium openness is inefficiently low, and a subsidy to engagement restores efficiency. A central language mandate raises welfare only where regional parties are weak, so '
          'uniform mandates are dominated by state-specific ones.',
    'area': 'development'},
   {'t': 'Political Shocks, Identity Salience and the Architecture of Social Networks: A Theory of Multidimensional Interaction, with Evidence from Catalonia and Applications to India',
    'co': '',
    'note': '',
    'ab': 'Political events can reorganise who listens to whom online. Menéndez et al. (2025) show that the 2017 Catalan referendum and the police violence that accompanied it doubled cross-language '
          'retweeting between Catalan- and Castellano-speaking Twitter users, while the Barcelona terror attack two months earlier did not. This paper develops a theory of why. Users reshare content '
          'according to a salience-weighted sum of identity matches along several dimensions: region, language, religion and stance on live political issues. Shocks act by re-weighting these '
          'dimensions. The model delivers five results. First, the relative resharing rate under network exposure, the statistic of Menéndez et al. (2025), identifies changes in identity salience, '
          'while the uniform-exposure version is biased by a computable coverage ratio. Second, shocks that move only supply and attention leave conditional rates unchanged and act through crowding '
          'out, as the terror attack did. Third, identity shocks close cross-group channels in a predictable order across four dyad classes defined by state and language, and they can open channels '
          'only through salience displacement: lowering the weight of a dividing dimension. Fourth, splitting resharing by the stance of the origin account yields a sharp bound; applied to the '
          'Catalan estimates, it implies that the shock-relevant stance was held by at least 70 percent of Catalan and 67 percent of Castellano resharers, well above their left-wing shares. Fifth, '
          'because cross-group exposure feeds back into link formation, temporary shocks can permanently integrate or fragment networks; platform design that partitions feeds by language removes '
          'this hysteresis. I apply the framework to India’s multilingual federal setting and derive testable predictions for linguistic, federal, communal, agrarian and non-political shocks.',
    'area': 'development'},
   {'t': 'Should Monetary Policy Lean Against Financial Instability When Banks Are Already Fragile?',
    'co': '',
    'note': '',
    'ab': 'Raising interest rates to contain a credit boom can also weaken banks. We study this trade-off in a New Keynesian model in which a higher policy rate restrains new credit but raises '
          'defaults on existing loans and changes bank capital through bond valuations and lending margins. Optimal policy compares two sufficient statistics: the reduction in crisis risk from '
          'slower credit growth, and the increase in crisis risk and severity from weaker bank capital. The second rises with the default rate on the existing loan book, so leaning against the wind '
          'is optimal only below a fragility threshold, and never if tightening erodes capital enough on its own. We discipline the model with Indian bank-level and aggregate data. Point estimates '
          'of the default response rise from low to moderate fragility, and bank margins do not widen after rate increases. Under the assumptions most favourable to leaning, the threshold is an '
          'annual fresh-slippage rate of about 1.6 per cent, exceeded in every year from 2007 to 2023; if capital lowers crisis probability as much as India’s point estimate implies, leaning is not '
          'optimal at any observed fragility. Estimates are imprecise, especially at today’s low fragility.',
    'area': 'banking'},
   {'t': 'Liquidity Regimes and the Transmission of Supply-Side and Demand-Side Uncertainty Shocks: A Nonlinear Structural Framework for India',
    'co': '',
    'note': '',
    'ab': 'A theory of liquidity creation under two-source uncertainty predicts that intermediaries’ liquid-asset shares and the spread between overnight rates and long-asset returns respond to '
          'demand-side uncertainty but not to supply-side uncertainty, and that the spread response is absent when system liquidity is abundant. This paper develops the empirical framework needed to '
          'test those predictions in India. Supply and demand shocks are identified by the time variation in their volatilities, which identifies the impact matrix without exclusion restrictions, '
          'and are labelled by sign restrictions on impact. Their log-volatilities are latent autoregressions whose levels may differ across regimes and which feed back into the conditional mean, so '
          'that their innovations are structural supply-side and demand-side uncertainty shocks. All conditional-mean parameters switch when the spread between the overnight rate and the policy '
          'rate, which is itself in the system, crosses an estimated threshold, so that regimes evolve endogenously along impulse-response paths. We prove identification under an explicit scale '
          'normalization, derive the posterior sampler, define generalized impulse responses and variance decompositions, and specify a model-free local-projection check using gold- and oil-based '
          'event proxies. Hypotheses are stated against the theory’s proved results, with conjectures labelled as such, and the estimation protocol is fixed before estimation.',
    'area': 'markets'},
   {'t': 'Fast Bonds, Slow Loans',
    'co': '',
    'note': '',
    'ab': 'New bonds are priced at market yields on the day of issue, while Indian bank loans are priced off benchmarks that adjust to monetary policy slowly; since 2019, regulation has also '
          'required large, highly rated firms to raise a quarter of incremental borrowing through bonds. This paper asks how this gap in repricing speed shapes the transmission of monetary policy to '
          'corporate borrowing and equity values. A model of a firm choosing between bonds and loans shows that a surprise tightening lowers the bond share if and only if loan pass-through is low '
          'relative to bond pass-through, pushes the weakest-rated issuers out of the bond market, lowers equity values more for bond-reliant firms, and makes a bond mandate bind when it raises '
          'exposure. With high-frequency shocks for 98 Reserve Bank of India announcements in 2012–2026, the gap is large: a 25-basis-point surprise raises the one-year government yield by 42 basis '
          'points within the month but the largest banks’ base rate by 2. Stock prices fall after path surprises, and tightening hurts highly levered large firms more. Yet across 545 issuers, '
          'issuance, the debt mix, and bond-reliant firms’ returns show no detectable response.',
    'area': 'firms'},
   {'t': 'Published Votes and Future Policy at India’s Monetary Policy Committee',
    'co': '',
    'note': '',
    'ab': 'The Reserve Bank of India’s Monetary Policy Committee names, with each decision, every member who voted against it and the change he voted for. In its 62 rate-setting meetings from '
          'October 2016 to October 2026, the balance of dissent pointed one way at 23 meetings, and the next decision moved that way at 3 and the opposite way at 6. We ask when a published dissent '
          'predicts the next decision once the current decision is known. Under majority voting with the Governor’s casting vote, the adopted rate shows which rate a majority bloc chose but not how '
          'far the other members’ assessments lie from it, and a dissent reveals part of that remainder. Because dissenters lean against moves that policy then continues, this information appears '
          'only once the momentum of policy is held fixed. The slope of the next policy change on the vote skew, the average gap between members’ votes and the decision, is −0.75 unconditionally and '
          '1.24 conditionally: one dissent for a 25 basis point cut at a hold lowers the expected next change by about 5 basis points. The slope rises when each member’s predictable dissent is '
          'removed, falls to between 0.72 and 1.65 with a broad set of macroeconomic controls, and has two-sided p-values of 0.05 to 0.24 across methods that allow for serial dependence. The vote '
          'does not predict subsequent inflation or industrial production. Forecasters’ expectations move with the vote but their errors do not, and bond yields show no detectable response to it. '
          'The evidence is consistent with the interpretation that much of the predictive content of dissent is anticipated by professional forecasters and financial-market participants, although '
          'the available data do not permit this interpretation to be established conclusively.',
    'area': 'policy'},
   {'t': 'Macroeconomic Uncertainty and the Distribution of Expectations in India',
    'co': '',
    'note': '',
    'ab': 'Evidence shows that professional forecasters and households become more pessimistic when macroeconomic uncertainty rises. We ask whether this holds in India and what the cross-section, '
          'the source and the timing of the responses reveal. When agents act on the worst case among models within an entropy bound that grows with uncertainty, ambiguity moves expectations in the '
          'direction that hurts them whatever the source, whereas news about fundamentals moves them in the direction implied by the source. We test this with the Reserve Bank of India’s survey of '
          'professional forecasters, 493,008 responses from 92 rounds of its household inflation expectations survey, and measures of global supply-side and demand-side uncertainty built from world '
          'gold and oil prices on 504 event days from 1987 to 2026, including Indian events; India imports most of its oil and nearly all of its gold. Household inflation expectations fall with '
          'demand-side uncertainty and rise with supply-side uncertainty, and the difference is significant throughout their distribution with wild cluster bootstrap inference: the pattern of news, '
          'not of ambiguity. The response of their dispersion to market volatility peaks one round later, which the model’s timing does not predict. Professional forecasts respond significantly to '
          'neither source.',
    'area': 'policy'},
   {'t': 'Mandated Corporate Giving, Monsoon Shocks, and Public Disaster Relief in India',
    'co': '',
    'note': '',
    'ab': 'India requires large companies to spend two percent of their profits on social projects and directs them to favour the areas where they operate. Since 2019 disaster management has been an '
          'explicitly listed eligible activity. We ask whether mandated spending responds to local climate shocks as disaster finance would. We develop a model of mandated giving in which firms '
          'allocate a fixed budget across the districts they serve, and show that the mandate turns the crowding out of private giving by public relief into displacement of spending toward other '
          'districts. The model maps the response of firm–district spending to local shocks into a composite of the weight firms place on local need, the share of need covered by public relief and '
          'delivery costs. Linking 36,664 project records for 693 companies over the financial years 2014–15 to 2020–21 to district monsoon rainfall and state relief expenditure, we find that public '
          'relief rises with monsoon shocks, while corporate spending does not respond. The estimates rule out increases larger than one fifth of the baseline probability of spending in the '
          'predetermined footprint, show no reallocation within firms, and show no larger response where public relief capacity is weak. Mandated corporate spending is therefore not a substitute for '
          'public disaster relief.',
    'area': 'climate'},
   {'t': 'Trading Without Learning',
    'co': '',
    'note': '',
    'ab': 'Among Indian retail options traders, more experience is associated with more losers: 91.0 percent of first-year traders and 96.5 percent of fourth-year traders have a cumulative net loss. '
          'I ask why traders who keep losing keep trading. In a model, traders learn about their skill from profits, may underweight losses, and may value trading itself. Applied to regulator '
          'statistics covering 1.68 crore traders, the model attributes the rise in loss shares mainly to cumulating negative expected returns. Fewer than 10 percent of traders have non-negative '
          'expected returns, and selection on skill operates only at the first exit. Traders with large losses continue as often as those with equally large gains, which calibrated models match only '
          'when beliefs barely respond to evidence. Experienced traders lose 36 percent less per rupee but trade 3.6 times as much. A uniform transaction tax removes only the part of the welfare '
          'cost due to the average bias, and a minimum contract size raises the losses of overconfident traders who stay. After India’s 2024 reforms, fewer individuals traded, but individuals’ share '
          'of index-option trading did not fall, and traders kept buying similar options at about two and a half times the rupee stake per contract.',
    'area': 'markets'},
   {'t': 'Trust Without Verification',
    'co': '',
    'note': '',
    'ab': 'Nine in ten Indian investors find social-media financial influencers at least moderately credible and six in ten act on their advice, yet only 2 to 6 percent of prominent influencers are '
          'registered. I ask why a market for free financial advice rewards the least informative advisers, and which regulations change that. In an equilibrium model, influencers choose how '
          'sensational to make their content. Sensationalism draws the limited attention of naive followers, who trade on what they hear, and repels sophisticated followers, who value information. '
          'Influencers without skill are the most sensational because they have no sophisticated audience to lose. When the naive share of followers exceeds a threshold, they attract larger '
          'audiences than skilled influencers, and their naive followers are made worse off. Removing trade-linked revenue and penalizing sensationalism reduce it. Registration labels change where '
          'sophisticated followers look but not what influencers say. In 248 recommendations by a network the regulator sanctioned, volume rose 2.6-fold and prices 4.6 percent within three days, but '
          'subsequent returns were indistinguishable from zero. On a social investing platform, sensational messages draw more attention without being more accurate, and followers rise with '
          'sensationalism and fall with accuracy.',
    'area': 'markets'},
   {'t': 'Monetary Policy and the Direction of Technological Change in Polluting Firms',
    'co': '',
    'note': '',
    'ab': 'This paper asks whether monetary policy surprises change the composition of corporate technological investment along the pollution gradient, and in particular whether they shift '
          'adjustment onto the pollution-control spending of the most polluting firms. A model of a firm that allocates scarce finance across physical capital, two kinds of research and pollution '
          'control shows that theory alone cannot sign this effect: stricter regulation of dirtier activities protects their pollution control, whereas its greater reliance on borrowed funds exposes '
          'it. The model derives the exact condition under which the second force dominates. I test it with 104,705 firm-years of Indian non-financial firms over 2003–2025, combining high-frequency '
          'monetary policy surprises with the regulator’s pollution categories. Among firms that spend on pollution control, a contractionary surprise to the current policy rate lowers that spending '
          'more in dirtier categories, and the estimate survives randomisation inference that permutes the surprises across years. It also survives controls for long-term interest rates unrelated to '
          'the surprises, but halves when the level of the bond yield, which moves with the surprises, is controlled for. Research, technology purchases and capital expenditure show no robust '
          'gradient. The results support adjusting environmental subsidies to the monetary cycle.',
    'area': 'firms'},
   {'t': 'Pure Monetary Shocks, Central Bank Information, and Corporate Zombification: Evidence from India',
    'co': '',
    'note': '',
    'ab': 'Does monetary tightening push indebted firms into financial distress and turn distressed firms into zombies? I combine quarterly accounts of more than 3,000 listed Indian non-financial '
          'firms over 2009–2026 with high-frequency monetary policy surprises from the overnight indexed swap market. Raw surprises yield a puzzle: unexpected tightening is followed by higher '
          'interest bills but also by higher sales and, for one surprise measure, by fewer zombie entries. Using announcement-day stock market reactions, I split each surprise into a pure monetary '
          'component and a component conveying the central bank’s information about demand. The two components have opposite effects. A pure monetary tightening of typical size raises the '
          'probability that a firm whose operating profit covers its interest expense becomes distressed within a year by almost a quarter of its baseline; an information tightening lowers it '
          'similarly and raises sales. Both effects are larger for firms with higher interest burdens, but not for firms with more short-term debt. Zombie entry rises more among firms relying on '
          'public-sector banks after pure monetary tightenings of the expected policy path, but not under a credit-terms definition of zombies. A model with optimal policy, operating leverage and '
          'lender forbearance accounts for the main patterns.',
    'area': 'firms'},
   {'t': 'After the Clean-Up: Bad Loans and the Uneven Normalisation of Bank Balance Sheets in India’s Two Bad-Loan Recovery Episodes',
    'co': '',
    'note': '',
    'ab': 'When reported asset quality recovers after a bad-loan crisis, do bank balance sheets return to their earlier composition? I match the Reserve Bank of India’s bank-wise statistics to CMIE '
          'Prowess (3,762 bank-years, 159 banks, FY1979–FY2025) and study two observed recovery episodes. The gross non-performing asset (NPA) ratio of domestic commercial banks fell from 10.2 to '
          '2.2 percent over FY2001–FY2008 and from 11.4 to 2.2 percent over FY2018–FY2025. In the first episode the loan share of assets rose by 18 percentage points and securities held above the '
          'statutory liquidity floor fell from 10 to 2 percent of deposits; in the second the loan share rose by 5 points and holdings above the floor stayed at 6–9 percent. An exact decomposition '
          'shows that the second improvement relied heavily on write-offs: for a fixed set of banks the ratio would have ended at 7.8 rather than 1.9 percent had written-off loans stayed on the '
          'books. At the bank level, with ownership-by-year fixed effects and small-cluster bootstrap inference, a bank with one standard deviation more slippage in FY2011–FY2024 has a loan share '
          'about 1 percentage point lower five years later, even after its NPA ratio has normalised (joint test across horizons p < 0.001). The loan stock is lower at one and three years but not '
          'detectably at five, so the long-run difference is one of composition rather than lending volume. The association is concentrated in public-sector, low-capital and Prompt-Corrective-Action '
          'banks and in slippage recognised before 2015, and it is not robust to bank-specific trends. There is no robust association with government-securities holdings. The evidence documents '
          'uneven balance-sheet normalisation, not credit-supply effects.',
    'area': 'banking'},
   {'t': 'Timing, Stance and Liquidity: Monetary Policy News and India’s Government Bond Yield Curve',
    'co': '',
    'note': '',
    'ab': 'Long-term government bond yields in India stayed far above the policy rate in 2026 while banks held surplus liquidity. Using daily yields from the Clearing Corporation of India at '
          'maturities from one to thirty years and identified monetary policy surprises, I show that surprises about the current policy decision move yields up to five years and fade by ten years, '
          'whereas surprises about the policy path move the whole curve. Day-to-day changes in overnight liquidity have negligible effects on yields, while persistent liquidity regimes are '
          'associated with yield changes that are largest at short and medium maturities. I interpret these facts in a dynamic preferred-habitat model in which banks hedge short-horizon rate risk '
          'but bear the risk of persistent changes in the policy stance, their capacity to bear that risk depends on capital, and liquidity conveys information about policy. Fitted to the yield '
          'curve, the model prices the stance as reverting faster than the policy rate does, which attenuates the transmission of stance changes to long yields. How much of the long-term spread is a '
          'term premium depends on the unobserved long-run policy anchor, and the effect of forward guidance depends on how far long-term investors’ reservation yields move with that anchor, which '
          'the data do not pin down.',
    'area': 'markets'},
   {'t': 'Phantom Pupils: What India’s Switch to Student-Level Records Reveals about Administrative Enrolment Data',
    'co': '',
    'note': '',
    'ab': 'Administrative enrolment counts drive fiscal transfers, teacher deployment and the official statistics used to monitor education systems, yet they are rarely audited. In 2022-23 India '
          'replaced school-level aggregate reporting in its Unified District Information System for Education (UDISE+) with records for each individual student, de-duplicated with a unique education '
          'identifier and, voluntarily, Aadhaar. We use this verification shock to measure the extent and anatomy of over-reporting in the world’s largest school system. Combining '
          'state-by-management-by-level tables from seven annual reports (2018-19 to 2025-26), which we digitise and validate exactly against published totals, with single-age enrolment tables for '
          '2012-13 to 2021-22, we document five facts. First, grade 1–12 enrolment fell by 14.1 million (5.5%) in the first year of student-level records, after a decade in which it never left the '
          'range 248.3–260.6 million; relative to the demographic trend the shortfall is 12.3 million and it never reversed. Second, the decline is steepest in the youngest grades—7.7% in primary, '
          '5.0% in upper primary and 1.5% in secondary—the opposite of the age profile of genuine dropout, and this gradient appears in 18 of 22 large states. Third, the decline is not concentrated '
          'in government schools: private unaided schools lost 6.4% of recorded pupils against 4.4% in public schools, and a stacked design finds no evidence of a disproportionate decline in '
          'publicly funded elementary grades. Fourth, states in which fewer pupils had an Aadhaar number recorded in 2022-23 continued to shed records in the following year, although this pattern '
          'depends heavily on Bihar. Fifth, because teacher counts did not change, the verification mechanically reduced the measured pupil–teacher ratio and broke the official series on repetition, '
          'dropout and promotion. Under transparent cost norms, the records removed from publicly funded elementary grades correspond to Rs 7.3–15.3 billion a year in meal, uniform and textbook '
          'entitlements. The evidence points to accumulated duplicate and stale records, especially during years when schools could not be inspected, rather than to fabrication driven only by '
          'government per-pupil funding.',
    'area': 'welfare'},
   {'t': 'Local Food Prices and Inflation Expectations: Evidence from Households, Professionals, and Markets in India',
    'co': '',
    'note': '',
    'ab': 'Food is close to half of India’s consumer price index, and its prices are the most volatile and most visible in the economy. Do food price shocks move inflation expectations? We combine '
          'city-level and respondent-level household survey data, state and city consumer prices, district rainfall, professional forecasts, government bond prices and a daily machine-coded measure '
          'of inflation news. Within survey rounds, households in cities facing higher local food inflation do not expect higher inflation a year ahead, whether local prices are measured by state '
          'urban consumer prices (survey rounds 2015–2026) or by city price indices (2021–2026); the 95 percent upper bounds rule out effects above about 0.2 percentage points for a '
          'one-standard-deviation local shock. Perceived current inflation responds weakly to state food prices but not to city prices. In respondent-level data, we find no evidence that '
          'expectations of rising food prices are more strongly tied to expected inflation than expectations for other goods and services, except among homemakers. Professional forecasters look '
          'through national food shocks beyond the current year, and we find no response of bond prices. Local food price shocks do not move households’ one-year expectations, and professionals and '
          'markets look through food shocks.',
    'area': 'policy'},
   {'t': 'Closing the Window: Deadline Purchases, Grandfathered Tax Status, and the Taxation of High-Premium Life Insurance in India',
    'co': '',
    'note': '',
    'ab': 'Tax reforms are almost always announced before they take effect and almost always grandfather existing contracts. When the taxed object is a long-lived savings contract, the combination '
          'creates a closing window in which households can lock in the old tax treatment for the life of the contract. We study the 2023 Indian reform that removed the income-tax exemption on the '
          'maturity proceeds of new traditional life-insurance policies with annual premia above Rs 5 lakh, announced on 1 February 2023 and effective for policies issued from 1 April 2023. Using '
          'insurer-by-month new-business data for twelve insurers covering 89.0% of the market, we compare insurers whose pre-reform clientele bought large policies with insurers selling small '
          'policies. In February–March 2023, individual regular-premium sales of high-ticket insurers were 42.3% above their own seasonal counterfactual, against −2.8% for low-ticket insurers; the '
          'difference is about nine standard deviations of its placebo distribution in other years. The pooled difference-in-differences estimate is 32.0 percentage points (wild cluster bootstrap p '
          '= 0.022; exact randomization p = 0.006). The response operates mainly on the intensive margin: premium rose 81.9% year-on-year in March while the number of policies rose only 15.1%. '
          'Strikingly, we detect no payback in the months after the deadline, and the data rule out a full reversal within the first 1.1 years. A placebo reform in 2021 that took effect on the day '
          'it was announced produced no bunching at all. We interpret these facts through a model in which grandfathering lets households pull purchases forward from the distant future, so that the '
          'missing mass is spread thinly over many years. A calibration suggests that the window grandfathered roughly Rs 227.0 billion of lifetime premia with a present value of foregone tax of '
          'about Rs 22.0 billion under central assumptions. The design lesson is general: for taxes on long-lived contracts, the notice window, not the statutory rate, governs how much of the base '
          'is eroded.',
    'area': 'welfare'},
   {'t': 'Exit or Substitution? Funding and Credit-Market Stress in Indian Debt Mutual Funds',
    'co': '',
    'note': '',
    'ab': 'When money markets tighten, debt-fund investors can leave the sector, switch categories, or stay while managers rebalance. We ask which of these margins respond to two empirically '
          'distinct forms of stress: interbank funding stress and stress in the pricing of non-sovereign money-market paper (credit-market stress). Using Indian money-market data, industry debt '
          'holdings and gross flows of sixteen debt-fund categories, we find that a one-standard-deviation credit-market stress innovation is associated with higher redemptions from duration and '
          'credit funds, equal to 15–23% of their mean, with no detectable change in sector net flow. It survives block-bootstrap inference, most alternative shock definitions and the exclusion of '
          'each stress episode, and is carried by the certificate-of-deposit spread over Treasury bills, to which both legs contribute; redemptions also predict subsequent credit-market stress '
          '(outside 2020, weakly and only for credit funds), consistent with feedback. Funding stress is associated with lower subscriptions to non-cash funds; evidence of sector-wide contraction '
          'and of within-sector substitution is weaker. As descriptive event evidence, the private-credit share of the industry’s debt book fell 6–10 percentage points after the 2019 and 2020 '
          'episodes. A stylised model rationalises these patterns and implies state-contingent redemption fees. The estimates are conditional associations, not causal effects.',
    'area': 'markets'},
   {'t': 'Beyond Achievements: A Dynamic Network Theory of Human Welfare, Flourishing and Resilience',
    'co': '',
    'note': '',
    'ab': 'Composite welfare measures add achievements across domains, so a gain in one domain is valued the same whatever happens in the others. This paper replaces that assumption with a dynamic '
          'network in which economic, health, social, institutional, environmental and psychological welfare generate one another over time, possibly conditional on meeting basic needs. The central '
          'result is that the interdependencies that create value are the same ones that amplify adverse shocks. A network of mutually reinforcing links therefore never insures, and a link protects '
          'only when its source moves against the shock. Four further propositions characterise the value of links, needs-dependent conversion, welfare traps and the choice between strengthening '
          'links and raising levels. I estimate the network within 139 countries over 2006–2023, using Gallup measures of social support and of evaluative, hedonic and autonomy-related well-being. '
          'Cross-domain links are jointly significant. In the estimated network, a psychological shock implies a loss about twice its loss without links; this multiplier exceeds one in all '
          'measurement, sample, rolling-window and weighting variants and up to the stability constraint. Economic amplification is less robust. Needs-dependent links, a stable hub, better forecasts '
          'of life evaluation and prediction of pandemic losses from pre-shock architecture are not established.',
    'area': 'welfare'},
   {'t': 'Beyond Achievements: Welfare Networks and Inequality Aversion',
    'co': '',
    'note': '',
    'ab': 'Composite welfare indices value an achievement in one domain independently of what it does to the others. This paper evaluates states and distributions when welfare domains produce one '
          'another over time. Linearity and stationarity characterise forward welfare as achievements valued through the network’s propagation operator. The network-adjusted index ranks all states '
          'as the achievement index does if and only if the weights are a left eigenvector of the network. When all links are nonnegative and the needs-dependent ones strengthen as basic needs are '
          'met, forward welfare is supermodular in needs and achievements, so a utilitarian evaluator weakly favours correlation-increasing switches; aversion to them requires relative inequality '
          'aversion above a network-determined threshold that is never below one. For given weights, one distribution is at least as good as another under every nonnegative network if and only if, '
          'in every domain, the per-capita achievement held by those whose needs satisfaction exceeds any threshold, and the mean, are at least as large. This criterion needs no estimate of the '
          'network. Across 139 countries the ranking condition is rejected. Between 2010 and 2019 mean achievement rose in five of six domains, yet 2019 dominates 2010 in only three.',
    'area': 'welfare'},
   {'t': 'Schooling Pays Less Where Basic Needs Are Unmet: A Network Measure of Welfare',
    'co': '',
    'note': '',
    'ab': 'Composite welfare indices credit a year of schooling at the same rate everywhere. In the India Human Development Survey, among households in the same village, a year of adult schooling is '
          'associated with 1.2 percent higher consumption seven years later in the poorest households and 3.8 percent in the best-off. I build a welfare measure in which dimensions form a network '
          'whose links are weakened when basic needs are unmet. With these gates held fixed, forward-looking welfare is a centrality of each person’s own network, the welfare the links produce is '
          'attributed exactly to links, and societies with identical achievements can differ in welfare. The household returns rise mainly above one and a half times the poverty line and do not '
          'flatten, so the data do not support a gate at the poverty line; for social ties the estimates have the opposite sign. Across 153 countries, evidence for gating is fragile. Applied to 149 '
          'countries, the measure ranks them much as the Human Development Index does, but moves countries with widespread undernourishment down, mostly because it counts basic needs and partly '
          'because of gating.',
    'area': 'welfare'},
   {'t': 'Owner Leverage and Corporate Investment: Pledged Promoter Shares and Monetary Tightening in India',
    'co': '',
    'note': '',
    'ab': 'Controlling shareholders in many emerging markets borrow against their own shares. This paper asks whether such owner-level leverage, which does not appear in the firm’s accounts, affects '
          'corporate investment and valuation when the value of the collateral falls. Using quarterly disclosures of pledged promoter shares for Indian listed firms from 2009 to 2026, I use '
          'high-frequency monetary policy surprises around Reserve Bank of India announcements as common shocks to collateral values. After a one-standard-deviation tightening, firms with 10 '
          'percentage points more of their shares pledged accumulate 0.73 percentage points less capital over three years. The investment response survives industry-by-period fixed effects and '
          'controls for financial constraints and business-group affiliation, is larger among pledging firms, and from the second year is concentrated where promoters hold smaller stakes. These '
          'firms also underperform in the stock market over the following three months, an effect concentrated in announcements from 2020 that does not reverse within a year. A model in which a '
          'tightening reduces the promoter’s spare borrowing capacity is consistent with the investment results and with the absence of forced sales.',
    'area': 'firms'},
   {'t': 'Pledged Promoter Shares and the Transmission of Monetary Policy: Collateral Fragility in Indian Equity Markets',
    'co': '',
    'note': '',
    'ab': 'In many emerging markets the controlling shareholders of listed firms borrow against their own shares. This paper studies the channel of monetary transmission that such borrowing creates, '
          'which runs through the owner’s balance sheet rather than the firm’s. In a model of a promoter whose loan is secured by pledged shares, monetary policy moves the price of a pledged stock '
          'by more than its fundamental value because it changes the probability of a margin call; the effect is larger for tightening than for easing and lasts only until the threat of forced sales '
          'passes. Using quarterly disclosures of pledged promoter shares for Indian listed firms from 2009 to 2026 and high-frequency surprises around Reserve Bank of India announcements, I find '
          'that after a one-standard-deviation tightening, firms with 10 percentage points more of their shares pledged underperform by a quarter of a percentage point after three months, while '
          'easing has no such effect. Their capital stock also falls more after a tightening, and the gap widens for three years. The price effect is concentrated in announcements from 2020, where '
          'it does not reverse within a year, contrary to the model, and forced sales do not show up in ownership data.',
    'area': 'firms'},
   {'t': 'Wrong Address: Climate Shocks and the Balance Sheets of Indian Firms',
    'co': '',
    'note': '',
    'ab': 'Plant-level studies show that heat lowers industrial output in India, and bank-level studies show that lending to climate-sensitive sectors predicts non-performing assets. Whether local '
          'weather extremes weaken the balance sheets of the firms to which banks lend has not been measured. We combine eleven years of financial statements for 5,437 non-financial Indian firms '
          'with district-level indices of extreme heat, extreme rainfall and drought built from daily gridded meteorological data, and estimate within-firm effects of exposure in the district of the '
          'registered office on the Altman Z-double-prime score. The share of extreme-heat days rose from 10.5 to 16.7 percent of the year between 1986–2014 and 2015–2025. Yet top-quartile exposure '
          'lowers the score by a statistically insignificant 0.10 points, and the 95 percent confidence interval excludes effects larger than 0.02 standard deviations. No effect appears where '
          'registered offices are most likely to coincide with production, we find no evidence that insurance buffers exposure, and firms in energy-intensive or climate-sensitive sectors are not '
          'more affected. Physical-risk indicators assigned at the registered office therefore do not identify climate-fragile borrowers in India; supervisory early warning requires plant- and '
          'loan-level location data.',
    'area': 'climate'},
   {'t': 'Heat That No Longer Bites: Extreme Temperature and the Balance Sheets of Indian Firms, 2001–2025',
    'co': '',
    'note': '',
    'ab': 'Extreme heat lowers the output of Indian factories, and supervisors increasingly treat it as a risk to the firms that banks lend to. This paper asks whether the sensitivity of Indian '
          'firms’ sales and balance sheets to local extreme heat has changed as heat has become more frequent. I combine district-level indices of extreme heat, extreme rainfall and drought, built '
          'from daily gridded meteorological data, with financial statements of 6,492 firms for fiscal years 2001 to 2025 and with factory-level survey data for 2001 to 2010, when factory districts '
          'are reported. In the 2000s, a one-standard-deviation increase in extreme heat lowered factory value added by 2.2 percent and the working-capital ratio of both factories and firms by 0.6 '
          'to 0.9 percentage points; firms located by their registered office show effects of the same sign and similar size as factories. In 2015–2025, when extreme-heat days were a third more '
          'common, the effects on firms’ sales and working capital are indistinguishable from zero, and the declines are statistically significant. Damage functions estimated on earlier data may '
          'overstate the current balance-sheet sensitivity of Indian firms to heat.',
    'area': 'climate'},
   {'t': 'Political Alignment, Information Processing, and Monetary Policy',
    'co': '',
    'note': '',
    'ab': 'When the presidency changes party, Republicans’ and Democrats’ expectations of inflation, business conditions, and unemployment reverse, on average between the October and December '
          'surveys, before the inauguration. In Michigan Survey of Consumers microdata for 2006–2026, the reversal occurs within individuals and comes with a change in how inflation data are read: '
          'opposition partisans weight realized inflation about three times the statistically efficient weight while government partisans weight it close to that benchmark, and the same respondents '
          'do so only in opposition. In an estimated New Keynesian model, partisan level shifts largely offset and partisan updating barely alters transmission.',
    'area': 'policy'},
   {'t': 'Attribution under Precedence: Identifying Who Gets the Credit in Sequential Programmes',
    'co': '',
    'note': '',
    'ab': 'Many social programmes deliver several components over several months, yet their evaluations identify only the effect of the package. When early components raise the productivity of later '
          'ones, the share of that effect owed to each component depends on how their interaction is divided. I take as primitive the precedence structure that a delivery schedule imposes, and '
          'credit each component with its marginal contribution averaged over the delivery orders that respect it. Under the calendar order, four axioms that compare only contemporaneous components '
          'characterize this rule. When admissible programmes are complements, every truncation of the programme receives at least its stand-alone effect. A forward convention credits the gain from '
          'dynamic complementarity to later components and a backward convention to earlier ones. Under supermodularity they are the smallest and largest cumulative credits that core allocations '
          'give to each early block. In a model of skill formation, the gap between them is nondecreasing in complementarity, persistence and baseline skill. The rule is identified if and only if '
          'every admissible truncation is randomized: 22 arms rather than 512 for three components over three months. Bundled evaluations leave each credit anywhere between zero and the total '
          'effect, even when monotonicity and complementarity are imposed.',
    'area': 'welfare'},
   {'t': 'Hedging the Carry Trade: How Leaning Against the Wind Transmits US Monetary Policy to Indian Bond Yields',
    'co': '',
    'note': '',
    'ab': 'Between January 2022 and October 2023 the US ten-year yield rose by three percentage points and India’s by less than one, while the Reserve Bank of India sold dollars to slow the rupee’s '
          'fall. Does leaning against the wind shield domestic long-term rates from US monetary policy or transmit it? In a two-country preferred-habitat model with India as home and an official '
          'currency-demand slope chosen by the central bank, leaning dampens the rupee’s response to US rates but raises their pass-through into Indian term premia, because foreign arbitrageurs are '
          'left holding larger carry positions that they hedge with Indian bonds. When arbitrage capital is ample this cost is of second order; exact solutions show that it barely changes the '
          'optimal slope even when capital is scarce. In the estimated model a 100 basis point cut in the US short rate lowers the Indian ten-year yield by about five basis points, and the Reserve '
          'Bank’s leaning adds less than one. In a panel of five economies, however, spillovers from US yields are smaller where and when central banks lean harder, the opposite of the model’s '
          'prediction: the hedging channel is not the dominant force in the data.',
    'area': 'markets'},
   {'t': 'From Financial Closure to Completion: Project Finance and the Allocation of Public Support in India',
    'co': '',
    'note': '',
    'ab': 'Public support for privately financed infrastructure is often judged by the commercial finance it mobilizes, yet a financed project creates value only if it is completed. I study how '
          'upfront grants, failure payments to lenders, and completion-contingent payments should be combined when completion depends on hidden effort by a developer and hidden monitoring by a '
          'lender, and the capital structure is chosen privately under competitive bidding. Only the net public transfer contingent on completion affects completion incentives; the timing of '
          'payments affects only whether the financing gap closes. In this benchmark, a guarantee matched by a larger completion payment is therefore a pure fiscal-timing device that raises measured '
          'private mobilization without changing completion or expected cost. Under a consolidated budget the optimal transfer is a strictly positive completion payment, combining a Pigouvian '
          'component with a budget-breaking component that corrects free-riding between developer and lender. Guarantees become costly for completion when upfront appropriations and completion '
          'payments are jointly capped, and debt-linked termination compensation of the kind used in Indian concessions rewards leverage and erodes the developer’s stake. Descriptive evidence from '
          'India’s viability-gap funding programme and road project histories is consistent with distinct financing and completion margins.',
    'area': 'development'},
   {'t': 'Rivals and boardrooms: Who drives corporate R&amp;D in India?',
    'co': '',
    'note': '',
    'ab': 'Research and development (R&amp;D) depends on external finance, and firms’ R&amp;D decisions may be linked through different forms of proximity. Using 5,451 Indian listed companies, we '
          'recover 48 latent technology communities from firms’ reported products and raw materials and combine these with product-market similarity, director interlocks, and geographic proximity. '
          'R&amp;D co-moves positively with product-market peers and firms connected through shared directors, with the board association driven by links across business groups. We find no '
          'systematic co-movement with input-technology peers, no robust district effect, and a negative but specification-sensitive association with latent-technology peers conditional on '
          'product-market closeness. Using high-frequency monetary policy shocks, we further find that a firm’s R&amp;D falls more following a tightening when its product-market peers are more '
          'leveraged, holding its own leverage fixed. The estimated peer elasticities imply that financing shocks to R&amp;D are amplified through the network by a factor of about 1.17. These '
          'findings highlight the role of firm networks in the transmission of financing shocks and have implications for monetary policy, bank credit to R&amp;D, and India’s Research, Development '
          'and Innovation policy.',
    'area': 'firms'},
   {'t': 'The Geography of Innovation and Import Competition in India: Evidence from Machine Learning',
    'co': '',
    'note': '',
    'ab': 'Following Autor, Dorn and Hanson (2013b), I ask whether the Indian states most exposed to technology are also the ones most exposed to Chinese import competition. Technology exposure is '
          'measured as corporate R&amp;D intensity, and the analysis covers three periods from FY2001 to FY2025, combining 724,006 firm-years of CMIE Prowess data with UN Comtrade trade flows and '
          'RBI state statistics. Corporate R&amp;D is extremely concentrated: five states account for 81–87 percent of it, and the cross-state Gini coefficient rises from 0.71 to 0.80. Unlike in the '
          'United States, where trade-exposed and technology-exposed labour markets are largely disjoint, the two geographies in India converge over time. The rank correlation between state R&amp;D '
          'intensity and China-import exposure rises from 0.20 in 2001–11 to 0.51 in 2011–21 and 0.70 in 2021–25. The reason is that the China shock shifted toward electronics and machinery and '
          'landed in India’s innovation hubs. I combine unsupervised learning (non-negative matrix factorisation, UMAP, Gaussian mixtures and k-means), supervised learning (gradient boosting '
          'explained with SHAP values) and causal machine learning (double/debiased machine learning and causal forests). The China shock had no detectable effect on firm R&amp;D before 2021. In '
          '2021–25, ten percentage points of additional import penetration reduced R&amp;D intensity by 0.021 percentage points, about 11 percent of the mean. Among listed firms the R&amp;D cut is '
          'three times larger, and they partly switch from making technology to buying it through royalties and technical fees. Their total technology spending still falls. Causal-forest point '
          'estimates are largest for large incumbent R&amp;D performers and for firms in Karnataka, Maharashtra and Telangana, though most group-level intervals include zero.',
    'area': 'development'},
   {'t': 'Refused Bids Follow the News: Debt Auctions and Policy Uncertainty',
    'co': '',
    'note': '',
    'ab': 'Central banks that auction government debt can reject the bids after seeing them, and markets read a rejection as the central bank pushing back against high yields. Yet yields often rise '
          'after rejections. Using the first complete record of an issuer’s rejections, all 828 refusals in auctions that the Reserve Bank of India conducted for the central and state governments '
          'from 2000 to 2026, I show that this puzzle is the result of selection. The Reserve Bank refuses when yields look high, and yields look high most often when news about future rates has '
          'arrived; the news, not the refusal, moves yields afterwards. Three results support this explanation. Refusals follow rising yields, and the yield curve rises before them, not after. '
          'Refusals are followed by higher yields only when the policy path is uncertain: before 2014, and since 2016 the response is larger after a dissent in the Monetary Policy Committee. And '
          'refusals impose no penalty on the refused security and save only a few basis points. Brazilian auctions show the same pattern. Refusals therefore reveal news but cannot serve as exogenous '
          'supply shocks.',
    'area': 'markets'},
   {'t': 'Reserve Averaging, Daily Maintenance Floors, and the Transmission of Liquidity Shocks',
    'co': '',
    'note': '',
    'ab': 'Banks usually meet reserve requirements on average over a maintenance period but must also hold a minimum balance every day. We show that this daily floor decides which liquidity shocks '
          'reach the overnight rate. A bank can shift reserves across days only while its end-of-day balance lies in an averaging band, whose width shrinks with the floor. In a model with '
          'heterogeneous banks and standing facilities, departures of the rate from a martingale are bounded by the probability that banks end the day outside the band. In a two-day economy, the '
          'pass-through of a reversed liquidity shock rises strictly with the floor. At a given average rate, raising the floor increases pass-through, raising the requirement lowers it, and open '
          'market operations leave it unchanged. In a data-disciplined illustrative calibration, moving the floor from 90 to 99 per cent of the requirement raises the daily rate’s standard deviation '
          'from 2.5 to 9.7 basis points while leaving the liquidity absorbed at the target rate almost unchanged. Daily Indian call rates show pass-through with the predicted sign, ordered by the '
          'floor across regimes, although a pooled test cannot separate the floor from liquidity conditions. When India made that move in October 2026, the aggregate reserve balance stopped moving '
          'within the fortnight, and average borrowing at the ceiling facility over the ten days for which data are available was about eleven times its level in the preceding month.',
    'area': 'policy'},
   {'t': 'Common Roads, Private Risk: Infrastructure, Technology Choice, and the Unequal Incidence of Accidents',
    'co': '',
    'note': '',
    'ab': 'Public infrastructure is shared, but households use it through private technologies that depend on wealth, so a common infrastructure improvement has a heterogeneous marginal incidence. '
          'This paper characterizes that incidence for roads and accident risk. Households choose between an exposed mode and an enclosed vehicle, choose crash protection conditional on the vehicle, '
          'and differ in their capacity to absorb pecuniary losses. Protection is a normal good and a substitute for road quality, and households sort into modes by wealth. The proportional '
          'reduction in expected accident losses from a marginal road improvement equals the road-quality semi-elasticity of the household’s own mode, so it is larger below the transport threshold '
          'and deteriorating roads widen accident inequality; this decomposition isolates the ranking of technology-specific sensitivities as the object on which incidence turns. Three results build '
          'on it: an exact condition under which private adaptation by exposed users preserves or reverses the progressive incidence; a common-budget comparison in which, under uniform financing and '
          'a condition on the population distribution of marginal utilities, a marginal coverage expansion raises welfare while a marginal subsidy to private protection does not; and a '
          'classification of dynamic regimes in which, given optimal choices, mode costs decide whether exposure is absorbing and crashes decide the duration of exposed spells.',
    'area': 'development'},
   {'t': 'Do Rural Roads Deplete Groundwater? Evidence from India',
    'co': '',
    'note': '',
    'ab': 'India pumps more groundwater than any other country, and its largest rural infrastructure programme, the Pradhan Mantri Gram Sadak Yojana (PMGSY), completed new-connectivity roads to '
          '72,198 Census villages between 2000 and 2015. Roads lower the cost of reaching markets, which can raise the return to irrigated dry-season farming and therefore to pumping. I ask whether '
          'the roads drew down the water table. I match 40,671 Central Ground Water Board monitoring wells to Census villages and follow 28,138 wells over 1996–2019. Using the staggered completion '
          'of roads and an imputation estimator that is robust to heterogeneous and dynamic effects, I find that a new village road deepened the pre-monsoon water table by 0.18 metres (standard '
          'error 0.09; p = 0.06), about 1.6 per cent of mean depth and roughly three years of the background decline in comparison wells. Post-monsoon levels, after the aquifer has recharged, do not '
          'change. Treated and comparison wells move in parallel for six years before completion (joint p = 0.62), and a placebo that dates every road five years early finds nothing. The estimate is '
          'not robust in every specification: it falls to 0.04 metres in the subsample of wells observed in at least 18 years, and the population-threshold regression discontinuity, although it '
          'moves roads, is far too imprecise to test groundwater outcomes. The evidence rules out large depletion from village roads: the 95 per cent confidence interval excludes effects deeper than '
          '0.36 metres.',
    'area': 'development'}]),
 ('Bulletin articles',
  [{'t': 'RBI Monetary Policy Shocks Move Prices, Output and Credit',
    'co': '',
    'note': '',
    'area': 'policy',
    'ab': 'When the Reserve Bank of India (RBI) sets its policy rate above what its own reaction function implies, output falls whether or not the economy is in a crisis, but consumer prices fall '
          'mainly when the departures occur in crises. The departures are measured for every policy decision from April 1998 to October 2026 against the rule of the policy regime in force, using the '
          'forecasts available before each decision. Across five estimation methods, a departure of one standard deviation (17 basis points in a quarter) lowers consumer prices by 0.25–0.4 per cent '
          'after a year, real GDP by 0.4–1.5 per cent after two years and bank credit by about 1 per cent. When the decisions of the global financial crisis and the pandemic are left out, output '
          'falls by more for a departure of the same size, but the fall in consumer prices is small and not statistically significant. The rule in force matters: the RBI’s reaction function changed '
          'with its policy regime, a rule that differs by regime explains 71 per cent of the variation in policy changes against 40 per cent for one rule, and one rule records the largely systematic '
          'cuts of 1998–2003 as the largest shocks of the period.'},
   {'t': 'Do Split Votes in the MPC Predict the Future Policy Decision?',
    'co': '',
    'note': '',
    'area': 'policy',
    'ab': 'When the Reserve Bank’s Monetary Policy Committee (MPC) sets the repo rate, it also publishes how each of its six members voted, including those who disagreed and the rate change they '
          'wanted instead. This article asks whether these disagreements, or dissents, help predict the Committee’s next decision. At first sight they do not: in the 62 meetings from October 2016 to '
          'October 2026, the next decision went against the dissenters’ view more often than in its favour. The reason is that the Committee usually moves in a series of steps in the same direction, '
          'and dissenters tend to argue for stopping a cycle that then continues. Once this is taken into account, dissent does carry a modest signal: a vote for a cut tilts the next decision '
          'towards a cut, and a vote for a hike towards a hike. One member voting for a 25 basis point cut lowers the next decision by about 5 basis points on average, a fifth of a usual step. The '
          'relationship holds across policy cycles, Governors and members, but it weakens when a wide range of economic indicators is taken into account. Dissent does not predict later inflation or '
          'growth, professional forecasters’ errors are unrelated to it, and bond yields barely react when the vote is announced. This suggests that forecasters and financial markets largely '
          'anticipate what the votes reveal.'},
   {'t': 'Monetary Policy Surprises, Central Bank Information and Corporate Distress in India',
    'co': '',
    'note': '',
    'area': 'firms',
    'ab': 'Unexpected monetary tightening in India appears to leave corporate balance sheets unharmed: after a surprise rate increase, firms’ interest bills rise, but so do their sales. This article '
          'shows that the puzzle reflects the information that Reserve Bank of India (RBI) announcements convey about the economy. A simple framework predicts that a pure policy tightening pushes '
          'firms towards distress while a tightening that reveals stronger demand pulls them away from it. Separating the two with the stock market’s reaction on announcement days, and using '
          'quarterly accounts of more than 3,000 listed non-financial firms over 2009–2026, the article finds that a typical pure monetary tightening raises the probability that a healthy firm '
          'becomes unable to cover its interest within a year by almost a quarter of its baseline, while an information tightening lowers it by a similar amount. The effects rise with firms’ '
          'interest burdens, not with the short-term share of their debt. Evidence that public-sector banks turn distress into zombie firms is suggestive but not robust. The corporate balance-sheet '
          'channel of monetary policy is therefore stronger than raw estimates suggest, and its strength depends on how heavily indebted firms are.'},
   {'t': 'Supply-Side and Demand-Side Global Uncertainty and Sectoral Stock Returns in India',
    'co': 'with Sonal Yadav',
    'note': '',
    'area': 'markets',
    'ab': 'Does the source of global uncertainty matter for Indian equities? Following Bettendorf (2026), this article uses the joint movement of gold and oil prices to classify fifty unanticipated '
          'global events from 2012 to 2026 as raising either supply-side uncertainty (about the production side of the world economy) or demand-side uncertainty (about world demand), and measures '
          'the response of sixteen NSE sector indices over the first NSE session that closes after the news and the session after it, with monthly regressions over August 2013 to October 2026 as '
          'supporting evidence. After a demand-side event, all sixteen sector indices show negative estimated responses: 0.7 per cent per unit of the index on average, and 1.1 to 1.4 per cent for '
          'metals, financial services, autos and banks; relative to the market, the financial and auto indices lose and the defensive indices gain. After a supply-side event the market falls by '
          'less, and relative to it the oil refiners and marketers lose rather than the energy users. The monthly regressions show the same ordering but do not establish it statistically.'},
   {'t': 'Trading Without Learning: Why Retail Derivatives Traders Keep Losing',
    'co': '',
    'note': '',
    'area': 'markets',
    'ab': 'Nine in ten individual traders in India’s equity derivatives segment lose money every year, and their aggregate net loss over 2021–22 to 2025–26 was Rs 3.85 lakh crore. Yet participation '
          'more than doubled until regulation intervened. Using published statistics from the Securities and Exchange Board of India (SEBI) and the National Stock Exchange (NSE), this article finds '
          'that the rising share of losers among experienced traders is largely arithmetic, that fewer than one in ten traders can expect to make money, and that continued trading after large losses '
          'is best explained by traders who learn little about their own skill from their losses, together with a taste for risk. A taste for risk on its own, with correct beliefs, fits the evidence '
          'less well but cannot be ruled out with aggregate data. After the 2024–25 regulatory measures, fewer individuals traded, but those who stayed took larger positions. Measures that raise the '
          'cost of trading reach only the average bias in traders’ beliefs; measures that confront each trader with his own record can reach optimistic traders, while limits on exposure are needed '
          'for those who trade for the thrill of risk.'},
   {'t': 'Monsoon Droughts and Farm Credit: Crop Loans Hold, Investment Credit Falls',
    'co': '',
    'note': '',
    'area': 'climate',
    'ab': 'When the monsoon fails, does bank credit to farmers dry up? This article matches district-level bank credit from the Reserve Bank’s Basic Statistical Returns with monsoon rainfall from '
          'the India Meteorological Department for 2011–2026, and compares districts of the same state in the same year. Total farm credit does not respond to a drought, and neither do crop loans, '
          'which the relief framework protects. Credit for farm investment, however, falls sharply: in a drought year it grows about 4 percentage points more slowly than in a normal year, which '
          'removes about three-quarters of its usual annual growth of 5.5 per cent. The fall is larger in severe droughts and does not appear when the following year’s monsoon, which cannot have '
          'affected the credit, is used in its place. Droughts therefore change the composition of farm credit rather than its level, and they hit the lending that finances investment in '
          'agriculture.'}])]
