/* THE HOMEPAGE ASK BOX, DRIVEN FOR REAL.
 *
 * The docket box has tests/ask_engine.mjs, which asks every catalogued
 * question in a live page. This is the other box: no engine, no index, one
 * field on the front page that talks to the worker.
 *
 * The WORKER is stubbed with canned ndjson and nothing below the fetch is.
 * The streaming reader, the sentence rendering, the citation links, the
 * withheld wording, the conversation memory and the growth from one field to
 * a thread are all the code that ships. What is deliberately NOT tested here
 * is whether the model writes a good answer, because that is not this file's
 * to know and workers/ask has its own suite for the guard.
 *
 * The two things most likely to break it quietly, and so the two things
 * asserted hardest:
 *   the follow-up sends the WHOLE conversation, not just the new line
 *   only text that survived the guard goes back to the model
 *
 * Needs a built site.
 *   python3 scripts/browser_suites.py --suite home_ask      (builds under out/)
 *   SITE=<built site> node tests/home_ask.mjs                  (CI)
 */
import { chromium } from './playwright_resolve.mjs';
const SITE = process.env.SITE;
if (!SITE) { console.error('set SITE to a built site directory'); process.exit(2); }
// The pre-installed browser when there is one, whatever playwright resolves
// otherwise, so this runs the same on a runner as on a workstation.
const exe = process.env.PLAYWRIGHT_CHROMIUM || '/opt/pw-browsers/chromium';
const b = await chromium.launch((await import('node:fs')).existsSync(exe) ? { executablePath: exe } : {});
let fail = 0, pass = 0;
const ok = (l, c, d = '') => { if (c) { pass++; return; } fail++; console.log(`  FAIL  ${l}${d ? '  ' + d : ''}`); };

const page = await b.newPage({ viewport: { width: 430, height: 900 }, deviceScaleFactor: 2, timezoneId: 'America/Anchorage' });
const errs = [];
page.on('pageerror', e => { if (!/turnstile/i.test(String(e))) errs.push(String(e)); });
// A file:// page cannot fetch, and the homepage's video section fetches
// videos/videos.json on scroll. That failure is this harness, not the page:
// on the real site it is an ordinary request to a file that is right there.
// Same reasoning as the turnstile exclusion above, and the same list
// tests/ask_engine.mjs keeps for the same reason.
const HARNESS = /CORS|ERR_|URL scheme|font|turnstile|challenges\.cloudflare/i;
page.on('console', m => {
  if (m.type() === 'error' && !HARNESS.test(m.text())) errs.push(m.text());
});
await page.route('**://challenges.cloudflare.com/**', r => r.abort());
// Keep the external news service deterministic in this Ask suite, including before
// its first publication. Carousel/network recovery is covered by news_headline.mjs.
const newsSeed = (await import('node:fs')).readFileSync(
  new URL('../ledger/news/latest.json', import.meta.url), 'utf8');
await page.route('**/news-data/ledger/news/latest.json*', r => r.fulfill({
  status: 200, contentType: 'application/json', body: newsSeed,
  headers: { 'access-control-allow-origin': '*' },
}));

// The worker, stubbed. Two turns, so conversation memory is observable.
let seen = [];
await page.route('**/answer', async (route) => {
  seen.push(JSON.parse(route.request().postData()));
  const lines = seen.length === 1
    ? [{ stage: 'Reading the record' },
       { sentence: 'The Air Force decides it, with Defense Logistics Agency Energy.' },
       { sentence: 'See [[eielson-oklo-microreactor]] for the filings.' },
       { sentence: 'Want the date it lands?' },
       { done: true }]
    : [{ stage: 'Reading the record' },
       { sentence: 'No date is published for it yet.' },
       { withheld: 'numeral' }];
  await route.fulfill({ status: 200, contentType: 'application/x-ndjson',
    body: lines.map(l => JSON.stringify(l)).join('\n') + '\n' });
});

await page.goto('file://' + SITE + '/index.html');
await page.waitForTimeout(400);

