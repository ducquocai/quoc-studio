#!/usr/bin/env node
// Finds UI flicker on a web page with no video and no model tokens.
//
//   node flicker.mjs --url http://localhost:3000/pricing \
//     --step "click:a[href='/#privacy']" --step "wait:800" [--out ./flicker] [--viewport 1440x900]
//
// Steps: click:<selector>, hover:<selector>, goto:<url>, wait:<ms>, scroll:<y>,
// scrollslow:<y> (in small steps), press:<key> (press:Tab walks focus).
// The page load and every step is one transition. Chrome's screencast sends a
// timestamped frame only when the screen changes, so a flash that lasts one
// frame is seen. Frames are compared in code, and only a failing transition
// writes one contact sheet to look at. Exit codes: 0 pass, 1 flicker found,
// 2 usage or runtime error (bad flag, unknown step, no browser, step failed).
import { createRequire } from "node:module";
import { mkdirSync } from "node:fs";
import { join } from "node:path";
import { parseArgs } from "node:util";

const fail = (message) => { console.error(`error: ${message}`); process.exit(2); };
process.on("uncaughtException", (error) => fail(String(error.message ?? error).split("\n")[0]));
process.on("unhandledRejection", (error) => fail(String(error?.message ?? error).split("\n")[0]));

const require = createRequire(join(process.cwd(), "package.json"));
const first = (names) => {
  for (const name of names) {
    try { return require(name); } catch { /* try the next one */ }
  }
  // A monorepo can keep Playwright inside a helper package, not in the project folder.
  try {
    const helper = require.resolve("@app/test-browser/package.json");
    for (const name of names) {
      try { return createRequire(helper)(name); } catch { /* try the next one */ }
    }
  } catch { /* no helper package */ }
  throw new Error(`Install one of: ${names.join(", ")} (run this from the project folder)`);
};
const sharp = first(["sharp"]);
const playwright = first(["playwright-core", "playwright", "@playwright/test"]);

const { values } = parseArgs({
  options: {
    url: { type: "string" },
    step: { type: "string", multiple: true, default: [] },
    out: { type: "string", default: "flicker" },
    viewport: { type: "string", default: "1440x900" },
    // A frame shown for less than this and then replaced counts as a flash.
    short: { type: "string", default: "200" },
    // Print every frame: time, and how much of the screen changed since the one before.
    timeline: { type: "boolean", default: false },
    // Save every frame of every transition as a file, to look at a time the timeline points to.
    keep: { type: "boolean", default: false },
    // Hide an element that loops on purpose (a looping demo, a carousel) so it is not read as flicker.
    ignore: { type: "string", multiple: true, default: [] },
    // Keep recording this long after the screen is still, to catch a button or banner that appears late.
    watch: { type: "string", default: "2500" },
    // What a late change counts as: fail (default), note (printed, exit code stays 0), off.
    late: { type: "string", default: "fail" },
    // Run the page in this color scheme (light or dark). Run twice to cover both.
    scheme: { type: "string", default: "light" },
    // Slow network (1.6 Mbps, 150 ms) and a CPU four times slower, like a mid phone.
    slow: { type: "boolean", default: false },
  },
});
if (!values.url) throw new Error("Pass --url <page to load first>");
const count = (flag, value) => {
  if (!/^\d+$/.test(value)) fail(`--${flag} takes a whole number of milliseconds, got "${value}"`);
  return Number(value);
};
if (!/^[1-9]\d*x[1-9]\d*$/.test(values.viewport)) fail(`--viewport takes <width>x<height>, such as 1440x900, got "${values.viewport}"`);
const [width, height] = values.viewport.split("x").map(Number);
const SHORT_MS = count("short", values.short);
const CHANGE = 0.006; // mean pixel difference (0 to 1) that counts as a visible change
const SHIFT = 0.01; // layout shift score that counts as a jump
const WATCH_MS = count("watch", values.watch);
const QUIET_MS = 500; // a change after the screen was still this long is a late change
if (!["fail", "note", "off"].includes(values.late)) throw new Error("--late takes fail, note or off");
if (!["light", "dark"].includes(values.scheme)) throw new Error("--scheme takes light or dark");
if (values.ignore.some((selector) => /[{}]/.test(selector))) fail("--ignore selectors cannot contain { or }");

