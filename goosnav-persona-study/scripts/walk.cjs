#!/usr/bin/env node
/** Interactive, single-page driver for trusted offline HTML with fictional data. */
'use strict';

const fs = require('node:fs/promises');
const path = require('node:path');
const readline = require('node:readline');
const {pathToFileURL} = require('node:url');
const {record} = require('./record.cjs');

async function walk() {
  const [file, destination, width = '1280', height = '800'] = process.argv.slice(2);
  if (!file || !destination || ![width, height].every(n => /^[1-9]\d{1,3}$/.test(n))) {
    throw Error('Usage: node walk.cjs local-page.html NEW_DIRECTORY [WIDTH HEIGHT]');
  }
  if (!/\.html?$/i.test(file) || !(await fs.stat(file)).isFile()) throw Error('Expected a local HTML file.');
  const {chromium} = require(require.resolve('playwright', {paths: [process.cwd(), __dirname]}));
  const browser = await chromium.launch({executablePath: process.env.PERSONA_CHROMIUM || undefined});
  try {
    const viewport = {width: Number(width), height: Number(height)};
    const page = await browser.newPage({viewport, offline: true, acceptDownloads: true});
    const step = await record(page, destination);
    const downloads = [];
    let frame = 0;

    page.on('download', download => {
      // Never use a page-supplied filename as a path or open the file.
      const name = 'step-' + frame + '-download-' + (downloads.length + 1) + '.bin';
      downloads.push(download.saveAs(path.join(destination, name)).then(
        () => console.log('Saved', name),
        () => { console.error('Download failed', name); process.exitCode = 1; }
      ));
    });

    async function take(label, operation) {
      frame++;
      try {
        await step(label, operation);
      } finally {
        await Promise.all(downloads);
      }
      console.log('View', path.join(destination, String(frame).padStart(3, '0') + '.png'));
    }

    await page.goto(pathToFileURL(path.resolve(file)).href, {timeout: 15000});
    await take('Arrival');
    const input = readline.createInterface({input: process.stdin, terminal: false});
    for await (const line of input) {
      const [op, a, b] = line.split(' ');
      if (line === 'stop') break;
      if (line === 'look') await take('Observe');
      else if (/^click \d+ \d+$/.test(line) && Number(a) < viewport.width && Number(b) < viewport.height) {
        await take(line, () => page.mouse.click(Number(a), Number(b)));
      } else if (/^scroll -?\d{1,5}$/.test(line)) {
        await take(line, () => page.mouse.wheel(0, Number(a)));
      } else if (/^key (Shift\+Tab|Tab|Enter|Space|Escape|Arrow(Left|Right|Up|Down)|Home|End|Backspace|PageUp|PageDown)$/.test(line)) {
        await take(line, () => page.keyboard.press(a));
      } else if (op === 'type' && line.length > 5) {
        await take('Enter fictional text', () => page.keyboard.insertText(line.slice(5)));
      } else {
        console.error('Use click X Y, scroll Y, key KEY, type TEXT, look or stop.');
      }
    }
    await Promise.all(downloads);
  } finally {
    await browser.close();
  }
}

walk().catch(error => {
  console.error(error.message);
  process.exitCode = 1;
});