// ---- collapsed
const shellBox = await page.locator('.hask').boundingBox();
ok('the box starts compact', shellBox.height < 400, `${Math.round(shellBox.height)}px tall`);
ok('the thread is hidden until asked', await page.locator('#haskout').isHidden());
// THE FOCAL POINT (owner, December 12th, 2026: "it should be the focal point...
// That should be the main thing that you see when you go to our website").
// The box used to be the last thing in the hero, under the buttons, the
// signup and the stats, about 800 pixels down. These three hold it at the top.
{
  const cta = await page.locator('.hero .ctarow').first().boundingBox();
  const field = await page.locator('#haskq').boundingBox();
  ok('the box comes before the buttons', shellBox.y < cta.y, `${Math.round(shellBox.y)} vs ${Math.round(cta.y)}`);
  ok('the field is on the first screen of a phone', field.y + field.height < 900,
    `field ends at ${Math.round(field.y + field.height)}`);
  ok('it is the first thing in the hero a reader can type into',
    await page.evaluate(() => document.querySelector('.hero input') === document.getElementById('haskq')));
  ok('it offers real questions', (await page.locator('.hasktry').count()) >= 2,
    `${await page.locator('.hasktry').count()} starters`);
}
await page.screenshot({ path: process.env.OUT1 || '/tmp/hask-collapsed.png' });

// ---- ask
// The widget, stubbed the way Cloudflare drives it: the box arms on focus and
// hands render() a callback, so this is the real token path with the network
// taken out. (With no widget at all the client reports the check as blocked
// and posts nothing, which has its own case at the end of this file.)
await page.focus('#haskq');
await page.evaluate(() => {
  window.turnstile = {
    render: (el, o) => { setTimeout(() => o.callback('test-token'), 5); return 1; },
    reset: () => { setTimeout(() => window.__tscb && window.__tscb('test-token'), 5); },
  };
  const o = { callback: null };
  window.turnstile.render = (el, opt) => { window.__tscb = opt.callback;
    setTimeout(() => opt.callback('test-token'), 5); return 1; };
  window.haskTurnstileReady();
});
await page.waitForTimeout(60);
await page.fill('#haskq', 'who decides the eielson microreactor');
await page.click('#haskgo');
await page.waitForSelector('.haskfrom', { timeout: 8000 });

ok('the question is shown back', (await page.locator('.haskq').first().textContent()).includes('eielson'));
const ans = await page.locator('.haska').first().textContent();
ok('every sentence landed', ans.includes('Air Force') && ans.includes('Want the date'), ans);
ok('the citation became a docket link',
  (await page.locator('.haska a.cite').first().getAttribute('href')) === 'docket/eielson-oklo-microreactor/');
ok('the starter line stepped aside', await page.locator('.hasknote').isHidden());
ok('and so did the starters', await page.locator('.hasktries').isHidden());
ok('provenance appears', (await page.locator('.haskfrom').textContent()).includes('Every figure checked'));
ok('the field is ready again', (await page.inputValue('#haskq')) === '');
ok('it sent only the question the first time', seen[0].messages.length === 1, JSON.stringify(seen[0].messages));

// ---- the closing offer, as one press
ok('the offer became a chip',
  (await page.locator('.hasknext').textContent()) === 'Yes, show me');
await page.click('.hasknext');
await page.waitForTimeout(120);
ok('pressing it loads the question',
  (await page.inputValue('#haskq')) === 'Show me the date it lands.',
  await page.inputValue('#haskq'));
/* Two presses on purpose. Sending is the metered call, and this page says so
   above the button, so a chip that sent by itself would spend on a mis-tap. */
ok('but does not send it', seen.length === 1, `${seen.length} requests`);
ok('the chip goes once it has been taken up',
  await page.locator('.hasknext').count() === 0);

// ---- follow up
await page.fill('#haskq', 'when');
await page.click('#haskgo');
await page.waitForSelector('.haskstop', { timeout: 8000 });
ok('the follow-up carried the whole conversation', seen[1].messages.length === 3,
  JSON.stringify(seen[1].messages.map(m => m.role)));
