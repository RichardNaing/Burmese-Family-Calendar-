// The buy/support pill is injected into both public pages and must keep
// the live Gumroad bundle and Ko-fi Shop links.
import test from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';

const GUMROAD = 'https://rnbotfamily.gumroad.com/l/hepkly';
const KOFI = 'https://ko-fi.com/s/9d2556f2ed';
const PAGES = ['index.html', 'tactile/index.html', 'docs/index.html', 'docs/tactile/index.html'];

for (const page of PAGES) {
  test(`${page} shows the support CTA with both shop links`, () => {
    const html = readFileSync(page, 'utf8');
    assert.match(html, /id="bcCta"/);
    assert.match(html, /class="bc-cta"/);
    assert.ok(html.includes(`href="${GUMROAD}"`), GUMROAD);
    assert.ok(html.includes(`href="${KOFI}"`), KOFI);
    assert.match(html, /aria-label="Support this calendar"/);
    assert.equal(html.split('id="bcCta"').length - 1, 1);
  });
}

test('page sources keep a single CTA include for the next build', () => {
  for (const src of ['src/app.html', 'src/tactile.html']) {
    const html = readFileSync(src, 'utf8');
    assert.equal(html.split('<!--SITE_CTA-->').length - 1, 1, src);
    assert.equal(html.includes('rnbotfamily.gumroad.com'), false);
  }
  const partial = readFileSync('src/site-cta.html', 'utf8');
  assert.ok(partial.includes(`href="${GUMROAD}"`));
  assert.ok(partial.includes(`href="${KOFI}"`));
});
