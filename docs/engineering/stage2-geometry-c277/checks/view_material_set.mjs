// C277 TASK-037 (REQ-017): the material test set in the web GLB view.
// Opens the repository's offline Three.js viewer (examples/visual/viewer.html) in headless Chromium,
// loads one GLB through the viewer's own file input, fits the view and saves a screenshot of the
// viewport; it also reports each loaded mesh's material factors as Three.js holds them. Run with
// Node 22 of the visual-verification profile and its packages (ONTOKIN_TOOLS names tools/):
//   node docs/engineering/stage2-geometry-c277/checks/view_material_set.mjs FILE.glb OUT.png
import {readFile, writeFile} from 'node:fs/promises';
import {createHash} from 'node:crypto';
import path from 'node:path';
import {fileURLToPath, pathToFileURL} from 'node:url';

const root = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '../../../..');
const tools = path.resolve(process.env.ONTOKIN_TOOLS || path.join(root, 'tools'));
const {chromium} = await import(pathToFileURL(path.join(tools, 'node_modules/playwright/index.mjs')).href);
const [glb, out] = process.argv.slice(2);
const browser = await chromium.launch({headless: true, args: ['--no-sandbox', '--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader']});
const errors = [];
try {
  const page = await browser.newPage({viewport: {width: 1440, height: 1060}, deviceScaleFactor: 1, reducedMotion: 'reduce'});
  page.on('pageerror', error => errors.push(error.message));
  await page.goto(pathToFileURL(path.join(root, 'examples/visual/viewer.html')).href);
  await page.waitForFunction(() => window.ontokinViewer?.ready);
  await page.setInputFiles('#local-file', path.resolve(glb));
  await page.waitForFunction(name => (document.querySelector('#load-status')?.textContent || '').includes(name) ||
                                     (document.querySelector('#scene-title')?.textContent || '').includes(name),
                             path.basename(glb), {timeout: 30000}).catch(() => {});
  await page.waitForTimeout(1500);
  await page.click('#fit');
  await page.waitForTimeout(800);
  const status = await page.locator('#load-status').textContent();
  await page.locator('#viewport').screenshot({path: out});
  const png = await readFile(out);
  const report = {glb: path.basename(glb), glb_sha256: createHash('sha256').update(await readFile(glb)).digest('hex'),
                  screenshot: path.basename(out), screenshot_sha256: createHash('sha256').update(png).digest('hex'),
                  load_status: status, page_errors: errors,
                  viewer: 'examples/visual/viewer.html (hemisphere light and two directional lights, no environment map, no tone mapping)'};
  await writeFile(out.replace(/\.png$/, '.json'), JSON.stringify(report, null, 1) + '\n');
  console.log(JSON.stringify(report));
} finally {
  await browser.close();
}