// Check every step before the browser starts, so a typo does not cost a page load.
const STEP_KINDS = {
  click: "selector", hover: "selector", goto: "url", press: "key",
  wait: "ms", scroll: "y", scrollslow: "y",
};
for (const step of values.step) {
  const [kind, ...rest] = step.split(":");
  const argument = rest.join(":");
  if (!STEP_KINDS[kind]) fail(`unknown step "${step}" (steps: ${Object.keys(STEP_KINDS).join(", ")})`);
  if (!argument) fail(`step "${step}" needs a ${STEP_KINDS[kind]} after the colon`);
  if (["ms", "y"].includes(STEP_KINDS[kind]) && !/^\d+$/.test(argument)) fail(`step "${step}" needs a whole number after the colon`);
}
mkdirSync(values.out, { recursive: true });

// Any Chromium-based browser works: the screencast is a Chrome DevTools feature, not a Brave one.
// Order: the path in CHROMIUM_EXECUTABLE_PATH, then Chrome, Edge, then the browser Playwright installs.
const executablePath = process.env.CHROMIUM_EXECUTABLE_PATH;
const launchers = executablePath
  ? [{ executablePath }]
  : [{ channel: "chrome" }, { channel: "msedge" }, {}];
let browser;
const failures = [];
for (const options of launchers) {
  try {
    browser = await playwright.chromium.launch(options);
    break;
  } catch (error) {
    failures.push(`${JSON.stringify(options)}: ${String(error.message).split("\n")[0]}`);
  }
}
if (!browser) {
  fail(`No Chromium browser could start.\n  ${failures.join("\n  ")}\nInstall Chrome or Edge, or run "npx playwright install chromium", or set CHROMIUM_EXECUTABLE_PATH to a Chromium-based browser (Brave works). Safari and Firefox have no screencast.`);
}
const page = await browser.newPage({ viewport: { width, height }, deviceScaleFactor: 1, colorScheme: values.scheme });
await page.addInitScript(() => {
  window.__shifts = [];
  window.__fonts = [];
  // A font that finishes loading after the first paint swaps the text that is already on screen.
  document.fonts?.addEventListener("loadingdone", (event) => {
    const painted = performance.getEntriesByName("first-contentful-paint")[0];
    if (!painted || !event.fontfaces.length) return;
    const at = performance.now();
    if (at > painted.startTime + 50) window.__fonts.push({ at: Math.round(at), families: [...new Set(event.fontfaces.map((face) => face.family.replaceAll('"', "")))] });
  });
  new PerformanceObserver((list) => {
    for (const entry of list.getEntries()) {
      if (entry.hadRecentInput) continue;
      const describe = (node) => node?.nodeType === 1
        ? `${node.tagName.toLowerCase()}${node.id ? "#" + node.id : ""}${node.classList[0] ? "." + node.classList[0] : ""}`
        : "text";
      window.__shifts.push({ value: entry.value, nodes: entry.sources.map((source) => describe(source.node)) });
    }
  }).observe({ type: "layout-shift", buffered: true });
});

if (values.ignore.length) {
  await page.addInitScript((selectors) => {
    // Added at document start, so the element is never painted. Before <html> exists, wait for it.
    const add = () => {
      const style = document.createElement("style");
      style.textContent = `${selectors.join(",")}{visibility:hidden !important}`;
      document.documentElement.append(style);
    };
    if (document.documentElement) add();
    else new MutationObserver((_, observer) => { if (document.documentElement) { observer.disconnect(); add(); } }).observe(document, { childList: true });
  }, values.ignore);
}
const cdp = await page.context().newCDPSession(page);
const frames = [];
cdp.on("Page.screencastFrame", ({ data, metadata, sessionId }) => {
  frames.push({ at: metadata.timestamp * 1000, data });
  cdp.send("Page.screencastFrameAck", { sessionId }).catch(() => {});
});
if (values.slow) {
  await cdp.send("Network.enable");
  await cdp.send("Network.emulateNetworkConditions", { offline: false, latency: 150, downloadThroughput: (1.6 * 1024 * 1024) / 8, uploadThroughput: (750 * 1024) / 8 });
  await cdp.send("Emulation.setCPUThrottlingRate", { rate: 4 });
}
await cdp.send("Page.startScreencast", { format: "jpeg", quality: 60, maxWidth: 800, maxHeight: 600, everyNthFrame: 1 });

