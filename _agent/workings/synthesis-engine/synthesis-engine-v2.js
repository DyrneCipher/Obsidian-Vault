/**
 * DYRNE CIPHER — Synthesis Engine v2.0
 * 
 * Four systems: Western Astrology, Vedic Astrology, Bazi Four Pillars, Numerology
 * 
 * Usage:
 *   const { generateReading } = require('./synthesis-engine');
 *   const reading = generateReading('Full Name', '2005-04-25', '17:00', 51.3167, -0.7333, 'M');
 */

const ne = require('natalengine');
const { getBaziChart } = require('shunshi-bazi-core');

// ═══════════════════════════════════════════════════════════════
// NUMEROLOGY ENGINE
// ═══════════════════════════════════════════════════════════════

const PYTHAGOREAN = {
  A:1,B:2,C:3,D:4,E:5,F:6,G:7,H:8,I:9,
  J:1,K:2,L:3,M:4,N:5,O:6,P:7,Q:8,R:9,
  S:1,T:2,U:3,V:4,W:5,X:6,Y:7,Z:8
};

function reduce(num, allowMaster = true) {
  while (num > 9 && (!allowMaster || ![11, 22, 33].includes(num))) {
    num = String(num).split('').reduce((a, b) => a + parseInt(b), 0);
  }
  return num;
}

function calculateNumerology(fullName, birthDate) {
  const [day, month, year] = birthDate.split('-').map(Number);
  const name = fullName.toUpperCase().replace(/[^A-Z]/g, '');
  const vowels = 'AEIOU';
  const vals = name.split('').map(c => PYTHAGOREAN[c] || 0);
  const vSum = vals.filter((_, i) => vowels.includes(name[i])).reduce((a, b) => a + b, 0);
  const cSum = vals.filter((_, i) => !vowels.includes(name[i])).reduce((a, b) => a + b, 0);
  
  const d = reduce(day), m = reduce(month), y = reduce(year);
  const cy = reduce(new Date().getFullYear());
  
  return {
    lifePath: reduce(d + m + y),
    expression: reduce(vSum + cSum),
    soulUrge: reduce(vSum),
    personality: reduce(cSum),
    birthday: reduce(day),
    personalYear: reduce(d + m + cy),
    maturity: reduce(reduce(d + m + y) + reduce(vSum + cSum)),
    pinnacles: [reduce(d + m), reduce(d + y), reduce(reduce(d + m) + reduce(d + y)), reduce(m + y)],
    challenges: [Math.abs(d - m), Math.abs(d - y), Math.abs(reduce(d + m) - reduce(d + y)), Math.abs(m - y)],
    gaps: Array.from({length: 9}, (_, i) => i + 1).filter(n => 
      ![d, m, y, reduce(vSum + cSum), reduce(vSum), reduce(cSum)].includes(n)
    ),
    raw: { day: d, month: m, year: y, vowelSum: vSum, consonantSum: cSum }
  };
}

// ═══════════════════════════════════════════════════════════════
// ASPECT ENGINE (Western)
// ═══════════════════════════════════════════════════════════════

function calculateAspects(planets) {
  const aspects = [];
  const aspectTypes = [
    { name: 'Conjunction', angle: 0, orb: 8, nature: 'intensifying' },
    { name: 'Sextile', angle: 60, orb: 6, nature: 'harmonious' },
    { name: 'Square', angle: 90, orb: 8, nature: 'challenging' },
    { name: 'Trine', angle: 120, orb: 8, nature: 'flowing' },
    { name: 'Opposition', angle: 180, orb: 8, nature: 'polarizing' },
    { name: 'Quincunx', angle: 150, orb: 3, nature: 'adjusting' },
    { name: 'Semi-Sextile', angle: 30, orb: 2, nature: 'subtle' },
    { name: 'Semi-Square', angle: 45, orb: 2, nature: 'friction' },
    { name: 'Sesquiquadrate', angle: 135, orb: 2, nature: 'tension' }
  ];
  
  const keys = Object.keys(planets);
  for (let i = 0; i < keys.length; i++) {
    for (let j = i + 1; j < keys.length; j++) {
      const lon1 = planets[keys[i]].longitude;
      const lon2 = planets[keys[j]].longitude;
      let diff = Math.abs(lon1 - lon2);
      if (diff > 180) diff = 360 - diff;
      
      for (const asp of aspectTypes) {
        if (Math.abs(diff - asp.angle) <= asp.orb) {
          aspects.push({
            type: asp.name,
            planets: [keys[i], keys[j]],
            orb: parseFloat(Math.abs(diff - asp.angle).toFixed(1)),
            exactAngle: parseFloat(diff.toFixed(1)),
            nature: asp.nature
          });
        }
      }
    }
  }
  
  return aspects.sort((a, b) => a.orb - b.orb);
}

