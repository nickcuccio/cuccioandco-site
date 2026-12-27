const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');
const root = path.join(__dirname, '..');

function getFunction(file, name, next, globals = {}) {
  const text = fs.readFileSync(path.join(root, file), 'utf8');
  const start = text.indexOf('function ' + name + '(');
  const end = text.indexOf('function ' + next + '(', start + 1);
  assert.ok(start >= 0 && end > start, file + ': missing function');
  return vm.runInNewContext(text.slice(start, end) + '\n' + name, { URL, ...globals });
}

test('Cuccio assistant only links its own site and approved service domains', () => {
  const esc = s => s.replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' })[c]);
  const link = getFunction('assistant.js', 'linkify', 'bubble', { esc });
  assert.match(link('See /tools'), /href="\/tools"/);
  assert.match(link('https://cuccioandco.com/?a=1&b=2'), /href="https:\/\/cuccioandco\.com\/\?a=1&amp;b=2"/);
  for (const url of ['https://www.cuccioandco.com/', 'https://wa.me/15512458522', 'https://cuccio.gumroad.com/l/example']) assert.match(link(url), /<a href=/);
  for (const url of ['https://cuccioandco.com.example.test/', 'https://cuccioandco.com@outside.test/', '//outside.test/', 'http://cuccioandco.com/', 'https://cuccioandco.com:8443/']) assert.doesNotMatch(link(url), /<a\b/, url);
  assert.match(link('(551) 245-8522'), /href="https:\/\/wa\.me\/15512458522"/);
  assert.equal(link('<b>hello</b>'), '&lt;b&gt;hello&lt;/b&gt;');
  assert.match(link('https://cuccioandco.com/"quoted"'), /<\/a>&quot;quoted&quot;/);
});

for (const file of ['custom-spreadsheet.html', 'es/hoja-de-excel-a-la-medida.html', 'scripts/build_custom_sheet.py']) {
  test(file + ' calculates valid examples and rejects malformed values', () => {
    const text = fs.readFileSync(path.join(root, file), 'utf8');
    const start = text.indexOf('function readNumber(');
    const end = text.indexOf('function calc(', start);
    assert.ok(start >= 0 && end > start);
    const total = vm.runInNewContext(text.slice(start, end) + '\nexampleTotal');
    const val = (n, a) => total(n, a.map(String));
    assert.equal(val(0, [14, 3, 20, 4, 20]), 97.5);
    assert.equal(val(1, [2700, 240, 60, 3]), 1000);
    assert.equal(val(2, [800, 350, 90, 25]), 930);
    assert.equal(val(2, ['10,50', 0, 0, 0]), 10.5);
    assert.equal(val(2, ['1,000', 0, 0, 0]), 1000);
    assert.equal(val(2, ['$1,234.50', 0, 0, 0]), 1234.5);
    for (const x of ['-10', '12oops', '12.3.4', '', '1,00,0', '1.000,50']) assert.ok(Number.isNaN(val(2, [x, 0, 0, 0])), x);
    assert.ok(Number.isNaN(val(0, [14, 3, 20, 4, 100])));
    assert.ok(Number.isNaN(val(1, [2700, 240, 60, 0])));
    assert.ok(Number.isNaN(val(1, [2700, 240, 60, 2.5])));
    assert.ok(Number.isNaN(val(2, [800, 350, 90, 101])));
  });
}

test('assistant only shares calculator values with explicit one-time opt-in', () => {
  const include = {checked:false};
  const mk=(label,value,id)=>({offsetParent:{},labels:[{textContent:label}],value,id,name:id,closest:()=>null});
  const inputs=[mk('Monthly income','5000','income'),mk('Account number','123456','account'),mk('Phone','555555','phone'),mk('Invalid','a1','invalid')];
  const document={querySelector:()=>({querySelectorAll:()=>inputs})};
  const screen=getFunction('assistant.js','screen','handCard',{include,document});
  assert.equal(screen(),'');
  include.checked=true;
  assert.match(screen(),/Monthly income: 5000/);
  assert.equal(include.checked,false);
  include.checked=true;
  const out=screen(); assert.doesNotMatch(out,/123456|555555|a1/);
});