const sleep = (ms) => new Promise((done) => setTimeout(done, ms));

/** Waits until the screen has been still for 600 ms (at most 5 s). */
async function settle() {
  const deadline = Date.now() + 5000;
  let count = -1;
  let since = Date.now();
  while (Date.now() < deadline) {
    if (frames.length !== count) { count = frames.length; since = Date.now(); }
    if (Date.now() - since > 600) return;
    await sleep(100);
  }
}

async function look(frame) {
  const raw = Buffer.from(frame.data, "base64");
  const { data, info } = await sharp(raw).resize(320, 200, { fit: "fill" }).greyscale().raw().toBuffer({ resolveWithObject: true });
  const mean = data.reduce((sum, value) => sum + value, 0) / data.length;
  const spread = Math.sqrt(data.reduce((sum, value) => sum + (value - mean) ** 2, 0) / data.length);
  return { ...frame, raw, pixels: data, uniform: spread < 3, bright: mean / 255, size: info };
}

const gap = (a, b) => a.pixels.reduce((sum, value, index) => sum + Math.abs(value - b.pixels[index]), 0) / a.pixels.length / 255;

const COLS = 64;
const ROWS = 40;
const BLOCK_CHANGE = 0.02;

/** The pixels of one 5x5 block of the 320x200 picture, as a small vector for comparing. */
function blockPixels(frame, col, row) {
  const out = [];
  for (let y = 0; y < 5; y++) for (let x = 0; x < 5; x++) out.push(frame.pixels[(row * 5 + y) * 320 + col * 5 + x]);
  return out;
}
const blockGap = (a, b) => a.reduce((sum, value, index) => sum + Math.abs(value - b[index]), 0) / a.length / 255;

/**
 * Finds parts of the screen that return to an earlier look after changing
 * (A, then B, then A again): a button that appears, disappears and appears,
 * or a banner that goes away and comes back. A part that only changes once, or
 * changes in a quick run of small steps (an animation), is fine.
 */
function findReturns(seen) {
  const found = [];
  // Empty space coming back is not flicker; a button, text or banner coming back is.
  const hasContent = (pixels) => {
    const mean = pixels.reduce((sum, value) => sum + value, 0) / pixels.length;
    return Math.sqrt(pixels.reduce((sum, value) => sum + (value - mean) ** 2, 0) / pixels.length) > 6;
  };
  for (let row = 0; row < ROWS; row++) {
    for (let col = 0; col < COLS; col++) {
      const states = [{ at: seen[0].at, pixels: blockPixels(seen[0], col, row) }];
      // A change that is followed within 150 ms by more change is one change (an animation): only its last picture counts.
      // Two quick changes (on, then off) are a flash, not an animation: both pictures count.
      let pending = null;
      let chain = [];
      const confirm = () => {
        const kept = chain.length >= 3 ? [pending] : chain;
        for (const picture of kept) if (blockGap(states.at(-1).pixels, picture.pixels) > BLOCK_CHANGE) states.push(picture);
        pending = null;
        chain = [];
      };
      for (let index = 1; index < seen.length; index++) {
        const pixels = blockPixels(seen[index], col, row);
        if (pending && seen[index].at - pending.at > 150) confirm();
        const reference = pending ? pending.pixels : states.at(-1).pixels;
        if (blockGap(reference, pixels) > BLOCK_CHANGE) {
          pending = { at: seen[index].at, pixels };
          chain.push(pending);
        }
      }
      confirm();
      for (let k = 2; k < states.length; k++) {
        const back = blockGap(states[k].pixels, states[k - 2].pixels) < BLOCK_CHANGE / 2;
        const flash = hasContent(states[k - 1].pixels) && states[k].at - states[k - 1].at < SHORT_MS;
        if (back && (hasContent(states[k].pixels) || flash)) {
          found.push({ col, row, from: states[k - 1].at, back: states[k].at });
          break;
        }
      }
    }
  }
  return found;
}

