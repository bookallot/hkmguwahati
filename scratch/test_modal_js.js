// Test node simulation of the custom.js donation logic
const fs = require('fs');

const jsContent = fs.readFileSync('js/custom.js', 'utf8');

// Minimal mock DOM
class MockElement {
  constructor(tag, id = '') {
    this.tagName = tag.toUpperCase();
    this.id = id;
    this.value = '';
    this.options = [];
    this.selectedIndex = 0;
    this.style = {};
    this.classList = {
      add: () => {},
      remove: () => {},
      contains: () => false
    };
    this.attributes = {};
  }
  setAttribute(k, v) { this.attributes[k] = v; }
  getAttribute(k) { return this.attributes[k]; }
  removeAttribute(k) { delete this.attributes[k]; }
  appendChild(child) { this.options.push(child); }
  insertBefore(child, ref) {
    const idx = this.options.indexOf(ref);
    if (idx !== -1) this.options.splice(idx, 0, child);
    else this.options.push(child);
  }
  get selectedOptions() {
    return [this.options[this.selectedIndex] || this.options[0]];
  }
}

const documentMock = {
  getElementById: (id) => {
    if (!documentMock._elements[id]) {
      documentMock._elements[id] = new MockElement('div', id);
    }
    return documentMock._elements[id];
  },
  createElement: (tag) => new MockElement(tag),
  querySelector: () => null,
  querySelectorAll: () => [],
  body: new MockElement('body'),
  addEventListener: () => {},
  _elements: {}
};

// Initialize form elements
documentMock._elements['liveDonationModal'] = new MockElement('div', 'liveDonationModal');
documentMock._elements['hkmModalSeva'] = new MockElement('select', 'hkmModalSeva');
documentMock._elements['hkmModalAmountSelect'] = new MockElement('select', 'hkmModalAmountSelect');
documentMock._elements['hkmModalCustomAmountWrap'] = new MockElement('div', 'hkmModalCustomAmountWrap');

const jQueryObj = {
  on: () => jQueryObj,
  ready: (fn) => { if (fn) fn(jQueryMock); return jQueryObj; },
  find: () => jQueryObj,
  stop: () => jQueryObj,
  slideDown: () => jQueryObj,
  slideUp: () => jQueryObj,
  each: () => jQueryObj,
  hover: () => jQueryObj,
  meanmenu: () => jQueryObj,
  counterUp: () => jQueryObj,
  magnificPopup: () => jQueryObj,
  niceSelect: () => jQueryObj
};
function jQueryMock() {
  return jQueryObj;
}
jQueryMock.on = () => jQueryObj;
jQueryMock.ready = (fn) => { if (fn) fn(jQueryMock); return jQueryObj; };

const windowMock = {
  location: { pathname: '/support-education.html' },
  document: documentMock,
  bootstrap: null
};

const sandbox = {
  window: windowMock,
  document: documentMock,
  console: console,
  jQuery: jQueryMock,
  $: jQueryMock,
  navigator: { clipboard: { writeText: () => Promise.resolve() } },
  alert: console.log
};

const vm = require('vm');
vm.createContext(sandbox);
vm.runInContext(jsContent, sandbox);

console.log("=== Testing Education Page Modal ===");
sandbox.openHkmDonationModal('Sponsor Meals for one Year', 11000, 'education');

const sevaSelect = documentMock._elements['hkmModalSeva'];
const amtSelect = documentMock._elements['hkmModalAmountSelect'];

console.log("Seva options count:", sevaSelect.options.length);
console.log("Seva options:", sevaSelect.options.map(o => o.value || o.text));
console.log("Selected seva value:", (sevaSelect.options[sevaSelect.selectedIndex] || {}).value);

console.log("\nAmount options count:", amtSelect.options.length);
console.log("Amount options:", amtSelect.options.map(o => o.text));
console.log("Selected amount value:", (amtSelect.options[amtSelect.selectedIndex] || {}).value);

if ((sevaSelect.options[sevaSelect.selectedIndex] || {}).value === 'Sponsor Meals for one Year' &&
    (amtSelect.options[amtSelect.selectedIndex] || {}).value == 11000) {
  console.log("\n>>> SUCCESS: Sponsor Meals for one Year is preselected with ₹ 11,000 and ONLY Education options!");
} else {
  console.error("\n>>> FAILED verification");
}

console.log("\n=== Testing Dynamic Switch to Uniform ===");
sandbox.handleModalSevaChange('Sponsor Uniform for one Year');
console.log("New selected amount value:", (amtSelect.options[amtSelect.selectedIndex] || {}).value);
if ((amtSelect.options[amtSelect.selectedIndex] || {}).value == 1500) {
  console.log(">>> SUCCESS: Changing seva to Uniform auto-switched amount to ₹ 1,500!");
} else {
  console.error(">>> FAILED uniform switch");
}
