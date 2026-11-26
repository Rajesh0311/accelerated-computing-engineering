const layerNames = { overall: 'The whole clock', labour: 'Labour pillar', capital: 'Capital and compute pillar', wealth: 'Wealth pillar', state: 'State pillar', sa: 'South Africa pillar', signals: 'Signal pressure', fragility: 'AI-finance fragility', behaviour: 'Behavioural pressure' };

// Verbatim selected definitions from the original c070 export; synthetic-probe use.
safeCalc('labour_pct', {
    title: 'US labour share, percent',
    description: 'FRED labour share index converted to percent using the BLS 2026 Q2 anchor (52.8% at index 93.446).',
    inputs: ['labour_share_index'],
    fn: (labour_share_index) => labour_share_index.map((r) => ({
      period: r.period,
      date: r.date,
      share: Math.round(Number(r.index) * (52.8 / 93.446) * 10) / 10,
    })),
  });

safeCalc('opp_scored', {
    title: 'Opportunity sandbox scores',
    description: 'Sandbox score = 2 x rent + 2 x fit + (6 - capital) + speed (5 if cash within 3 months, 4 within 6, 3 within 12, 2 within 24, else 1), scaled to 100.',
    inputs: ['opportunities'],
    fn: (rows) => rows.map((r) => {
      const m = Number(r.months_to_cash);
      const speed = m <= 3 ? 5 : m <= 6 ? 4 : m <= 12 ? 3 : m <= 24 ? 2 : 1;
      const raw = 2 * Number(r.rent) + 2 * Number(r.fit) + (6 - Number(r.capital)) + speed;
      return { ...r, speed, score: Math.round((100 * raw) / 30) };
    }),
  });

safeCalc('neocloud_metrics', {
    title: 'Neocloud credit ratios',
    description: 'Derived from company filings at 30 June 2026: exposure = borrowings + finance + operating leases; annualised AI revenue = latest quarter x 4; interest cover = EBITDA / interest; October return from daily closes.',
    inputs: ['neocloud_financials', 'neocloud_prices'],
    fn: (fin, px) => fin.map((r) => {
      const exposure = Number(r.debt) + Number(r.finance_lease || 0) + Number(r.operating_lease || 0);
      const p = px.filter((q) => q.ticker === r.ticker).sort((a, b) => (a.date < b.date ? -1 : 1));
      const ret = p.length > 1 ? Math.round((100 * (p.at(-1).close / p[0].close - 1)) * 10) / 10 : null;
      return {
        ticker: r.ticker,
        company: r.company,
        exposure: Math.round(exposure * 100) / 100,
        cash: Number(r.cash),
        exposure_to_ai_rev: Math.round((exposure / (4 * Number(r.ai_revenue_q))) * 10) / 10,
        interest_pct_rev: Math.round((1000 * Number(r.interest)) / Number(r.group_revenue_q)) / 10,
        ebitda_cover: Math.round((Number(r.ebitda) / Number(r.interest)) * 10) / 10,
        oct_return: ret,
      };
    }),
  });

safeCalc('household_status', {
    title: 'Household actions and their status',
    description: 'Each action is due ("Do now") when the clock reads at or below its trigger in minutes, "Get ready" within 5 minutes of it, otherwise "Later".',
    inputs: ['household', 'clock', 'layer_now'],
    fn: (household, clock, layer_now) => {
      const m = Number(clock[0].minutes);
      const L = Object.fromEntries(layer_now.map((r) => [r.layer, r.score]));
      const rank = { 'Do now': 0, 'Get ready': 1, Later: 2 };
      return household.map((r) => {
        const a = Number(r.act_by_minutes);
        const status = m <= a ? 'Do now' : m <= a + 5 ? 'Get ready' : 'Later';
        return { ...r, act_by_minutes: a, status, rank: rank[status], layer_score: L[r.layer] ?? null, layer_name: layerNames[r.layer] || r.layer };
      }).sort((x, y) => x.rank - y.rank || y.act_by_minutes - x.act_by_minutes);
    },
  });