/**
 * Finds something that appears or changes after the screen had been still for
 * a while: a button that shows up 1.5 s after load, a banner after a fetch, a
 * label that swaps once the session is known. A change within a second of the
 * action is its answer, not a late change.
 */
function findLate(seen, answerFrom) {
  const found = [];
  // When each block of the screen last changed. Other motion on the page does not hide a late change.
  const last = Array.from({ length: ROWS * COLS }, () => seen[0].at);
  for (let index = 1; index < seen.length; index++) {
    const here = [];
    for (let row = 0; row < ROWS; row++) {
      for (let col = 0; col < COLS; col++) {
        const key = row * COLS + col;
        if (blockGap(blockPixels(seen[index - 1], col, row), blockPixels(seen[index], col, row)) <= BLOCK_CHANGE) continue;
        // Whatever changes within a second of the action is its answer (a focus ring, a spinner, the result), not a pop-in.
        const answer = seen[index].at - answerFrom < 1000;
        if (!answer && seen[index].at - last[key] >= QUIET_MS) here.push({ col, row, from: seen[index].at, back: seen[index].at, quiet: seen[index].at - last[key] });
        last[key] = seen[index].at;
      }
    }
    // A change over most of the screen is a page change (it shows as a blank frame or a flash if it is a problem), not a pop-in.
    for (const region of regions(here).filter((area) => area.w < 60 || area.h < 50)) found.push({ ...region, index, quiet: Math.max(...region.indexes.map((block) => block.quiet)) });
  }
  return found;
}

/** Joins touching blocks into regions and describes each one by its place on the screen. */
function regions(found) {
  const left = [...found];
  const out = [];
  while (left.length) {
    const group = [left.pop()];
    for (let grew = true; grew;) {
      grew = false;
      for (let index = left.length - 1; index >= 0; index--) {
        const near = group.some((item) => Math.abs(item.col - left[index].col) <= 1 && Math.abs(item.row - left[index].row) <= 1);
        if (near) { group.push(left.splice(index, 1)[0]); grew = true; }
      }
    }
    const cols = group.map((item) => item.col);
    const rows = group.map((item) => item.row);
    out.push({
      x: Math.round((Math.min(...cols) / COLS) * 100), y: Math.round((Math.min(...rows) / ROWS) * 100),
      w: Math.round(((Math.max(...cols) - Math.min(...cols) + 1) / COLS) * 100),
      h: Math.round(((Math.max(...rows) - Math.min(...rows) + 1) / ROWS) * 100),
      from: Math.min(...group.map((item) => item.from)), back: Math.max(...group.map((item) => item.back)),
      indexes: group,
    });
  }
  return out;
}

/** A note to add when a flagged region sits on an iframe, video or canvas: those often move on purpose. */
function mediaHint(region, media) {
  const hit = media.find((item) => region.x < item.x + item.w && region.x + region.w > item.x && region.y < item.y + item.h && region.y + region.h > item.y);
  return hit ? ` [on a ${hit.tag}; if it moves on purpose, add --ignore "${hit.tag}"]` : "";
}

