const fs = require('fs');

// Mock jQuery
const $ = function(sel) {
  return {
    each: function() {},
    on: function() {},
    fadeIn: function() { return this; },
    fadeOut: function() { return this; },
    addClass: function() { return this; },
    removeClass: function() { return this; },
    css: function() { return this; },
    meanmenu: function() {},
    counterUp: function() {},
    isotope: function() { return this; },
    siblings: function() { return this; },
    attr: function() { return ''; },
    hover: function() {},
    find: function() { return this; },
    stop: function() { return this; },
    ready: function(fn) { fn($); }
  };
};
$.fn = {};
global.jQuery = $;
global.$ = $;

class MockElement {
  constructor(id, tagName = 'div') {
    this.id = id;
    this.tagName = tagName;
    this.innerHTML = '';
    this.value = '';
    this.style = {};
    this.classList = {
      add: (c) => {},
      remove: (c) => {},
      contains: (c) => false
    };
    this.options = [];
    this.selectedOptions = [];
    this.attributes = {};
  }
  setAttribute(k, v) { this.attributes[k] = v; }
  getAttribute(k) { return this.attributes[k] || null; }
  removeAttribute(k) { delete this.attributes[k]; }
  appendChild(child) { this.options.push(child); }
  insertBefore(child, ref) { this.options.unshift(child); }
  querySelector() { return new MockElement('inner'); }
  querySelectorAll() { return []; }
}

const elements = {};
const document = {
  getElementById: (id) => {
    if (!elements[id]) {
      elements[id] = new MockElement(id, id.toLowerCase().includes('select') || id.toLowerCase().includes('seva') ? 'select' : 'div');
    }
    return elements[id];
  },
  createElement: (tag) => new MockElement('created', tag),
  addEventListener: () => {},
  body: new MockElement('body'),
  querySelector: () => null,
  querySelectorAll: () => []
};

const window = {
  location: { pathname: '/ekadashi-seva.html' },
  document: document,
  jQuery: $,
  bootstrap: {
    Modal: {
      getOrCreateInstance: (el) => ({
        show: () => { console.log('>>> Bootstrap Modal SHOW called successfully on:', el.id); },
        hide: () => {}
      })
    }
  }
};

global.window = window;
global.document = document;
global.bootstrap = window.bootstrap;

// Read custom.js
const customJs = fs.readFileSync('js/custom.js', 'utf8');
try {
  eval(customJs);
  console.log('Evaluated custom.js successfully!');
  console.log('Testing openHkmDonationModal with Ekadashi Bhog Seva...');
  openHkmDonationModal('Ekadashi Bhog Seva', 2100, 'ekadashi');
  console.log('Testing openHkmDonationModal with Mangal Aarti...');
  openHkmDonationModal('Mangal Aarti', 1100, 'nitya');
  console.log('ALL TESTS PASSED!');
} catch (err) {
  console.error('ERROR in custom.js:', err);
}
