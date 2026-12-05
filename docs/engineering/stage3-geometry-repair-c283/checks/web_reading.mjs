// C283 TASK-034 (REQ-024): the judged GLB as the web runtime reads it.
// In headless Chromium, the GLB is loaded by Three.js r180's GLTFLoader, the loader that the repository's offline
// viewer (examples/visual/viewer.html, whose bundle is three.js r180) uses, from the pinned packages of tools/; the page
// is the script's own (served from memory by Playwright's routing), because the viewer exposes no reading of a scene's
// identities, extents or materials. For every mesh: its node's name and `extras.ontokin` identity as Three.js holds
// them (`userData.ontokin`), its world bounding box, and its material's factors. Run with Node 22 of the
// visual-verification profile (ONTOKIN_TOOLS names tools/):
//   node docs/engineering/stage3-geometry-repair-c283/checks/web_reading.mjs FILE.glb OUT.json
// The viewer's own screenshot of the same GLB is C277's view_material_set.mjs, unchanged.
import {readFile, writeFile} from 'node:fs/promises';
import {createHash} from 'node:crypto';
import path from 'node:path';
import {fileURLToPath, pathToFileURL} from 'node:url';

const root = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '../../../..');
const tools = path.resolve(process.env.ONTOKIN_TOOLS || path.join(root, 'tools'));
const {chromium} = await import(pathToFileURL(path.join(tools, 'node_modules/playwright/index.mjs')).href);
const [glbPath, out] = process.argv.slice(2);
const glb = await readFile(glbPath);
const ORIGIN = 'http://ontokin.test';
const PAGE = `<!doctype html><meta charset="utf-8"><script type="importmap">
{"imports": {"three": "/node_modules/three/build/three.module.js", "three/addons/": "/node_modules/three/examples/jsm/"}}
</script><script type="module">
import * as THREE from 'three';
import {GLTFLoader} from 'three/addons/loaders/GLTFLoader.js';
window.read = async () => {
  const gltf = await new GLTFLoader().loadAsync('/model.glb');
  gltf.scene.updateMatrixWorld(true);
  const meshes = [];
  gltf.scene.traverse(object => {
    if (!object.isMesh) return;
    const node = object.userData.ontokin ? object : object.parent;
    const box = new THREE.Box3().setFromObject(object, true);   // precise: from the vertices
    const m = object.material;
    meshes.push({node: node.name, mesh: object.name, identity: node.userData.ontokin ?? null,
                 box_min: box.min.toArray(), box_max: box.max.toArray(),
                 material: {name: m.name, color: m.color.toArray(), opacity: m.opacity, transparent: m.transparent,
                            metalness: m.metalness, roughness: m.roughness, emissive: m.emissive.toArray(),
                            emissive_intensity: m.emissiveIntensity, transmission: m.transmission ?? null,
                            type: m.type, side: m.side}});
  });
  const nodes = [];
  gltf.scene.traverse(object => { if (object.userData.ontokin) nodes.push({name: object.name, identity: object.userData.ontokin}); });
  return {three_revision: THREE.REVISION, meshes, nodes};
};
window.ready = true;
</script>`;
const browser = await chromium.launch({headless: true, args: ['--no-sandbox']});
const errors = [];
try {
  const page = await browser.newPage();
  page.on('pageerror', error => errors.push(error.message));
  await page.route(`${ORIGIN}/**`, async route => {
    const url = new URL(route.request().url());
    if (url.pathname === '/page.html') return route.fulfill({body: PAGE, contentType: 'text/html'});
    if (url.pathname === '/model.glb') return route.fulfill({body: glb, contentType: 'model/gltf-binary'});
    if (url.pathname.startsWith('/node_modules/three/')) {
      const file = path.join(tools, url.pathname);
      if (!file.startsWith(path.join(tools, 'node_modules', 'three'))) return route.abort();
      return route.fulfill({body: await readFile(file), contentType: 'text/javascript'});
    }
    return route.abort();
  });
  await page.goto(`${ORIGIN}/page.html`);
  await page.waitForFunction(() => window.ready === true, null, {timeout: 30000});
  const reading = await page.evaluate(() => window.read());
  const report = {glb: path.basename(glbPath), glb_sha256: createHash('sha256').update(glb).digest('hex'),
                  runtime: 'headless Chromium (Playwright, pinned) with three.js GLTFLoader from tools/node_modules',
                  browser_version: browser.version(), page_errors: errors, ...reading};
  await writeFile(out, JSON.stringify(report, null, 1) + '\n');
  console.log(JSON.stringify({glb_sha256: report.glb_sha256, three_revision: reading.three_revision,
                              meshes: reading.meshes.length, nodes: reading.nodes.length, page_errors: errors}));
} finally {
  await browser.close();
}