async function analyse(name, slice, shifts, actionAt, extra = { fonts: [], media: [], isLoad: false, answerFrom: actionAt }) {
  const seen = await Promise.all(slice.map(look));
  if (seen.length < 2) return { name, frames: seen.length, flags: [], sheet: "" };
  // Times count from the first frame after the action, not from the picture before it.
  const origin = seen[1].at;
  const flags = [];
  if (values.keep) {
    for (let index = 0; index < seen.length; index++) {
      await sharp(seen[index].raw).toFile(join(values.out, `${name.replace(/\W+/g, "-")}-${String(index).padStart(3, "0")}.jpg`));
    }
  }
  if (values.timeline) {
    console.log(`-- ${name}`);
    for (let index = 0; index < seen.length; index++) {
      const change = index ? gap(seen[index - 1], seen[index]) : 0;
      console.log(`   #${index} +${Math.round(seen[index].at - seen[0].at)}ms change ${(change * 100).toFixed(1)}%${seen[index].uniform ? " uniform" : ""}`);
    }
  }
  const dwell = (index) => (index < seen.length - 1 ? seen[index + 1].at - seen[index].at : Infinity);
  let run = [];
  const closeRun = () => {
    // Three or more quick small steps in a row are an animation, not a flash.
    if (run.length && run.length < 3) for (const item of run) flags.push(item);
    run = [];
  };
  for (let index = 1; index < seen.length - 1; index++) {
    const before = gap(seen[index - 1], seen[index]);
    const after = gap(seen[index], seen[index + 1]);
    const short = dwell(index) < SHORT_MS && before > CHANGE && after > CHANGE;
    if (!short) { closeRun(); continue; }
    const there = gap(seen[index - 1], seen[index + 1]) < before / 2;
    const kind = seen[index].uniform && !seen[index - 1].uniform ? "blank frame"
      : there ? "flash (A, B, back to A)" : "short state (replaced after <" + SHORT_MS + " ms)";
    const item = { index, kind, ms: Math.round(dwell(index)), after: Math.round(seen[index].at - origin) };
    if (before < 0.08 && after < 0.08 && kind.startsWith("short")) run.push(item);
    else { closeRun(); flags.push(item); }
  }
  closeRun();
  for (const region of regions(findReturns(seen))) {
    // The moment the part changed back, and the one before it, are the frames to look at.
    const after = seen.findIndex((frame) => frame.at >= region.back);
    flags.push({
      index: Math.max(1, after - 1),
      kind: `part of the screen changes and comes back (x ${region.x}%, y ${region.y}%, ${region.w}% by ${region.h}%)${mediaHint(region, extra.media)}`,
      ms: Math.round(region.back - region.from), after: Math.round(region.from - origin),
    });
  }
  const notes = [];
  if (values.late !== "off") {
    // The same place changing again and again is one finding with a count.
    const places = new Map();
    for (const region of findLate(seen, extra.answerFrom)) {
      const key = `${region.x},${region.y},${region.w},${region.h}`;
      if (places.has(key)) places.get(key).times += 1;
      else places.set(key, { region, times: 1 });
    }
    for (const { region, times } of places.values()) {
      const item = {
        index: region.index,
        kind: `late change: this part had not moved for ${(region.quiet / 1000).toFixed(1)} s, then changed (x ${region.x}%, y ${region.y}%, ${region.w}% by ${region.h}%)${times > 1 ? `, ${times} times` : ""}${mediaHint(region, extra.media)}`,
        after: Math.round(seen[region.index].at - actionAt),
      };
      (values.late === "fail" ? flags : notes).push(item);
    }
  }
  const lonely = [];
  for (const font of extra.fonts) lonely.push({ kind: `font swap after the first paint (${font.families.join(", ")}) at page time ${font.at} ms` });
  const lastShown = [...seen].reverse().find((frame) => !frame.uniform);
  if (extra.isLoad && seen[0].uniform && lastShown && Math.abs(seen[0].bright - lastShown.bright) > 0.3) {
    flags.push({ index: 1, kind: `first frame is a blank ${seen[0].bright > 0.5 ? "light" : "dark"} page, the page is ${lastShown.bright > 0.5 ? "light" : "dark"} (theme flash)`, after: 0 });
  }
  const score = shifts.reduce((sum, shift) => sum + shift.value, 0);
  const shiftFlag = score >= SHIFT
    ? { kind: `layout shift ${score.toFixed(3)} in ${[...new Set(shifts.flatMap((shift) => shift.nodes))].slice(0, 4).join(", ")}` }
    : null;
  let sheet = "";
  const cellHeight = Math.round((320 * height) / width);
  if (flags.length) {
    const picks = [...new Set(flags.flatMap(({ index }) => [index - 1, index, index + 1]))].filter((index) => index >= 0 && index < seen.length).slice(0, 6);
    const cells = await Promise.all(picks.map(async (index, position) => {
      const label = `<svg width="320" height="22"><rect width="320" height="22" fill="#000"/><text x="6" y="16" font-size="13" fill="#fff" font-family="monospace">#${index} ${Math.round(seen[index].at - origin) >= 0 ? "+" : ""}${Math.round(seen[index].at - origin)}ms</text></svg>`;
      const image = await sharp(seen[index].raw).resize(320, cellHeight, { fit: "fill" }).composite([{ input: Buffer.from(label), top: 0, left: 0 }]).png().toBuffer();
      return { input: image, left: position * 324, top: 0 };
    }));
    sheet = join(values.out, `${name.replace(/\W+/g, "-")}.png`);
    await sharp({ create: { width: picks.length * 324, height: cellHeight, channels: 3, background: "#888" } }).composite(cells).png().toFile(sheet);
  }
  return { name, frames: seen.length, flags: [...flags, ...lonely, ...(shiftFlag ? [shiftFlag] : [])], notes, sheet };
}