// The assistant turn the model is handed back is the text that PASSED the
// guard, sentence for sentence. A sentence the reader never saw must not be
// one the model can build its next answer on.
ok('only text that survived the guard went back to the model',
  seen[1].messages[1].role === 'assistant' &&
  seen[1].messages[1].content ===
    'The Air Force decides it, with Defense Logistics Agency Energy. ' +
    'See [[eielson-oklo-microreactor]] for the filings. Want the date it lands?',
  JSON.stringify(seen[1].messages[1]));
ok('the withheld reason is named',
  (await page.locator('.haskstop').textContent()).includes('stated a figure the record does not carry'),
  await page.locator('.haskstop').textContent());
ok('two exchanges are on screen', (await page.locator('.haskq').count()) === 2);
/* The offer is always the answer's last sentence, so a cut answer never has
   one. Inventing a follow-up here would offer to answer something the record
   never offered. */
ok('a cut answer gets no chip', (await page.locator('.hasknext').count()) === 0);
const grown = await page.locator('.hask').boundingBox();
// The starters and the note step aside when a thread opens, so the box's own
// height is no longer the measure of the conversation. The thread's is, and
// the box as a whole must still end up taller than it was at rest.
const threadBox = await page.locator('#haskout').boundingBox();
ok('the box grew with the conversation',
  threadBox.height > 150 && grown.height > shellBox.height,
  `box ${Math.round(shellBox.height)} -> ${Math.round(grown.height)}, thread ${Math.round(threadBox.height)}`);
// Settled, not mid-flight: the second ask starts a smooth scroll and a
// screenshot taken during it shows the page halfway between two positions.
await page.waitForTimeout(900);
await page.evaluate(() => document.getElementById('hask')
  .scrollIntoView({ block: 'center' }));
await page.waitForTimeout(300);
await page.screenshot({ path: process.env.OUT2 || '/tmp/hask-open.png' });

// ---- the month's ceiling
// This path fires at most once a month and is therefore the one nobody sees
// until it matters. The worker's capped body names the engine above the field
// and the archive button below it, and the front page has neither, so what
// must NOT happen here is the worker's sentence reaching a reader.
await page.click('.haskagain');
await page.waitForTimeout(150);
await page.unroute('**/answer');
await page.route('**/answer', async (route) => {
  await route.fulfill({ status: 200, contentType: 'application/x-ndjson',
    body: JSON.stringify({ text: '', withheld: false, capped: true,
      error: 'The written answer lane has reached this month\'s limit. ' +
             'The box above still answers from the record, and the full ' +
             'archive search below still works.' }) + '\n' });
});
await page.fill('#haskq', 'anything at all');
await page.click('#haskgo');
await page.waitForSelector('.haskfrom', { timeout: 8000 });
{
  const said = await page.locator('.haska').first().textContent();
  ok('the cap is explained', said.includes("this month's last written answer"), said);
  ok('and NOT with the worker\'s docket-shaped copy',
    !said.includes('box above') && !said.includes('archive search'), said);
  ok('it points at the page that still answers free',
    (await page.locator('.haska a').first().getAttribute('href')) === 'docket/');
}

// ---- start over
await page.click('.haskagain');
await page.waitForTimeout(200);
ok('start over clears the thread', await page.locator('#haskout').isHidden());
ok('and brings the starter line back', await page.locator('.hasknote').isVisible());

// Everything the page does lazily, done, before the last assertion. The
// video section loads on scroll, so a test that never reached it was passing
// on a page that had not finished being itself. It went red on CI and green
// here for exactly that reason, which is a flaky test rather than a lucky one.
await page.evaluate(() => window.scrollTo(0, document.body.scrollHeight));
await page.waitForTimeout(700);

// ---- feedback
// The note under the field used to describe the box to somebody who had not used it yet. What
// a reader can act on is that the model is still being worked on, and a way to say when it is
// wrong. The dialog is driven from ASK_COMMON_JS and shared with the docket box, so each
// client hands it that page's own last exchange.
let fbSent = null;
await page.route('**/formsubmit.co/**', async (r) => {
  fbSent = JSON.parse(r.request().postData());
  await r.fulfill({ status: 200, contentType: 'application/json', body: '{"success":"true"}' });
});
ok('the note names the model',
  (await page.locator('.hasknote').textContent()).includes('Model in training'));
