const HKM_STANDARD_AMOUNTS = [
  { val: 5001, label: "₹ 5,001" },
  { val: 11000, label: "₹ 11,000" },
  { val: 21000, label: "₹ 21,000" }
];

const HKM_SEVA_CATALOG = {
  "nitya": {
    "title": "Nitya Seva",
    "options": [
      { name: "Mangal Aarti", amt: 1100 },
      { name: "Shringar Aarti", amt: 2100 },
      { name: "Bhog Aarti", amt: 5100 },
      { name: "Sandhya Aarti", amt: 11000 }
    ],
    "amounts": [
      { val: 1100, label: "₹ 1,100 (Mangal Aarti)" },
      { val: 2100, label: "₹ 2,100 (Shringar Aarti)" },
      { val: 5100, label: "₹ 5,100 (Bhog Aarti)" },
      { val: 11000, label: "₹ 11,000 (Sandhya Aarti)" }
    ]
  },
  "special": {
    "title": "Special Seva",
    "options": [
      { name: "Narasimha Havan Seva", amt: 5100 },
      { name: "Ekadashi Bhog Seva", amt: 2100 },
      { name: "Festival Seva", amt: 5100 }
    ],
    "amounts": [
      { val: 2100, label: "₹ 2,100 (Ekadashi Bhog Seva)" },
      { val: 5100, label: "₹ 5,100 (Narasimha Havan / Festival Seva)" },
      { val: 11000, label: "₹ 11,000 (Maha Sankalpa Special Seva)" }
    ]
  },
  "charitable": {
    "title": "Charitable Seva",
    "options": [
      { name: "Annadanam Seva (10 Plates)", amt: 800 },
      { name: "Pure for Cure Hospital Annadanam (10 Plates)", amt: 800 },
      { name: "Gokul School (Support Education)", amt: 11000 },
      { name: "Brick Donation (Gokul School)", amt: 11000 }
    ],
    "amounts": [
      { val: 800, label: "₹ 800 (10 Plates Annadanam / Hospital Meals)" },
      { val: 2000, label: "₹ 2,000 (25 Plates Annadanam)" },
      { val: 5001, label: "₹ 5,001 (Sponsor Education / Study Material)" },
      { val: 11000, label: "₹ 11,000 (Gokul School Education / Brick Seva)" }
    ]
  },
  "education": {
    "title": "Support Education (Gokul School)",
    "options": [
      { name: "Sponsor Meals for one Year", amt: 11000 },
      { name: "Sponsor Uniform for one Year", amt: 1500 },
      { name: "Sponsor Study Material for one Year", amt: 2000 },
      { name: "Sponsor Complete Education for one Year", amt: 11000 },
      { name: "Gokul School General Support", amt: 21000 }
    ],
    "amounts": [
      { val: 1500, label: "₹ 1,500 (Sponsor Uniform)" },
      { val: 2000, label: "₹ 2,000 (Sponsor Study Material)" },
      { val: 5001, label: "₹ 5,001 (Study Material & Uniform)" },
      { val: 11000, label: "₹ 11,000 (Complete Education / Meals for 1 Year)" },
      { val: 21000, label: "₹ 21,000 (Gokul School General Support)" }
    ]
  },
  "annadanam": {
    "title": "Annadanam Seva",
    "options": [
      { name: "Annadanam Seva (10 Plates)", amt: 800 },
      { name: "Pure for Cure Hospital Annadanam (10 Plates)", amt: 800 },
      { name: "25 Plates Annadanam", amt: 2000 },
      { name: "50 Plates Annadanam", amt: 4000 },
      { name: "100 Plates Annadanam", amt: 8000 },
      { name: "One Day Full Annadanam", amt: 15000 }
    ],
    "amounts": [
      { val: 800, label: "₹ 800 (10 Plates Annadanam / Hospital Meals)" },
      { val: 2000, label: "₹ 2,000 (25 Plates Annadanam)" },
      { val: 4000, label: "₹ 4,000 (50 Plates Annadanam)" },
      { val: 8000, label: "₹ 8,000 (100 Plates Annadanam)" },
      { val: 15000, label: "₹ 15,000 (One Day Full Annadanam)" }
    ]
  },
  "ekadashi": {
    "title": "Ekadashi Seva",
    "options": [
      { name: "Ekadashi Bhog Seva", amt: 2100 },
      { name: "Ekadashi Arati Seva", amt: 1100 },
      { name: "Ekadashi Annadanam Seva", amt: 2500 },
      { name: "Ekadashi Geeta-Daan Seva", amt: 1000 }
    ],
    "amounts": [
      { val: 1000, label: "₹ 1,000 (Ekadashi Geeta-Daan)" },
      { val: 1100, label: "₹ 1,100 (Ekadashi Arati Seva)" },
      { val: 2100, label: "₹ 2,100 (Ekadashi Bhog Seva)" },
      { val: 2500, label: "₹ 2,500 (Ekadashi Annadanam)" }
    ]
  },
  "brick": {
    "title": "Brick & Construction Seva",
    "options": [
      { name: "1 Brick Donation", amt: 1100 },
      { name: "5 Bricks Donation", amt: 5500 },
      { name: "10 Bricks Donation", amt: 11000 },
      { name: "Brick Donation (Gokul School)", amt: 11000 },
      { name: "Silver Brick Sponsor", amt: 25000 },
      { name: "Gold Brick Sponsor", amt: 51000 }
    ],
    "amounts": [
      { val: 1100, label: "₹ 1,100 (1 Brick Donation)" },
      { val: 5500, label: "₹ 5,500 (5 Bricks Donation)" },
      { val: 11000, label: "₹ 11,000 (10 Bricks / Gokul School)" },
      { val: 25000, label: "₹ 25,000 (Silver Sponsor)" },
      { val: 51000, label: "₹ 51,000 (Gold Sponsor)" }
    ]
  },
  "havan": {
    "title": "Special Havan Seva",
    "options": [
      { name: "Sri Narasimha Havan Seva", amt: 5100 },
      { name: "Maha Sankalpa Narasimha Havan", amt: 11000 },
      { name: "Daily Havan Puja", amt: 2100 }
    ],
    "amounts": [
      { val: 2100, label: "₹ 2,100 (Daily Havan Puja)" },
      { val: 5100, label: "₹ 5,100 (Sri Narasimha Havan)" },
      { val: 11000, label: "₹ 11,000 (Maha Sankalpa Havan)" }
    ]
  },
  "all": {
    "title": "All Temple Sevas",
    "options": [
      { name: "Mangal Aarti", amt: 1100 },
      { name: "Shringar Aarti", amt: 2100 },
      { name: "Bhog Aarti", amt: 5100 },
      { name: "Sandhya Aarti", amt: 11000 },
      { name: "Narasimha Havan Seva", amt: 5100 },
      { name: "Ekadashi Bhog Seva", amt: 2100 },
      { name: "Festival Seva", amt: 5100 },
      { name: "Annadanam Seva (10 Plates)", amt: 800 },
      { name: "Pure for Cure Hospital Annadanam (10 Plates)", amt: 800 },
      { name: "Gokul School (Support Education)", amt: 11000 },
      { name: "Brick Donation (Gokul School)", amt: 11000 }
    ],
    "amounts": [
      { val: 800, label: "₹ 800" },
      { val: 1100, label: "₹ 1,100" },
      { val: 2100, label: "₹ 2,100" },
      { val: 5100, label: "₹ 5,100" },
      { val: 11000, label: "₹ 11,000" }
    ]
  }
};

