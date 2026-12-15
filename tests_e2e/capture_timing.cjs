const assert = require('node:assert/strict');
const fs = require('node:fs');
const vm = require('node:vm');
let now = 10000;
class FakeDate extends Date { static now() { return now; } }
function target() {
  const handlers = {};
  return { handlers, addEventListener(type, fn) { (handlers[type] ||= []).push(fn); }, removeEventListener() {}, fire(type, event = {}) { for (const fn of handlers[type] || []) fn(event); } };
}
const doc = Object.assign(target(), { hidden: false, documentElement: { scrollHeight: 1000 }, body: { scrollHeight: 1000 }, querySelectorAll() { return []; } });
const win = Object.assign(target(), { innerWidth: 390, innerHeight: 800, scrollY: 0, pageYOffset: 0 });
const context = { window: win, document: doc, navigator: {}, Date: FakeDate, WeakMap, Map, Math, JSON, setInterval() { return 1; }, clearInterval() {}, console };
let visibilityObserver;
context.IntersectionObserver = class {
  constructor(callback) { visibilityObserver = callback; }
  observe() {}
  disconnect() {}
};
vm.createContext(context);
vm.runInContext(fs.readFileSync(require('node:path').join(__dirname, '../simulator/telemetry.js'), 'utf8'), context);
const collector = context.window.TelemetryCollector.create({ getScreen: () => 1 });
collector.start();
collector.observeElements('button');
visibilityObserver([{ isIntersecting: true, target: { id: 'continue', getAttribute() { return null; } } }]);
now += 2501;
doc.fire('touchstart');
doc.fire('click', { target: {} });
assert.equal(collector.snapshot().hesitation.idleGapsOver2s, 1, 'phone tap should preserve preceding idle gap');
now += 100;
doc.hidden = true; doc.fire('visibilitychange');
now += 10000;
doc.hidden = false; doc.fire('visibilitychange');
now += 100; doc.fire('click', { target: {} });
assert.equal(collector.snapshot().hesitation.idleGapsOver2s, 1, 'background time should not create an idle gap');
assert.equal(collector.snapshot().elementDwellMs.continue, 2701, 'hidden tab time is excluded from element dwell');
collector.stop();
console.log('capture timing checks passed');