// Start over has already run above, so the box is at rest and the note is back.
await page.click('[data-askfb]');
await page.waitForTimeout(250);
ok('the dialog opens', await page.locator('#askfb').isVisible());
await page.fill('#askfbtext', 'it missed a filing');
await page.click('#askfbsend');
await page.waitForTimeout(400);
ok('feedback reaches the forwarder', fbSent && fbSent.feedback === 'it missed a filing',
  JSON.stringify(fbSent));
ok('and is labelled for this product', fbSent && /Alaska AI/.test(fbSent._subject),
  fbSent && fbSent._subject);

// =====================================================================
// THE HUMAN CHECK, IN EVERY WAY IT CAN GO (owner, December 12th, 2026: "I put
// a question and it just errors out on pass the human check. It doesn't even
// work").
//
// What shipped before waited 15 seconds for a pass, then posted the question
// with no pass at all, which the worker refuses every time. The comment above
// the first ask in this file called that "a separate case and not this one",
// and no test covered it, so it reached the owner instead. Each case below is
// a fresh page with Cloudflare's script replaced by a stub that behaves the
// way the real widget does in that situation.
// =====================================================================
const TS_STUB = `
  window.__ts = { opts: null, resets: 0, renders: 0 };
  window.turnstile = {
    render: function(el, o){ window.__ts.opts = o; window.__ts.renders++;
      (window.__tsPlan || function(){})(o, 'render'); return 'w1'; },
    reset: function(){ window.__ts.resets++;
      (window.__tsPlan || function(){})(window.__ts.opts, 'reset'); }
  };
  if (window.haskTurnstileReady) window.haskTurnstileReady();
`;
const ANSWER = [{ stage: 'Reading the record' },
  { sentence: 'Two comment windows are open.' }, { done: true }]
  .map(l => JSON.stringify(l)).join('\n') + '\n';
async function fresh(plan, { script = 'stub', answers = null } = {}) {
  const pg = await b.newPage({ viewport: { width: 430, height: 900 }, deviceScaleFactor: 2, timezoneId: 'America/Anchorage' });
  pg.on('pageerror', e => { if (!/turnstile/i.test(String(e))) errs.push(String(e)); });
  // A stubbed 403 is logged by the browser as a failed resource. That is the
  // refusal these cases ask for, not a fault in the page.
  pg.on('console', m => { if (m.type() === 'error' && !HARNESS.test(m.text()) &&
    !(answers && /status of 403/.test(m.text()))) errs.push(m.text()); });
  await pg.route('**://challenges.cloudflare.com/**', r => r.abort());
  if (script === 'stub') {
    await pg.route('**://challenges.cloudflare.com/turnstile/v0/api.js*', r => r.fulfill({
      status: 200, contentType: 'application/javascript', body: TS_STUB }));
  }
  await pg.route('**/news-data/ledger/news/latest.json*', r => r.fulfill({
    status: 200, contentType: 'application/json', body: newsSeed,
    headers: { 'access-control-allow-origin': '*' } }));
  const sent = [];
  await pg.route('**/answer', async (route) => {
    sent.push(JSON.parse(route.request().postData()));
    const a = answers ? answers[Math.min(sent.length, answers.length) - 1] : 200;
    if (a === 403) {
      await route.fulfill({ status: 403, contentType: 'application/json',
        body: JSON.stringify({ error: 'finish the human check first' }) });
    } else {
      await route.fulfill({ status: 200, contentType: 'application/x-ndjson', body: ANSWER });
    }
  });
  await pg.addInitScript(`window.__tsPlan = ${plan};`);
  let cloudflare = 0;
  pg.on('request', q => { if (/challenges\.cloudflare\.com/.test(q.url())) cloudflare++; });
  await pg.goto('file://' + SITE + '/index.html');
  // NOTHING LEAVES UNTIL THE READER REACHES FOR THE BOX. The privacy page
  // promises that, so a visitor who only reads never meets Cloudflare.
  await pg.waitForTimeout(700);
  ok('a page that is only read does not start the check',
    cloudflare === 0 && !(await pg.evaluate(() => document.getElementById('hask').dataset.ts)),
    `${cloudflare} requests to Cloudflare`);
  // A pointer over the box is the first sign of a question, before any focus.
  await pg.dispatchEvent('#hask', 'pointerenter');
  await pg.waitForFunction(() => document.getElementById('hask').dataset.ts === '1', null, { timeout: 8000 });
  await pg.waitForTimeout(250);
  return { pg, sent };
}

