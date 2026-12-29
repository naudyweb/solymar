const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');

const root = path.join(__dirname, '..');

test('la imagen al compartir existe, es JPG y pesa menos de 300 KB', () => {
  for (const dir of ['', 'en', 'blog', 'en/blog']) {
    for (const file of fs.readdirSync(path.join(root, dir)).filter((f) => f.endsWith('.html'))) {
      const html = fs.readFileSync(path.join(root, dir, file), 'utf8');
      for (const [, image] of html.matchAll(/(?:og|twitter):image" content="https:\/\/solymarparacas\.com\/([^"]+)"/g)) {
        assert.match(image, /\.jpg$/, `${dir}/${file}`);
        assert.ok(fs.statSync(path.join(root, image)).size <= 300_000, `${dir}/${file}: ${image}`);
      }
    }
  }
});
