// video-kit self-test: the pure half of the kit, in node with no browser.
//   node --experimental-strip-types --import ./video-kit/test/register.mjs video-kit/test/selftest.mjs
// Run by scripts/video_kit.py --self-test, which CI runs.
import fs from 'node:fs';
import {fileURLToPath} from 'node:url';
import path from 'node:path';

const here = path.dirname(fileURLToPath(import.meta.url));
const src = path.join(here, '..', 'src');
const core = await import(path.join(src, 'core.ts'));
const rig = await import(path.join(src, 'rig.ts'));
const {DEMO} = await import(path.join(src, 'demo.ts'));
const cast = JSON.parse(fs.readFileSync(path.join(src, 'cast.json'), 'utf8'));

const results = [];
const ok = (cond, msg) => results.push([!!cond, msg]);
const throws = (fn) => { try { fn(); return false; } catch { return true; } };
const clone = (x) => JSON.parse(JSON.stringify(x));

// ---------------------------------------------------------------- plan parsing
const nf = core.normalizePlan(DEMO.plan, DEMO.kit);
ok(nf.problems.length === 0, `the demo plan normalises clean (${nf.problems.join('; ')})`);
ok(nf.shots.length === 2 && nf.shots[0].from === 0 && nf.shots[1].from === 45 && nf.totalFrames === 90, 'shots become frame ranges that tile the film');
ok(nf.shots[1].angle === 'reverse' && nf.shots[1].move === 'hold', 'camera.angle and camera.move carry through');
{
  const p = clone(DEMO.plan);
  p.beats[0].lines[0].shots[1].start_s = 1.6;
  ok(core.normalizePlan(p, DEMO.kit).problems.some((x) => /between/.test(x)), 'a hole between two shots is a problem');
  const q = clone(DEMO.plan);
  q.beats[0].lines[0].shots[0].action.peak_s = 2.2;
  ok(core.normalizePlan(q, DEMO.kit).problems.some((x) => /outside/.test(x)), 'an action peak outside its own shot is a problem');
  const r = clone(DEMO.plan);
  r.beats[0].lines[0].shots[0].start_s = 0.2; r.beats[0].lines[0].shots[0].duration_s = 1.3;
  ok(core.normalizePlan(r, DEMO.kit).problems.some((x) => /not 0/.test(x)), 'a first shot that misses frame 0 is a problem (H1)');
}

// ---------------------------------------------------------------- timing math
const T = DEMO.timing;
ok(core.wordTime(T, 'l1', 'marked') === 1.9 && core.wordTime(T, 'l1', 'rows') === 0.6, 'a word resolves to its aligned second, punctuation ignored');
ok(core.resolveAt({line: 'l1', word: 'marked'}, T) === 57 && core.resolveAt({s: 1, offset_s: 0.5}, T) === 45, 'an At resolves to a film frame');
ok(throws(() => core.resolveAt({line: 'l1', word: 'never'}, T)), 'an event keyed to a word the voice never says throws');
ok(core.wordTime({lines: [{line_id: 'x', words: [{w: 'One', s: 1}, {w: 'of', s: 2}, {w: 'one', s: 3}]}]}, 'x', 'one', 2) === 3, 'a repeated word resolves by occurrence');
ok(core.timerProblems({scenes: {a: {events: [{prop: 'n', act: 'x', at: {s: 1}, at_fraction: 0.5}]}}}).length === 1 && core.timerProblems(DEMO.kit).length === 0,
   'a binding keyed to a fraction of a shot is refused, the demo has none');

// ---------------------------------------------------------------- visemes
ok(core.holdVisemes('XXBXXCCDDA') === 'XXXXXCCDDA', 'a one frame mouth shape takes its neighbour, a closed A stays');
const vis = {fps: 30, start_frame: 10, track: 'XXCCDDAAXX'};
ok(core.visemeAt(vis, 12, 0) === 'C' && core.visemeAt(vis, 13, 1) === 'D' && core.visemeAt(vis, 5, 1) === 'X' && core.visemeAt(vis, 99, 1) === 'X',
   'the mouth leads the voice by a frame and rests outside the track');
ok(core.VISEMES.length === 9 && core.VISEMES.every((v) => v in core.VISEME_OPEN), 'every Rhubarb shape has an openness');