// ---- a pass is earned while the reader is still reaching, and a starter asks in one press
{
  const { pg, sent } = await fresh(`function(o){ setTimeout(function(){ o.callback('pass-' + (++window.__n || (window.__n = 1))); }, 5); }`);
  ok('reaching for the box starts the check, before any focus', await pg.evaluate(() => window.__ts && window.__ts.renders === 1));
  const first = await pg.locator('.hasktry').first().textContent();
  await pg.locator('.hasktry').first().click();
  await pg.waitForSelector('.haskfrom', { timeout: 8000 });
  ok('a starter asks in one press', sent.length === 1 && sent[0].messages[0].content === first,
    JSON.stringify(sent.map(x => x.messages)));
  ok('and carries a real pass', sent.length === 1 && /^pass-/.test(sent[0].turnstile_token || ''),
    JSON.stringify(sent.map(x => x.turnstile_token)));
  ok('the answer landed', (await pg.locator('.haska').first().textContent()).includes('Two comment windows'));
  await pg.close();
}

// ---- Cloudflare wants one tap
{
  const { pg, sent } = await fresh(`function(o){ setTimeout(function(){ o['before-interactive-callback'](); }, 5); }`);
  ok('a tap it wants is not shown to a reader who has not asked',
    (await pg.locator('#haskcheck').isHidden()) &&
    await pg.evaluate(() => document.getElementById('hask').classList.contains('holdtap') &&
      document.getElementById('haskts').getBoundingClientRect().height === 0));
  await pg.fill('#haskq', 'what can i still comment on');
  await pg.click('#haskgo');
  await pg.waitForFunction(() => /One tap needed/.test(document.getElementById('haskout').textContent), null, { timeout: 8000 });
  ok('the reader is told one tap is needed', true);
  ok('the widget is brought out from hiding',
    await pg.evaluate(() => document.getElementById('hask').classList.contains('needtap') &&
      getComputedStyle(document.getElementById('haskts')).overflow === 'visible'));
  ok('with a plain line above it', await pg.locator('#haskcheck').isVisible());
  // Longer than the old 15 second cutoff and longer than the new 20 second
  // one. A person reading a checkbox is not a stalled check.
  await pg.waitForTimeout(21500);
  ok('nothing is sent while the tap is outstanding', sent.length === 0, `${sent.length} sent`);
  ok('and the wait does not give up on a person',
    (await pg.locator('.haskfail').count()) === 0 &&
    /One tap needed/.test(await pg.locator('#haskout').textContent()));
  await pg.evaluate(() => { window.__ts.opts['after-interactive-callback'](); window.__ts.opts.callback('tapped'); });
  await pg.waitForSelector('.haskfrom', { timeout: 8000 });
  ok('the tap sends the question', sent.length === 1 && sent[0].turnstile_token === 'tapped',
    JSON.stringify(sent.map(x => x.turnstile_token)));
  ok('and the widget is put away again', await pg.locator('#haskcheck').isHidden());
  ok('the answer follows the tap', (await pg.locator('.haska').first().textContent()).includes('Two comment windows'));
  await pg.close();
}