// ═══════════════════════════════════════════════════════════════
// ELEMENT BALANCE
// ═══════════════════════════════════════════════════════════════

function getElementBalance(planets) {
  const elements = { Fire: 0, Earth: 0, Air: 0, Water: 0 };
  const modalities = { Cardinal: 0, Fixed: 0, Mutable: 0 };
  
  for (const p of Object.values(planets)) {
    if (p.sign) {
      elements[p.sign.element]++;
      modalities[p.sign.modality]++;
    }
  }
  
  return { elements, modalities };
}

// ═══════════════════════════════════════════════════════════════
// CONVERGENCE SCORING
// ═══════════════════════════════════════════════════════════════

const CONVERGENCE_RULES = {
  'Builder/Structure': {
    western: (w) => ['Taurus', 'Virgo', 'Capricorn'].includes(w.sun.sign.name),
    vedic: (v) => ['Mesha', 'Kanya', 'Makara'].includes(v.sun.rashi),
    bazi: (bz) => bz.dayMaster === '戊' || bz.dayMaster === '己',
    numerology: (n) => n.expression === 4 || n.lifePath === 4
  },
  'Water/Emotion': {
    western: (w) => w.moon.sign.element === 'Water',
    vedic: (v) => v.moon.rashi === 'Karka' || v.moon.rashi === 'Vrischika' || v.moon.rashi === 'Meena',
    bazi: (bz) => parseFloat(bz.fiveElements['水']['占比'] || '0%') > 15,
    numerology: (n) => n.soulUrge === 2 || n.soulUrge === 8
  },
  'Karmic/Discipline': {
    western: (w) => w.planets.saturn.sign.name === 'Cancer',
    vedic: (v) => v.dasha.current === 'Saturn',
    bazi: (bz) => {
      const gods = Object.values(bz.tenGods || {});
      return gods.includes('七杀');
    },
    numerology: (n) => n.challenges.includes(8)
  },
  'Leadership/Authority': {
    western: (w) => ['Leo', 'Aries', 'Capricorn'].includes(w.rising.sign),
    vedic: (v) => ['Mesha', 'Simha', 'Makara'].includes(v.sun.rashi),
    bazi: (bz) => {
      const gods = Object.values(bz.tenGods || {});
      return gods.includes('七杀') || gods.includes('正官');
    },
    numerology: (n) => n.personality === 8 || n.lifePath === 8
  },
  'Wealth/Material': {
    western: (w) => ['Taurus', 'Libra'].includes(w.planets.jupiter.sign.name),
    vedic: (v) => ['Vrishabha', 'Tula'].includes(v.planets.jupiter?.rashi || ''),
    bazi: (bz) => {
      const gods = Object.values(bz.tenGods || {});
      return gods.includes('正财') || gods.includes('偏财');
    },
    numerology: (n) => n.pinnacles.includes(8) || n.expression === 8
  },
};

function scoreConvergences(western, vedic, bazi, numerology) {
  const results = [];
  
  for (const [theme, rules] of Object.entries(CONVERGENCE_RULES)) {
    const matches = [];
    if (rules.western && rules.western(western)) matches.push('western');
    if (rules.vedic && rules.vedic(vedic)) matches.push('vedic');
    if (rules.bazi && rules.bazi(bazi)) matches.push('bazi');
    if (rules.numerology && rules.numerology(numerology)) matches.push('numerology');
    
    if (matches.length > 0) {
      results.push({
        theme,
        score: matches.length,
        maxScore: 4,
        systems: matches,
        confidence: matches.length === 4 ? '★★★' : matches.length === 3 ? '★★☆' : matches.length === 2 ? '★☆☆' : '☆☆☆'
      });
    }
  }
  
  return results.sort((a, b) => b.score - a.score).sort((a, b) => {
    if (a.score === 4 && b.score !== 4) return -1;
    if (b.score === 4 && a.score !== 4) return 1;
    return 0;
  });
}

