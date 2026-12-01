// C277: the Khronos glTF validator and the Three.js loader on parametric GLBs (DEC-015).
// Run with the visual-verification profile's Node 22 from tools/ (where node_modules lies):
//   node ../docs/engineering/stage2-geometry-c277/checks/verify_three.mjs FILE.glb [FILE.glb ...]
// For each file it prints one JSON line: the validator's counts and, from Three.js, every mesh's
// node name, vertex and triangle counts, bounding box and material factors.
import {readFile} from 'node:fs/promises';
import path from 'node:path';
import {pathToFileURL} from 'node:url';

// The pinned packages of the visual-verification profile lie in tools/node_modules; this file lies
// elsewhere, so they are loaded by path (ONTOKIN_TOOLS, or the working directory).
const tools = path.resolve(process.env.ONTOKIN_TOOLS || process.cwd());
const load = relative => import(pathToFileURL(path.join(tools, 'node_modules', relative)).href);
const validatorModule = await load('gltf-validator/module.mjs');
const validator = validatorModule.default ?? validatorModule;
const {GLTFLoader} = await load('three/examples/jsm/loaders/GLTFLoader.js');
const {Box3, REVISION} = await load('three/build/three.module.js');

for (const file of process.argv.slice(2)) {
  const bytes = await readFile(file);
  const format = await validator.validateBytes(new Uint8Array(bytes), {uri: path.basename(file), maxIssues: 200});
  const gltf = await new GLTFLoader().parseAsync(bytes.buffer.slice(bytes.byteOffset, bytes.byteOffset + bytes.byteLength), '');
  const meshes = [];
  gltf.scene.updateMatrixWorld(true);
  gltf.scene.traverse(object => {
    if (!object.isMesh) return;
    const geometry = object.geometry;
    const box = new Box3().setFromObject(object);
    const material = object.material;
    meshes.push({node: object.parent && object.parent.name ? object.parent.name : object.name, name: object.name,
                 vertices: geometry.attributes.position.count, triangles: geometry.index ? geometry.index.count / 3 : null,
                 has_normals: Boolean(geometry.attributes.normal),
                 box_min: box.min.toArray(), box_max: box.max.toArray(),
                 material: {name: material.name, metalness: material.metalness, roughness: material.roughness,
                            color: material.color.toArray(), side: material.side}});
  });
  console.log(JSON.stringify({file: path.basename(file), three_revision: REVISION, validator_version: validator.version(),
                              errors: format.issues.numErrors, warnings: format.issues.numWarnings,
                              infos: format.issues.numInfos, hints: format.issues.numHints,
                              messages: format.issues.messages.slice(0, 10).map(m => [m.code, m.severity, m.pointer]),
                              meshes}));
}