// ---- the check fails outright, the way it does in a browser Cloudflare rejects
{
  const { pg, sent } = await fresh(`function(o){ setTimeout(function(){
    if (window.__tsOK) o.callback('second-try'); else o['error-callback']('600010'); }, 5); }`);
  const q = 'who decides the eielson microreactor';
  await pg.fill('#haskq', q);
  await pg.click('#haskgo');
  await pg.waitForSelector('.haskfail', { timeout: 26000 });
  ok('a failed check posts NOTHING', sent.length === 0, `${sent.length} sent`);
  const said = await pg.locator('.haskfail').textContent();
  ok('the reader is told what happened', said.includes('did not finish in this browser'), said);
  ok('never in the worker\'s words', !/finish the human check first/.test(await pg.locator('#haskout').textContent()));
  ok('Cloudflare\'s code is on the page', (await pg.locator('.haskwhy').textContent()).includes('600010'));
  ok('the run was restarted twice before giving up',
    await pg.evaluate(() => window.__ts.resets) >= 2, `${await pg.evaluate(() => window.__ts.resets)} resets`);
  ok('the docket answers the same question with no check',
    (await pg.locator('.haskdocket').getAttribute('href')) === 'docket/?q=' + encodeURIComponent(q),
    await pg.locator('.haskdocket').getAttribute('href'));
  ok('the question is back in the field', (await pg.inputValue('#haskq')) === q);
  await pg.evaluate(() => { window.__tsOK = true; });
  await pg.click('.haskretry');
  await pg.waitForSelector('.haska p', { timeout: 8000 });
  ok('try again really tries again', sent.length === 1 && sent[0].turnstile_token === 'second-try' &&
    sent[0].messages.length === 1 && sent[0].messages[0].content === q, JSON.stringify(sent));
  ok('and the failure is cleared away', (await pg.locator('.haskfail').count()) === 0 &&
    (await pg.locator('.haskq').count()) === 1);
  await pg.close();
}

// ---- Cloudflare's script never arrives (a content blocker, a filtered network)
{
  const { pg, sent } = await fresh('null', { script: 'blocked' });
  await pg.fill('#haskq', 'what changed this week');
  const t0 = Date.now();
  await pg.click('#haskgo');
  await pg.waitForSelector('.haskfail', { timeout: 8000 });
  ok('a blocked check is reported at once', Date.now() - t0 < 4000, `${Date.now() - t0} ms`);
  ok('and named', (await pg.locator('.haskfail').getAttribute('data-why')) === 'blocked');
  ok('with nothing sent', sent.length === 0);
  await pg.close();
}

// ---- the worker refuses a pass once (stale or already used)
{
  const { pg, sent } = await fresh(`function(o){ setTimeout(function(){ window.__n = (window.__n || 0) + 1; o.callback('pass-' + window.__n); }, 5); }`,
    { answers: [403, 200] });
  await pg.fill('#haskq', 'what deadlines are coming up');
  await pg.click('#haskgo');
  await pg.waitForSelector('.haskfrom', { timeout: 8000 });
  ok('a refused pass is replaced and the question sent again', sent.length === 2 &&
    sent[0].turnstile_token !== sent[1].turnstile_token, JSON.stringify(sent.map(x => x.turnstile_token)));
  ok('the reader only ever sees the answer',
    (await pg.locator('.haska').first().textContent()).includes('Two comment windows') &&
    !/human check first/.test(await pg.locator('#haskout').textContent()));
  await pg.close();
}

// ---- the worker refuses twice
{
  const { pg, sent } = await fresh(`function(o){ setTimeout(function(){ window.__n = (window.__n || 0) + 1; o.callback('pass-' + window.__n); }, 5); }`,
    { answers: [403, 403] });
  await pg.fill('#haskq', 'what is already decided');
  await pg.click('#haskgo');
  await pg.waitForSelector('.haskfail', { timeout: 8000 });
  ok('two refusals stop there', sent.length === 2, `${sent.length} sent`);
  ok('and are named as the service\'s refusal, not the reader\'s',
    (await pg.locator('.haskfail').getAttribute('data-why')) === 'refused' &&
    (await pg.locator('.haskfail').textContent()).includes('turned the human check down'));
  await pg.close();
}

ok('nothing threw', errs.length === 0, errs.join(' | '));
console.log(`\n${fail ? fail + ' FAILED of ' : ''}${pass + fail} checks${fail ? '' : ' clean'}`);
await b.close();
process.exit(fail ? 1 : 0);
