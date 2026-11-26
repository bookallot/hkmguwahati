const fs = require('fs');
const js = fs.readFileSync('js/custom.js', 'utf8');

let sevaOptions = [], amtOptions = [];
let sevaSelectedIndex = -1, amtSelectedIndex = -1;

global.document = {
  getElementById: function(id) {
    if (id === 'liveDonationModal') return { classList: { add: ()=>{} }, style: {}, setAttribute: ()=>{}, removeAttribute: ()=>{} };
    if (id === 'hkmModalSeva') return {
      set innerHTML(val) { sevaOptions = []; },
      appendChild: function(opt) { sevaOptions.push(opt); },
      get options() { return sevaOptions; },
      set selectedIndex(idx) { sevaSelectedIndex = idx; },
      get selectedIndex() { return sevaSelectedIndex; },
      get selectedOptions() { return sevaOptions[sevaSelectedIndex] ? [sevaOptions[sevaSelectedIndex]] : []; }
    };
    if (id === 'hkmModalAmountSelect') return {
      set innerHTML(val) { amtOptions = []; },
      appendChild: function(opt) { amtOptions.push(opt); },
      insertBefore: function(opt, ref) { amtOptions.splice(amtOptions.indexOf(ref), 0, opt); },
      get options() { return amtOptions; },
      set selectedIndex(idx) { amtSelectedIndex = idx; },
      get selectedIndex() { return amtSelectedIndex; },
      value: '1100'
    };
    if (id === 'hkmModalCustomAmountWrap') return { style: {}, querySelector: ()=>null };
    return null;
  },
  createElement: function(tag) {
    return {
      tagName: tag,
      value: '',
      text: '',
      setAttribute: function(k, v) { this[k] = v; },
      getAttribute: function(k) { return this[k]; },
      appendChild: function(child) { this.children = this.children || []; this.children.push(child); }
    };
  },
  addEventListener: function() {},
  querySelector: function() { return null; },
  querySelectorAll: function() { return []; },
  body: { classList: { add: ()=>{} }, appendChild: ()=>{} }
};
const $mock = function() {
  return {
    each: function() { return this; },
    on: function() { return this; },
    css: function() { return this; },
    fadeIn: function() { return this; },
    fadeOut: function() { return this; },
    addClass: function() { return this; },
    removeClass: function() { return this; },
    meanmenu: function() { return this; },
    counterUp: function() { return this; },
    isotope: function() { return this; },
    siblings: function() { return this; },
    hover: function() { return this; },
    find: function() { return this; },
    stop: function() { return this; },
    ready: function(cb) { if (cb) cb($mock); return this; }
  };
};
$mock.ready = function() {};
global.window = {
  $: $mock,
  jQuery: $mock,
  location: { pathname: '/donate.html' },
  addEventListener: function() {}
};
global.$ = $mock;
global.jQuery = $mock;

eval(js);

console.log('Testing openHkmDonationModal("Mangal Aarti", "1100", "nitya"):');
openHkmDonationModal('Mangal Aarti', '1100', 'nitya');
console.log('Seva options count:', sevaOptions.length);
console.log('Seva options:', sevaOptions.map(o => o.text));
console.log('Seva selectedIndex:', sevaSelectedIndex, sevaOptions[sevaSelectedIndex]?.text);
console.log('Amt options count:', amtOptions.length);
console.log('Amt options:', amtOptions.map(o => o.text));
console.log('Amt selectedIndex:', amtSelectedIndex, amtOptions[amtSelectedIndex]?.text);

console.log('\n--- Special Seva Test ---');
openHkmDonationModal('Narasimha Havan Seva', '5100', 'special');
console.log('Seva options:', sevaOptions.map(o => o.text));
console.log('Seva selected:', sevaOptions[sevaSelectedIndex]?.text);
console.log('Amt options:', amtOptions.map(o => o.text));
console.log('Amt selected:', amtOptions[amtSelectedIndex]?.text);

console.log('\n--- Education Seva Test ---');
openHkmDonationModal('Sponsor Meals for one Year', 11000, 'education');
console.log('Seva options:', sevaOptions.map(o => o.text));
console.log('Seva selected:', sevaOptions[sevaSelectedIndex]?.text);
console.log('Amt options:', amtOptions.map(o => o.text));
console.log('Amt selected:', amtOptions[amtSelectedIndex]?.text);