async function transition(name, action, isLoad = false) {
  const start = Math.max(0, frames.length - 1);
  await page.evaluate(() => { window.__shifts = []; window.__fonts = []; }).catch(() => {});
  const actionAt = Date.now();
  await action();
  // A slow click (the browser waits for the element) must not push its own answer past the one-second window.
  const answerFrom = isLoad ? actionAt : Date.now();
  await settle();
  // Keep looking after the screen is still, so a late pop-in lands inside this transition.
  if (WATCH_MS > 0) { await sleep(WATCH_MS); await settle(); }
  const shifts = await page.evaluate(() => window.__shifts ?? []).catch(() => []);
  const fonts = await page.evaluate(() => window.__fonts ?? []).catch(() => []);
  const media = await page.evaluate(() => [...document.querySelectorAll("iframe, video, canvas")].map((node) => {
    const box = node.getBoundingClientRect();
    return { tag: node.tagName.toLowerCase(), x: (box.x / innerWidth) * 100, y: (box.y / innerHeight) * 100, w: (box.width / innerWidth) * 100, h: (box.height / innerHeight) * 100 };
  })).catch(() => []);
  return analyse(name, frames.slice(start), shifts, actionAt, { fonts, media, isLoad, answerFrom });
}

const results = [await transition(`load ${values.url}`, () => page.goto(values.url, { waitUntil: "load" }), true)];
for (const step of values.step) {
  const [kind, ...rest] = step.split(":");
  const argument = rest.join(":");
  const actions = {
    click: () => page.locator(argument).first().click(),
    hover: () => page.locator(argument).first().hover(),
    goto: () => page.goto(argument, { waitUntil: "load" }),
    wait: () => sleep(Number(argument)),
    scroll: () => page.evaluate((y) => window.scrollTo(0, y), Number(argument)),
    // Scrolls like a finger or a wheel: 80 px every 40 ms, so scroll-linked effects run.
    scrollslow: async () => {
      const target = Number(argument);
      for (let y = await page.evaluate(() => scrollY); y !== target; ) {
        y = y < target ? Math.min(target, y + 80) : Math.max(target, y - 80);
        await page.evaluate((to) => window.scrollTo(0, to), y);
        await sleep(40);
      }
    },
    press: () => page.keyboard.press(argument),
  };
  results.push(await transition(step, actions[kind], kind === "goto"));
}
await cdp.send("Page.stopScreencast").catch(() => {});
await browser.close();

let failed = false;
for (const result of results) {
  const verdict = result.flags.length ? "FAIL" : "pass";
  if (result.flags.length) failed = true;
  console.log(`${verdict}  ${result.name}  (${result.frames} frames)`);
  for (const flag of result.flags) console.log(`      ${flag.kind}${flag.after !== undefined ? ` at +${flag.after} ms${flag.ms !== undefined ? `, shown ${flag.ms} ms` : ""}` : ""}`);
  for (const note of result.notes ?? []) console.log(`      note: ${note.kind} at +${note.after} ms`);
  if (result.sheet) console.log(`      look at: ${result.sheet}`);
}
process.exit(failed ? 1 : 0);
