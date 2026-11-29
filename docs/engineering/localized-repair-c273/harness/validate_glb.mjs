// C273 format validation of the Blender route's GLB files (TASK-027, REQ-019, DEC-010).
// Runs the committed Khronos validator (tools/package-lock.json) on each given GLB and on a
// deliberately truncated copy of the first one, which must be refused. tools/verify_gltf.mjs is
// not used because it reads OntoKin's own metadata and a reference file beside each GLB.
// Usage: node docs/engineering/localized-repair-c273/harness/validate_glb.mjs OUTPUT.json GLB [GLB ...]
// Exit status 0 only when no delivered file has an error and the truncated copy is refused.
import {readFile, writeFile} from 'node:fs/promises';
import {createHash} from 'node:crypto';
import {createRequire} from 'node:module';
import path from 'node:path';
import {fileURLToPath} from 'node:url';

const root = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '../../../..');
const validator = createRequire(path.join(root, 'tools/package.json'))('gltf-validator');
const [output, ...files] = process.argv.slice(2);
if (!output || files.length === 0) throw new Error('Usage: validate_glb.mjs OUTPUT.json GLB [GLB ...]');
const sha256 = bytes => createHash('sha256').update(bytes).digest('hex');

async function validate(bytes, uri) {
  const result = await validator.validateBytes(new Uint8Array(bytes), {uri, maxIssues: 500});
  return {
    uri, bytes: bytes.length, sha256: sha256(bytes),
    errors: result.issues.numErrors, warnings: result.issues.numWarnings,
    infos: result.issues.numInfos, hints: result.issues.numHints,
    messages: result.issues.messages.map(m => ({code: m.code, severity: m.severity, message: m.message, pointer: m.pointer ?? null})),
    generator: result.info?.generator ?? null, version: result.info?.version ?? null,
    animationCount: result.info?.animationCount ?? null, nodeCount: result.info?.nodeCount ?? null,
  };
}

const reports = [];
for (const file of files) {
  const bytes = await readFile(file);
  reports.push(await validate(bytes, path.basename(file)));
}
const first = await readFile(files[0]);
const truncatedBytes = first.subarray(0, Math.floor(first.length / 2));
const truncated = await validate(truncatedBytes, 'truncated-' + path.basename(files[0]));
const report = {
  schema: 'ontokin.c273.glb-validation/1',
  validator: {package: 'gltf-validator', version: validator.version()},
  node: process.version,
  files: reports,
  truncatedCopy: {...truncated, of: path.basename(files[0]), refused: truncated.errors > 0},
  passed: reports.every(r => r.errors === 0) && truncated.errors > 0,
};
await writeFile(output, JSON.stringify(report, null, 1) + '\n');
console.log(JSON.stringify({files: reports.length, errors: reports.reduce((n, r) => n + r.errors, 0),
  warnings: reports.reduce((n, r) => n + r.warnings, 0), truncatedRefused: report.truncatedCopy.refused, passed: report.passed}));
if (!report.passed) process.exitCode = 1;