// ---------------------------------------------------------------- captions
const cards = core.captionCards([{line_id: 'l', start_s: 0, end_s: 4, words: 'Subject nine reads data analytics, artificial intelligence and emerging technologies.'.split(' ').map((w, i) => ({w, s: i * 0.4, e: i * 0.4 + 0.35}))}]);
ok(cards.every((c) => c.text.length <= 34) && cards.map((c) => c.text).join(' ').split(' ').length === 10, 'caption cards keep every word and stay under 34 characters');
const cards20 = core.captionCards([{line_id: 'l', start_s: 0, end_s: 4, words: 'Seven hundred thirty eight drives of pollock boat camera video from 2025.'.split(' ').map((w, i) => ({w, s: i * 0.4, e: i * 0.4 + 0.35}))}], 20);
ok(cards20.every((c) => c.text.length <= 20) && cards20.map((c) => c.text).join(' ').split(' ').length === 12, 'film captions run at most 20 characters a card (T2) and keep every word');
ok(cards.every((c) => !/ (and|of|the|nine)$/.test(c.text)), 'no caption card ends on a word that points forward');

// ---------------------------------------------------------------- gestures, IK, the rig
const [a0] = core.gestureWeights(-20, 30);
const [, p0] = core.gestureWeights(0, 30);
const [, p1] = core.gestureWeights(3, 30);
const [, p12] = core.gestureWeights(16, 30);
const [, pr] = core.gestureWeights(60, 30);
ok(a0 === 0 && p0 > 0.95 && p1 > 1.0 && Math.abs(p12 - 1) < 0.05 && pr === 0, 'a gesture lands on its peak frame, overshoots, settles, holds and releases');
const [aw] = core.gestureWeights(-7, 30);
ok(aw > 0.5, 'anticipation is up before the strike (C5)');
ok(core.gestureWeights(0, 30, 4)[1] < core.gestureWeights(0, 30, 0)[1], 'a child joint trails its parent (overlap)');
const ik = core.armIK(0, 158, 84, 74, -1);
const ik2 = core.armIK(158, 0, 84, 74, -1);
ok(Math.abs(ik.sh) < 8 && ik2.sh > 75 && ik2.sh < 95, 'two-bone IK aims the arm down and out');
const reach = (r) => {
  const a1 = r.sh * Math.PI / 180, a2 = (r.sh + r.el) * Math.PI / 180;
  return [Math.sin(a1) * 84 + Math.sin(a2) * 74, Math.cos(a1) * 84 + Math.cos(a2) * 74];
};
const [rx, ry] = reach(core.armIK(90, 80, 84, 74, -1));
ok(Math.hypot(rx - 90, ry - 80) < 1.5, `IK puts the wrist on a reachable target (${rx.toFixed(1)}, ${ry.toFixed(1)})`);
ok(rig.castProblems(cast).length === 0, `the cast table is complete (${rig.castProblems(cast).join('; ')})`);
for (const name of Object.keys(cast.skeletons)) {
  const sk = rig.resolveSkeleton(cast, name);
  ok(cast.required_parts.every((p) => sk.parts[p]), `skeleton ${name} has every rig part`);
}
ok(rig.resolveSkeleton(cast, 'tall').parts.shin_n.pivot[1] > rig.resolveSkeleton(cast, 'adult').parts.shin_n.pivot[1], 'a scaled limb moves the joint hung off its end');
{
  const bad = clone(cast);
  delete bad.skeletons.adult.parts.lid_l;
  bad.cast.reader.card.poses.flail = 'x';
  const got = rig.castProblems(bad);
  ok(got.some((x) => /lid_l/.test(x)) && got.some((x) => /flail/.test(x)), 'a missing part and a pose that is not a gesture are caught');
}
// an actor pointing on a word reaches toward the target, idles before it and blinks on its own clock
{
  const sk = rig.resolveSkeleton(cast, 'adult');
  const ev = [{actor: 'r', gesture: 'point', at: {s: 1}, peak: 30, target: 'prop:n.row1'}];
  const gs = rig.actorGestures('r', ev, 300);
  const ctx = {skeleton: sk, film: DEMO, gestures: gs, target: () => [700, 980]};
  const a = {id: 'r', cast: 'reader', x: 300, y: 1560, scale: 1.5, speaks: false};
  const before = rig.actorState(a, 5, ctx), at = rig.actorState(a, 34, ctx);
  ok(before.ch.near.sh < 20 && at.ch.near.sh > 60 && at.ch.near.hand === 'point', 'the arm swings up to the target on the word and the hand shapes to a point');
  const blinks = new Set(Array.from({length: 300}, (_, f) => rig.actorState(a, f, ctx).ch.lid > 0.5 ? Math.floor(f / 10) : -1));
  ok(blinks.size > 2, 'the eyes blink while the actor holds (C9)');
  const breath = Array.from({length: 150}, (_, f) => rig.actorState(a, f, ctx).ch.breath);
  ok(Math.max(...breath) - Math.min(...breath) > 0.8, 'the body breathes');
  const talk = rig.actorState({...a, speaks: true}, 12, {...ctx, film: {...DEMO, visemes: {fps: 30, start_frame: 0, track: 'XXXXXXXXXXXXDDDD'}}});
  ok(talk.viseme === 'D' && talk.speaking, 'the speaking actor takes the voice\'s mouth shape');
}
for (const id of Object.keys(cast.cast)) {
  for (const g of Object.keys(cast.cast[id].card.poses)) ok(g in core.GESTURES, `${id}'s pose "${g}" is a gesture the rig has`);
}
ok(core.gestureForVerb('points at the row') === 'point' && core.gestureForVerb('shrugs') === 'shrug' && core.gestureForVerb('reads aloud') === 'look',
   'plan verbs map to gestures');

