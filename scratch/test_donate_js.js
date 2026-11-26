// Test donate.html behavior
const fs = require('fs');
const vm = require('vm');

const jsContent = fs.readFileSync('js/custom.js', 'utf8');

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
  matches() { return false; }
  appendChild(child) {
    if (child.tagName === 'OPTGROUP') {
      for (let opt of child.options) this.options.push(opt);
    } else {
      this.options.push(child);
    }
  }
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
  addEventListener: (event, handler, capture) => {
    documentMock._listeners[event] = handler;
  },
  _elements: {},
  _listeners: {}
};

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
function jQueryMock() { return jQueryObj; }
jQueryMock.on = () => jQueryObj;
jQueryMock.ready = (fn) => { if (fn) fn(jQueryMock); return jQueryObj; };

const windowMock = {
  location: { pathname: '/donate.html' },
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

vm.createContext(sandbox);
vm.runInContext(jsContent, sandbox);

console.log("=== Testing donate.html All Sevas Modal ===");
sandbox.openHkmDonationModal('Mangal Aarti', 1100);

const sevaSelect = documentMock._elements['hkmModalSeva'];
const amtSelect = documentMock._elements['hkmModalAmountSelect'];

console.log("All Sevas count in modal:", sevaSelect.options.length);
console.log("Selected seva:", (sevaSelect.options[sevaSelect.selectedIndex] || {}).value);
console.log("Selected amount:", (amtSelect.options[amtSelect.selectedIndex] || {}).value);

if ((sevaSelect.options[sevaSelect.selectedIndex] || {}).value === 'Mangal Aarti' &&
    (amtSelect.options[amtSelect.selectedIndex] || {}).value == 1100) {
  console.log(">>> SUCCESS: Mangal Aarti preselected with ₹ 1,100 on donate.html!");
} else {
  console.error(">>> FAILED Mangal Aarti preselection");
}

console.log("\n=== Testing Unintercepted Header & Topbar Link to donate.html ===");
const clickHandler = documentMock._listeners['click'];
let defaultPrevented = false;

const fakeEvent = {
  target: {
    closest: (selector) => {
      const el = new MockElement('a');
      el.setAttribute('href', 'donate.html');
      el.textContent = 'DONATE NOW SAVE TAX (80G)';
      return el;
    }
  },
  preventDefault: () => { defaultPrevented = true; },
  stopPropagation: () => {}
};

clickHandler(fakeEvent);
console.log("Did click on donate.html call preventDefault?", defaultPrevented);
if (!defaultPrevented) {
  console.log(">>> SUCCESS: Clicking DONATE NOW SAVE TAX (80G) or Donate Online navigates directly to donate.html without interception!");
} else {
  console.error(">>> FAILED: Navigation was intercepted!");
}
