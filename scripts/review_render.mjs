#!/usr/bin/env node
/** Render one slide and optional reference at equal widths. Never save the edited in-memory view. */
import { readFile, mkdir, writeFile } from 'node:fs/promises';
import { createHash } from 'node:crypto';
import { createRequire } from 'node:module';
import { homedir } from 'node:os';
import path from 'node:path';
import { pathToFileURL } from 'node:url';
import { parseArgs } from 'node:util';

const { values: args } = parseArgs({ options: {
  pptx: { type: 'string' }, reference: { type: 'string' }, slide: { type: 'string', default: '1' },
  'paper-width-mm': { type: 'string' }, 'output-dir': { type: 'string' }, help: { type: 'boolean' }
}});
const usage = 'node scripts/review_render.mjs --pptx figure.pptx --paper-width-mm 180 --output-dir back_up/review-v1 [--slide 1] [--reference preview.png]';
const hash = data => createHash('sha256').update(data).digest('hex');

async function main() {
  if (args.help) return console.log(usage);
  const widthMm = Number(args['paper-width-mm']);
  const width = Math.round(widthMm * 96 / 25.4);
  const page = Number(args.slide);
  if (!args.pptx || !args['output-dir'] || !(widthMm > 0) || !Number.isSafeInteger(width)
      || width < 1 || !Number.isSafeInteger(page) || page < 1) throw Error(usage);
  const out = path.resolve(args['output-dir']);
  if (!path.dirname(out).split(path.sep).includes('back_up')) throw Error('Use a fresh directory under back_up/.');

  const modules = process.env.RUNTIME_NODE_MODULES || path.join(homedir(),
    '.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules');
  const runtime = createRequire(path.resolve(modules, '../package.json'));
  const sharp = runtime('sharp');
  const { FileBlob, PresentationFile } = await import(pathToFileURL(runtime.resolve('@oai/artifact-tool')).href);
  const bytes = await readFile(args.pptx);
  const deck = await PresentationFile.importPptx(new FileBlob(bytes,
    'application/vnd.openxmlformats-officedocument.presentationml.presentation'));
  const slide = deck.slides.items[page - 1];
  if (!slide) throw Error('Requested slide does not exist.');
  const render = async () => {
    const blob = await deck.export({ slide, format: 'png', scale: 2 });
    return Buffer.from(await blob.arrayBuffer());
  };
  const full = await render();
  const fit = (data, pixels) => sharp(data).flatten({ background: 'white' }).resize({ width: pixels });
  const thumb = 400;
  const images = {
    'render.png': full,
    'thumbnail.png': await fit(full, thumb).png().toBuffer(),
    'paper.png': await fit(full, width).withMetadata({ density: 96 }).png().toBuffer(),
    'gray.png': await fit(full, width).greyscale().png().toBuffer()
  };
  const review = { pptx_sha256: hash(bytes), slide: page, paper_width_mm: widthMm, paper_width_px: width };
  if (args.reference) {
    const reference = await readFile(args.reference);
    review.reference_sha256 = hash(reference);
    images['reference.png'] = await fit(reference, width).png().toBuffer();
    images['reference-thumb.png'] = await fit(reference, thumb).png().toBuffer();
  }

  // Diagnostic only. Preserve short variable names, numbers and symbols where possible.
  const hidden = [];
  for (const shape of slide.shapes.items) {
    const label = shape.text?.toString() || '';
    if (/\p{Script=Latin}{3,}|\p{Script=Han}{2,}/u.test(label)) {
      hidden.push(shape.name);
      shape.text = '';
    }
  }
  review.hidden_shapes = hidden;
  images['structure.png'] = await fit(await render(), width).png().toBuffer();

  await mkdir(path.dirname(out), { recursive: true });
  await mkdir(out); // A fresh review cannot silently replace a previous one.
  for (const [file, data] of Object.entries(images)) {
    await writeFile(path.join(out, file), data, { flag: 'wx' });
  }
  await writeFile(path.join(out, 'review.json'), JSON.stringify(review, null, 2) + '\n', { flag: 'wx' });
  console.log(JSON.stringify({ out, slide: page, width, hidden: hidden.length, views: Object.keys(images) }));
}

main().catch(error => { console.error(error.message); process.exitCode = 1; });