// ---------------------------------------------------------------- camera
const base = [540, 960];
const c0 = {...core.CAM0};
const c1 = {...core.CAM0, dolly: 0.3};
const shift = (c, z) => core.toScreen(c, z, base, [900, 960])[0] - 540;
ok(shift(c1, 1.3) / shift(c0, 1.3) > shift(c1, 0.3) / shift(c0, 0.3) + 0.1, 'a dolly separates the layers: near ones grow faster than far ones (parallax)');
const framed = core.frameOn([700, 1000], 1, 'close', base);
const sp = core.toScreen(framed, 1, base, [700, 1000]);
ok(Math.abs(sp[0] - 540) < 0.5, 'frameOn puts the subject on the frame\'s centre line');
ok(core.framingOf('close').zoom > core.framingOf('medium').zoom && core.framingOf('medium').zoom > core.framingOf('wide').zoom, 'close is tighter than medium, medium than wide');
for (const m of ['push in', 'pull out', 'truck left', 'crane up', 'crane down', 'pan right', 'tilt up', 'arc', 'rack focus']) {
  const [s0, s1] = core.moveEnds(m, framed);
  ok(JSON.stringify(s0) !== JSON.stringify(s1), `the camera move "${m}" travels`);
}
ok(core.blurFor({...framed, focus: 1, aperture: 1}, 0.3) > core.blurFor({...framed, focus: 1, aperture: 1}, 0.9), 'focus blur grows with distance from the focal depth');
ok(core.moveProgress(10, 10, 60, 40, 'push in') === 0 && core.moveProgress(44, 10, 60, 40, 'push in') === 1, 'a move starts on its shot\'s first frame and lands on the peak');
ok(core.snapCutOnAction(100, [99]) === 97 && core.snapCutOnAction(100, [130]) === 100, 'a cut on action snaps to a gesture\'s fastest frame within 4 frames, no further');
const w = core.whip(50, 50);
ok(w.blur > 30 && core.whip(40, 50).blur === 0, 'a whip smears only across its cut');

// ---------------------------------------------------------------- the no-slideshow guard
{
  const peaks = {office: core.scenePeaks(DEMO.kit.scenes.office, [], DEMO.timing)};
  const cuts = core.cutFrames(nf, peaks);
  ok(core.idleShots(nf, peaks, cuts).length === 0, 'every demo shot has something acting inside it');
  const still = clone(DEMO.kit);
  still.scenes.office.events = still.scenes.office.events.filter((e) => !(e.at.word === 'marked'));
  const p2 = {office: core.scenePeaks(still.scenes.office, [], DEMO.timing)};
  ok(core.idleShots(nf, p2, core.cutFrames(nf, p2)).some((x) => /d2/.test(x) && /slideshow/.test(x)),
     'a shot whose only motion would be the camera is refused as a slideshow');
  ok(cuts[1] >= 45 - 4 && cuts[1] <= 45 + 4, 'the demo\'s cut on action moves by at most 4 frames');
}

const bad = results.filter(([g]) => !g);
for (const [g, m] of results) console.log((g ? 'ok   ' : 'FAIL ') + m);
console.log(`video-kit selftest.mjs: ${results.length - bad.length}/${results.length} passed`);
process.exit(bad.length ? 1 : 0);
