/** Optional capture for a clean Playwright page with fictional data.
 * The caller owns the browser, acts on visible evidence and saves any outputs.
 * Each step records an operator-supplied description and the resulting viewport.
 */
'use strict';

const fs = require('node:fs/promises');
const path = require('node:path');

async function record(page, directory) {
  const root = path.resolve(directory);
  await fs.mkdir(root, {mode: 0o700});
  const journal = path.join(root, 'steps.jsonl');
  const write = entry => fs.appendFile(journal, JSON.stringify(entry) + '\n', {mode: 0o600});
  let count = 0;
  let busy = false;

  return async function step(label, action) {
    if (busy) throw new Error('Finish the current step before taking another.');
    if (typeof label !== 'string' || !label.trim()) throw new Error('Describe the interaction.');
    if (action !== undefined && typeof action !== 'function') throw new TypeError('Expected an action.');
    busy = true;
    const id = ++count;
    const frame = String(id).padStart(3, '0') + '.png';
    try {
      await write({id, event: 'start', at: new Date().toISOString(), label});
      let result;
      let failure;
      let outcome = 'observation';
      if (action) {
        try {
          result = await action();
          outcome = 'action returned';
        } catch (error) {
          failure = error;
          outcome = 'action threw';
        }
      }
      let captureError;
      let saved = false;
      try {
        const image = await page.screenshot({type: 'png', fullPage: false, timeout: 5000});
        await fs.writeFile(path.join(root, frame), image, {flag: 'wx', mode: 0o600});
        saved = true;
      } catch (error) {
        captureError = error;
      }
      await write({id, event: 'end', at: new Date().toISOString(), outcome, frame: saved ? frame : null});
      if (!saved) {
        const errors = outcome === 'action threw' ? [failure, captureError] : [captureError];
        throw new AggregateError(errors, 'Missing frame. Check the app state before any retry.');
      }
      if (outcome === 'action threw') throw failure;
      return result;
    } finally {
      busy = false;
    }
  };
}

module.exports = {record};
