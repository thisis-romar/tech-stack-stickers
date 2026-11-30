#!/usr/bin/env node
import { createHash } from 'node:crypto';
import { mkdir, readFile, readdir, writeFile } from 'node:fs/promises';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import { parseArgs } from 'node:util';

const root = fileURLToPath(new URL('../', import.meta.url));
const read = (file) => readFile(path.join(root, file));
const readJson = async (file) => JSON.parse(await read(file));
const slugPattern = /^[a-z0-9]+(?:-[a-z0-9]+)*$/;

async function main() {
  const { values } = parseArgs({
    options: { group: { type: 'string' }, check: { type: 'boolean' } },
  });
  const groups = await readJson('data/glyph-groups.json');
  const activeGroup = values.group ?? await read('data/active-glyph-group.txt')
    .then((data) => data.toString().trim())
    .catch((error) => {
      if (error.code !== 'ENOENT') throw error;
      return undefined;
    });
  if (!slugPattern.test(activeGroup ?? '') || !Object.hasOwn(groups, activeGroup)) {
    throw new Error(`Choose a glyph group with --group. Available groups: ${Object.keys(groups).join(', ')}`);
  }

  const group = groups[activeGroup];
  const [baseCatalog, overrides] = await Promise.all([
    readJson('data/catalog.json'),
    readJson('data/glyph-sources.json'),
  ]);
  const sources = new Map(baseCatalog.map(({ slug, title, source, attribution, license, guidelines }) =>
    [slug, { title, source, attribution, license, guidelines, kind: 'existing-catalog', file: `assets/svg/${slug}.svg` }]));
  for (const [slug, source] of Object.entries(overrides)) sources.set(slug, source);

  if (!group.slugs.length || new Set(group.slugs).size !== group.slugs.length) {
    throw new Error(`Group ${activeGroup} must list unique glyphs`);
  }
  const files = new Map();
  const glyphs = [];
  for (const slug of group.slugs) {
    if (!slugPattern.test(slug)) throw new Error(`Invalid glyph slug ${slug}`);
    const source = sources.get(slug);
    if (!source?.source) throw new Error(`Missing SVG provenance for ${slug}`);
    const { file, ...provenance } = source;
    const svg = await read(file);
    if (!/<svg[\s>]/.test(svg.toString())) throw new Error(`Invalid SVG for ${slug} at ${file}`);
    const output = `${slug}.svg`;
    files.set(output, svg);
    glyphs.push({
      slug, ...provenance, sourceFile: file, file: output,
      sha256: createHash('sha256').update(svg).digest('hex'),
    });
  }

  files.set('index.json', Buffer.from(`${JSON.stringify({ group: activeGroup, title: group.title, glyphs }, null, 2)}\n`));
  const destination = path.join(root, 'glyphs', activeGroup);
  if (values.check) {
    const names = (await readdir(destination)).sort();
    if (names.join('\n') !== [...files.keys()].sort().join('\n')) {
      throw new Error(`Unexpected files in glyphs/${activeGroup}`);
    }
    for (const [name, expected] of files) {
      if (!expected.equals(await readFile(path.join(destination, name)))) {
        throw new Error(`Stale generated file glyphs/${activeGroup}/${name}`);
      }
    }
  } else {
    await mkdir(destination, { recursive: true });
    for (const [name, data] of files) await writeFile(path.join(destination, name), data);
  }
  console.log(`${values.check ? 'Verified' : 'Generated'} ${glyphs.length} SVGs in glyphs/${activeGroup}/`);
}

main().catch((error) => {
  console.error(error.message);
  process.exitCode = 1;
});