function runTest(sevaName, amt, explicitCat, path = '/donate.html') {
  let cat = explicitCat || null;
  if (!cat) {
    var sLower = (sevaName || '').toLowerCase();
    if (sLower.indexOf('mangal') !== -1 || sLower.indexOf('shringar') !== -1 || sLower.indexOf('bhog aarti') !== -1 || sLower.indexOf('sandhya aarti') !== -1) {
      cat = 'nitya';
    } else if (sLower.indexOf('narasimha') !== -1 || sLower.indexOf('havan') !== -1 || sLower.indexOf('festival') !== -1) {
      cat = 'special';
    } else if (sLower.indexOf('meals') !== -1 || sLower.indexOf('uniform') !== -1 || sLower.indexOf('study') !== -1 || sLower.indexOf('gokul') !== -1 || sLower.indexOf('education') !== -1) {
      cat = (path.indexOf('donate') !== -1 || path.indexOf('sevas') !== -1) ? 'charitable' : 'education';
    } else if (sLower.indexOf('annadanam') !== -1 || sLower.indexOf('hospital') !== -1 || sLower.indexOf('pure for cure') !== -1) {
      cat = (path.indexOf('donate') !== -1 || path.indexOf('sevas') !== -1) ? 'charitable' : 'annadanam';
    } else if (sLower.indexOf('brick') !== -1) {
      cat = (path.indexOf('donate') !== -1 || path.indexOf('sevas') !== -1) ? 'charitable' : 'brick';
    } else if (sLower.indexOf('ekadashi') !== -1) {
      cat = (path.indexOf('donate') !== -1 || path.indexOf('sevas') !== -1) ? 'special' : 'ekadashi';
    } else if (path.indexOf('education') !== -1) {
      cat = 'education';
    } else if (path.indexOf('ekadashi') !== -1) {
      cat = 'ekadashi';
    } else if (path.indexOf('nitya') !== -1) {
      cat = 'nitya';
    } else if (path.indexOf('annadanam') !== -1 || path.indexOf('hospital') !== -1) {
      cat = 'annadanam';
    } else if (path.indexOf('brick') !== -1) {
      cat = 'brick';
    } else if (path.indexOf('havan') !== -1) {
      cat = 'havan';
    } else {
      cat = 'nitya';
    }
  }

  const config = HKM_SEVA_CATALOG[cat] || HKM_SEVA_CATALOG['nitya'];
  console.log(`\nInput: seva="${sevaName}", amt="${amt}", cat="${explicitCat}" (Resolved cat: "${cat}")`);
  console.log(`Seva Dropdown Options (${config.options.length}):`, config.options.map(o => o.name));
  
  // Selection
  let sSelected = config.options[0].name;
  if (sevaName) {
    let sNorm = sevaName.toLowerCase().replace(/[^a-z0-9]/g, '');
    for (let opt of config.options) {
      let optNorm = opt.name.toLowerCase().replace(/[^a-z0-9]/g, '');
      if (optNorm === sNorm || optNorm.indexOf(sNorm) !== -1 || sNorm.indexOf(optNorm) !== -1) {
        sSelected = opt.name;
        break;
      }
    }
  }
  console.log(`Preselected Seva: "${sSelected}"`);

  console.log(`Amount Dropdown Options (${config.amounts.length}):`, config.amounts.map(a => a.label));
  let targetAmt = amt ? parseFloat(amt) : null;
  let aSelected = config.amounts[0].label;
  if (targetAmt) {
    let match = config.amounts.find(a => a.val === targetAmt);
    if (match) aSelected = match.label;
    else aSelected = `₹ ${targetAmt.toLocaleString('en-IN')}`;
  }
  console.log(`Preselected Amount: "${aSelected}"`);
}

runTest('Mangal Aarti', '1100', 'nitya');
runTest('Shringar Aarti', '2100', 'nitya');
runTest('Narasimha Havan Seva', '5100', 'special');
runTest('Festival Seva', '5100', 'special');
runTest('Pure for Cure Hospital Annadanam', '800', 'charitable');
runTest('Gokul School (Support Education)', '11000', 'charitable');
runTest('Sponsor Meals for one Year', '11000', 'education', '/support-education.html');
runTest('Ekadashi Bhog Seva', '2100', 'ekadashi', '/ekadashi-seva.html');
runTest('Custom Offering', null, null);