// ═══════════════════════════════════════════════════════════════
// MAIN SYNTHESIS
// ═══════════════════════════════════════════════════════════════

function generateReading(fullName, birthDate, birthTime, lat, lon, sex = 'M') {
  const [year, month, day] = birthDate.split('-').map(Number);
  const [hour, minute] = birthTime.split(':').map(Number);
  const dt = new Date(`${birthDate}T${birthTime}:00Z`);
  
  // ── Raw Data from Each System ──
  const western = ne.calculateAstrology(dt);
  const vedic = ne.calculateVedic(birthDate);
  const baziRaw = getBaziChart({ year, month, day, hour, minute, lat, lon, sex });
  const numerology = calculateNumerology(fullName, birthDate);
  
  // ── Processed Data ──
  const aspects = calculateAspects(western.planets);
  const majorAspects = aspects.filter(a => 
    ['Conjunction', 'Opposition', 'Square', 'Trine', 'Quincunx'].includes(a.type)
  );
  const balance = getElementBalance(western.planets);
  
  // ── Bazi Structured Data ──
  const bz = baziRaw['八字'];
  const bazi = {
    pillars: bz['四柱'],
    dayMaster: bz['日主'],
    dayMasterElement: bz['五行分值']['日主五行'],
    fiveElements: Object.fromEntries(
      Object.entries(bz['五行分值']).filter(([k]) => k !== '日主五行')
    ),
    tenGods: {
      year: bz['柱位详细']['年柱']['主星'],
      month: bz['柱位详细']['月柱']['主星'],
      day: bz['柱位详细']['日柱']['主星'],
      hour: bz['柱位详细']['时柱']['主星']
    },
    interactions: bz['刑冲合会'],
    currentLuckPillar: bz['大运'].find(d => d['当前']),
    allLuckPillars: bz['大运'].map(d => ({
      age: `${d['起始年龄']}-${d['结束年龄']}`,
      stem: d['天干'],
      branch: d['地支'],
      element: d['天干五行'],
      god: d['主星']
    })),
    shenSha: {
      year: bz['柱位详细']['年柱']['神煞'],
      month: bz['柱位详细']['月柱']['神煞'],
      day: bz['柱位详细']['日柱']['神煞'],
      hour: bz['柱位详细']['时柱']['神煞']
    },
    mingGong: bz['命宫'],
    shenGong: bz['身宫']
  };
  
  // ── Structured Western Data ──
  const w = {
    sun: { sign: western.sun.sign.name, element: western.sun.sign.element, modality: western.sun.sign.modality, degree: western.sun.degree },
    moon: { sign: western.moon.sign.name, element: western.moon.sign.element, degree: western.moon.degree },
    rising: { sign: western.rising.sign.name, element: western.rising.sign.element },
    planets: Object.fromEntries(Object.entries(western.planets).map(([k, v]) => [k, { sign: v.sign.name, element: v.sign.element, degree: v.degree }]))
  };
  
  // ── Structured Vedic Data ──
  const v = {
    sun: { rashi: vedic.positions.sun.rashi.name, nakshatra: vedic.positions.sun.nakshatra.name, pada: vedic.positions.sun.nakshatra.pada },
    moon: { rashi: vedic.positions.moon.rashi.name, nakshatra: vedic.positions.moon.nakshatra.name, pada: vedic.positions.moon.nakshatra.pada },
    dasha: { current: vedic.dasha.current.lord, remaining: parseFloat(vedic.dasha.yearsRemaining.toFixed(1)) },
    planets: Object.fromEntries(Object.entries(vedic.positions).map(([k, p]) => [k, { rashi: p.rashi.name, nakshatra: p.nakshatra?.name }]))
  };
  
  // ── Convergence Analysis ──
  const convergences = scoreConvergences(
    { ...w, sun: western.sun, moon: western.moon, rising: western.rising, planets: western.planets },
    v, bazi, numerology
  );
  
  return {
    meta: {
      name: fullName,
      birthDate,
      birthTime,
      location: { lat, lon },
      sex,
      generatedAt: new Date().toISOString()
    },
    numerology,
    western: {
      ...w,
      aspects: majorAspects.slice(0, 15),
      balance
    },
    vedic: v,
    bazi,
    convergences,
    synthesis: generateSynthesis(w, v, bazi, numerology, majorAspects, balance, convergences)
  };
}

