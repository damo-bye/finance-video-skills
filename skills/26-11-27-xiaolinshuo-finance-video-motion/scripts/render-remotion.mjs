import {bundle} from '@remotion/bundler';
import {openBrowser, renderMedia, selectComposition} from '@remotion/renderer';
import {resolve} from 'node:path';

const [output, browserExecutable] = process.argv.slice(2);
if (!output) throw new Error('Pass an MP4 output path.');
const serveUrl = await bundle({
  entryPoint: resolve('src/index.ts'),
  publicDir: resolve('public'),
});
const browser = await openBrowser('chrome', {
  browserExecutable,
  chromiumOptions: {gl: process.platform === 'darwin' ? 'angle' : 'swangle'},
});
try {
  const composition = await selectComposition({
    serveUrl, id: 'Main', puppeteerInstance: browser,
  });
  await renderMedia({
    composition, serveUrl, outputLocation: output, codec: 'h264',
    muted: true, concurrency: 2, puppeteerInstance: browser,
    timeoutInMilliseconds: 120000,
  });
} finally {
  await browser.close({silent: true});
}
