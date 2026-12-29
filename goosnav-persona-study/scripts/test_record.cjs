'use strict';

const assert = require('node:assert/strict');
const {spawnSync} = require('node:child_process');
const fs = require('node:fs/promises');
const os = require('node:os');
const path = require('node:path');
const {test} = require('node:test');
const {record} = require('./record.cjs');

async function fixture(t) {
  const base = await fs.mkdtemp(path.join(os.tmpdir(), 'persona-'));
  t.after(() => fs.rm(base, {recursive: true}));
  const dir = path.join(base, 'session');
  const events = async () => (await fs.readFile(path.join(dir, 'steps.jsonl'), 'utf8'))
    .trim().split('\n').map(line => JSON.parse(line));
  return {dir, events};
}

test('ordered viewports, independent directories and no raw returns or error messages', async t => {
  const {dir, events} = await fixture(t);
  let view = 'first page';
  const page = {screenshot: async options => {
    assert.equal(options.fullPage, false);
    return Buffer.from(view);
  }};
  const step = await record(page, dir);
  await step('Arrive');
  const result = await step('Select item', () => { view = 'selection'; return 'private return'; });
  assert.equal(result, 'private return');
  await assert.rejects(step('Try next', () => { view = 'dialog'; throw Error('private error'); }), /private error/);
  await assert.rejects(record(page, dir), {code: 'EEXIST'});
  const rows = await events();
  assert.deepEqual(rows.map(r => r.id), [1, 1, 2, 2, 3, 3]);
  assert.equal(JSON.stringify(rows).includes('private'), false);
  const ends = rows.filter(r => r.event === 'end');
  assert.deepEqual(ends.map(r => r.outcome), ['observation', 'action returned', 'action threw']);
  const frames = await Promise.all(ends.map(r => fs.readFile(path.join(dir, r.frame), 'utf8')));
  assert.deepEqual(frames, ['first page', 'selection', 'dialog']);
});

test('a missing frame leaves evidence of the attempt and never repeats the action', async t => {
  const {dir, events} = await fixture(t);
  const step = await record({screenshot: async () => { throw Error('page closed'); }}, dir);
  let calls = 0;
  await assert.rejects(step('Finish', () => { calls++; }), /Missing frame/);
  assert.equal(calls, 1);
  const [start, end] = await events();
  assert.equal(start.label, 'Finish');
  assert.equal(end.outcome, 'action returned');
  assert.equal(end.frame, null);
});

test('concurrent steps cannot interleave frames', async t => {
  const {dir, events} = await fixture(t);
  const step = await record({screenshot: async () => Buffer.from('screen')}, dir);
  const first = step('First');
  await assert.rejects(step('Overlapping'), /current step/);
  await first;
  assert.equal((await events()).length, 2);
});

test('offline trial records the viewport and saves the actual download', {
  skip: !process.env.PERSONA_CHROMIUM && 'Set PERSONA_CHROMIUM and provide Playwright to test the browser'
}, async t => {
  const {dir, events} = await fixture(t);
  const file = path.join(path.dirname(dir), 'page.html');
  await fs.writeFile(file, `<label>Name <input></label><button>Save</button>
    <script>
      document.querySelector('button').onclick = () => {
        const link = document.createElement('a');
        link.href = URL.createObjectURL(new Blob([document.querySelector('input').value]));
        link.download = 'name.txt';
        link.click();
      };
    </script>`);
  const run = spawnSync(process.execPath, [path.join(__dirname, 'walk.cjs'), file, dir, '375', '600'], {
    input: 'key Tab\ntype Sample Guest\nkey Tab\nkey Enter\nlook\nstop\n',
    timeout: 60000, encoding: 'utf8'
  });
  assert.equal(run.status, 0, run.error?.message || run.stderr);
  const rows = await events();
  assert.equal(JSON.stringify(rows).includes('Sample Guest'), false);
  const frames = rows.filter(r => r.event === 'end');
  assert.equal(frames.length, 6);
  for (const {frame} of frames) {
    const png = await fs.readFile(path.join(dir, frame));
    assert.equal(png.readUInt32BE(16), 375);
    assert.equal(png.readUInt32BE(20), 600);
  }
  const files = (await fs.readdir(dir)).filter(name => name.endsWith('.bin'));
  assert.equal(files.length, 1);
  assert.equal(await fs.readFile(path.join(dir, files[0]), 'utf8'), 'Sample Guest');
});