function generateSynthesis(w, v, bazi, num, aspects, balance, convergences) {
  return {
    coreIdentity: {
      western: `Sun in ${w.sun.sign.name} (${w.sun.sign.element} ${w.sun.sign.modality}) at ${w.sun.degree}`,
      vedic: `${v.sun.rashi} (Western: ${v.sun.rashi}), Nakshatra: ${v.sun.nakshatra} pada ${v.sun.pada}`,
      bazi: `Day Master ${bazi.dayMaster} (${bazi.dayMasterElement}) — Pillars: ${bazi.pillars}`,
      numerology: `Life Path ${num.lifePath}, Expression ${num.expression}`,
      convergences: convergences.filter(c => ['Builder/Structure', 'Nurturing/Earth', 'Fire/Transform'].includes(c.theme))
    },
    emotionalNature: {
      western: `Moon in ${w.moon.sign.name} (${w.moon.sign.element}) at ${w.moon.degree}`,
      vedic: `${v.moon.rashi}, Nakshatra: ${v.moon.nakshatra} pada ${v.moon.panda}`,
      bazi: `Day Branch interactions: ${bazi.interactions.地支.filter(i => i.includes('冲') || i.includes('害')).join(', ')}`,
      numerology: `Soul Urge ${num.soulUrge}`,
      convergences: convergences.filter(c => ['Emotional Depth/Water', 'Spiritual/Mystic'].includes(c.theme))
    },
    mind: {
      western: `Mercury in ${w.planets.mercury.sign.name} (${w.planets.mercury.sign.element}) at ${w.planets.mercury.degree}`,
      vedic: `Budha in ${v.planets.mercury.rashi}, Nakshatra: ${v.planets.mercury.nakshatra}`,
      bazi: `Month Pillar God: ${bazi.tenGods.month}`,
      numerology: `Expression ${num.expression}, Personality ${num.personality}`,
      convergences: convergences.filter(c => ['Communication/Mind', 'Creative/Artistic'].includes(c.theme))
    },
    drive: {
      western: `Mars in ${w.planets.mars.sign.name} (${w.planets.mars.sign.element}) at ${w.planets.mars.degree}`,
      vedic: `Mangal in ${v.planets.mars.rashi}, Nakshatra: ${v.planets.mars.nakshatra}`,
      bazi: `Year Pillar God: ${bazi.tenGods.year}`,
      numerology: `Personality ${num.personality}`,
      convergences: convergences.filter(c => ['Leadership/Authority', 'Fire/Transform'].includes(c.theme))
    },
    expansion: {
      western: `Jupiter in ${w.planets.jupiter.sign.name} (${w.planets.jupiter.sign.element})`,
      vedic: `Guru in ${v.planets.jupiter.rashi}, Nakshatra: ${v.planets.jupiter.nakshatra}`,
      bazi: `Current Luck Pillar: ${bazi.currentLuckPillar['干支']} (age ${bazi.currentLuckPillar['起始年龄']}-${bazi.currentLuckPillar['结束年龄']})`,
      numerology: `Maturity ${num.maturity}`,
      convergences: convergences.filter(c => ['Wealth/Material', 'Spiritual/Mystic'].includes(c.theme))
    },
    discipline: {
      western: `Saturn in ${w.planets.saturn.sign.name} at ${w.planets.saturn.degree}`,
      vedic: `Shani in ${v.planets.saturn.rashi}, Nakshatra: ${v.planets.saturn.nakshatra}`,
      bazi: `Current Dasha: ${v.dasha.current.lord} (${v.dasha.remaining} years remaining)`,
      numerology: `Challenges: ${num.challenges.join(', ')}`,
      convergences: convergences.filter(c => ['Karmic/Discipline', 'Builder/Structure'].includes(c.theme))
    },
    timing: {
      vedic: `Current Dasha: ${v.dasha.current} (${v.dasha.remaining} years remaining)`,
      bazi: `Current Luck Pillar: ${bazi.currentLuckPillar['干支']} (age ${bazi.currentLuckPillar['起始年龄']}-${bazi.currentLuckPillar['结束年龄']})`,
      numerology: `Personal Year ${num.personalYear}, Pinnacles: ${num.pinnacles.join(' → ')}`
    }
  };
}

// ═══════════════════════════════════════════════════════════════
// EXPORTS
// ═══════════════════════════════════════════════════════════════

module.exports = {
  generateReading,
  calculateNumerology,
  calculateAspects,
  getElementBalance,
  scoreConvergences
};
