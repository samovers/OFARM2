// Focused regressions for restoring and correcting previously saved fictional drafts.
const assert = require('node:assert/strict');
const { randomUUID } = require('node:crypto');
const template = require('./fixtures/amount-rules/original.json');
const selection = require('./verifier-selection.json');

async function records(base) {
  const catalog = await (await fetch(base + '/api/catalog')).json();
  return Promise.all(['0.30', '5'].map(async value => {
    const capture = { ...template, format: 'spray-draft.v5', draftId: randomUUID(),
      catalogSha256: catalog.sha256, exampleEvidenceSetId: 'example-evidence:orchard-notes:r1',
      dose: { ...template.dose, value } };
    const response = await fetch(base + '/api/drafts', { method: 'POST',
      headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(capture) });
    assert.equal(response.status, 200);
    const saved = await response.json();
    assert.equal(saved.verification.findings.length, 49);
    return saved;
  }));
}

async function restore(page, base, reports) {
  await page.goto(base);
  await page.waitForFunction(() => !document.getElementById('product').disabled);
  await page.evaluate(async reports => {
    const db = await new Promise(resolve => {
      const open = indexedDB.open('ofarm-spray-draft-rehearsal-v1');
      open.onsuccess = () => resolve(open.result);
    });
    try {
      await new Promise((resolve, reject) => {
        const tx = db.transaction('outbox', 'readwrite');
        for (const response of reports) tx.objectStore('outbox').put({ id: response.capture.draftId,
          raw: response.originalText, sha256: response.originalSha256, response, error: null });
        tx.oncomplete = resolve; tx.onabort = () => reject(tx.error);
      });
    } finally { db.close(); }
  }, reports);
  await page.reload();
  await page.locator('[data-draft-id]').first().waitFor();
}

const select = (page, report) => page.locator(`[data-draft-id="${report.capture.draftId}"]`).click();
const verifyUrl = (base, report) => base + '/api/drafts/' + report.capture.draftId + '/verify';

async function restoredChecker({ page, base, a, waitFor, browserEntry }) {
  // A well-formed old report with the actual prior checker identity must never be shown as current.
  const prior = structuredClone(a);
  prior.verification.verifierManifestRawSha256 = 'd4325b754615e937a0f2d0f6ab5187e9e9f822e9299905cb796b3cd3870d76dc';
  await restore(page, base, [prior]);
  const url = verifyUrl(base, a);
  await page.route(url, route => route.abort('internetdisconnected'));
  await select(page, a);
  assert.equal(await page.locator('#verifier-findings tr').count(), 0, 'old checker findings were displayed');
  await page.locator('#check-details > summary').click();
  await waitFor(() => page.locator('#recheck').isEnabled(), 'Could not retry the saved report');
  await page.unroute(url);
  await page.click('#recheck');
  await waitFor(async () => await page.locator('#verifier-findings tr').count() === 49, 'Current findings were not restored');
  const current = await browserEntry(page, a.capture.draftId);
  assert.equal(current.raw, a.originalText);
  assert.equal(current.response.verification.verifierManifestRawSha256, selection.manifestRawSha256);
  assert.equal(current.response.verification.checkId, a.verification.checkId);
}

async function switchCorrection({ page, base, a, b, workingEntry, waitFor }) {
  await restore(page, base, [a, b]);
  await select(page, a); await page.click('#edit'); await page.fill('#dose', '9.99');
  await waitFor(async () => (await workingEntry(page))?.dose === '9.99', 'First correction did not persist');
  const originalWork = await workingEntry(page);
  await select(page, b);
  const target = page.locator('#issue-list li').filter({ hasText: 'Product amount:' }).getByRole('button');
  page.once('dialog', dialog => dialog.dismiss());
  await target.click();
  assert.equal(await page.inputValue('#dose'), '9.99', 'Switching discarded the unfinished correction');
  assert.deepEqual(await workingEntry(page), originalWork);
  await page.evaluate(() => {
    const put = IDBObjectStore.prototype.put;
    IDBObjectStore.prototype.put = function (...args) {
      if (this.name === 'settings' && args[1] === 'working-entry') {
        IDBObjectStore.prototype.put = put;
        throw new DOMException('Test storage full', 'QuotaExceededError');
      }
      return put.apply(this, args);
    };
  });
  page.once('dialog', dialog => dialog.accept()); await target.click();
  await waitFor(async () => (await page.locator('#notice').textContent()).includes('could not be stored'), 'Storage failure was hidden');
  assert.equal(await page.inputValue('#dose'), '9.99');
  assert.deepEqual(await workingEntry(page), originalWork);
  await page.reload();
  await waitFor(async () => await page.inputValue('#dose') === '9.99', 'Failed switch lost the correction on reload');
  await select(page, b);
  page.once('dialog', dialog => dialog.accept()); await target.click();
  await waitFor(async () => (await workingEntry(page)).corrects.id === b.capture.draftId, 'Confirmed switch was not stored');
  assert.equal(await page.inputValue('#dose'), b.capture.dose.value);
}

async function changedZone({ page, base, a, waitFor, original, workingEntry }) {
  await restore(page, base, [a]);
  assert.equal(a.capture.event.timeZone, 'Europe/Ljubljana');
  await select(page, a); await page.click('#edit'); await page.fill('#dose', '0.31');
  await waitFor(async () => (await workingEntry(page))?.dose === '0.31', 'Unfinished dose edit was not saved');
  await page.reload();
  await waitFor(async () => await page.inputValue('#dose') === '0.31', 'The dose edit did not reload');
  await page.click('#save');
  await waitFor(async () => (await original(page)).draftId !== a.capture.draftId, 'No corrected copy');
  const copy = await original(page);
  assert.deepEqual(copy.event, a.capture.event, 'Changing only the dose changed the recorded event');
  assert.deepEqual(await page.locator('#review-correction li').allTextContents(), ['Dose: 0.30 → 0.31']);
  await page.click('#edit'); await page.fill('#start', '2026-11-11T09:05'); await page.click('#save');
  await waitFor(async () => (await original(page)).draftId !== copy.draftId, 'No time correction');
  const changed = await original(page);
  assert.equal(new Date(changed.event.start).toISOString(), '2026-11-11T09:05:00.000Z');
  assert.equal(changed.event.end, a.capture.event.end);
  assert.equal(changed.event.timeZone, 'UTC');
  const changes = await page.locator('#review-correction li').allTextContents();
  assert.ok(changes.some(s => s.startsWith('Start:') && s.includes('09:05')));
  assert.ok(changes.some(s => s.includes('Europe/Ljubljana → UTC')));
  assert.ok(!changes.some(s => s.startsWith('Finish:')));
}

function unavailableReport(a) {
  // The verifier can fail before it has a report or checker identity to return.
  return { ...a, verification: { state: 'UNAVAILABLE', message: 'Test checker unavailable',
    error: 'Temporary test failure', completeClaim: false, liveC4: 'NOT_EVALUATED', publication: 'BLOCKED', findings: [] } };
}

async function lateRetry({ page, base, a, b, waitFor, original, browserEntry }) {
  const unavailable = unavailableReport(a);
  const url = verifyUrl(base, a);
  await page.route(url, route => route.fulfill({ json: unavailable }));
  await restore(page, base, [unavailable, b]);
  await select(page, b);
  await waitFor(async () => await page.locator('#verifier-findings tr').count() === 49, 'Draft B has no current findings');
  const message = await page.locator('#verifier-message').textContent(), counts = await page.locator('#verifier-counts').textContent();
  await select(page, a);
  await waitFor(async () => await page.locator('#verifier-message').textContent() === unavailable.verification.message, 'Draft A did not become retryable');
  await page.unroute(url);
  for (const success of [false, true]) {
    const waiting = new Promise(resolve => page.route(url, route => resolve(route), { times: 1 }));
    await page.locator('#check-details > summary').click();
    await page.click('#recheck');
    const route = await waiting;
    await select(page, b);
    const completed = page.waitForResponse(url);
    if (success) await route.fulfill({ json: a });
    else await route.fulfill({ status: 503, json: { error: 'Draft A retry unavailable' } });
    await completed;
    if (success) await waitFor(async () => (await browserEntry(page, a.capture.draftId)).response.verification.state === 'REPORT_AVAILABLE', 'Late result was not saved for A');
    await page.evaluate(() => new Promise(resolve => requestAnimationFrame(() => requestAnimationFrame(resolve))));
    assert.equal((await original(page)).draftId, b.capture.draftId, 'Late retry changed the selection');
    assert.equal(await page.locator('#verifier-message').textContent(), message, 'Draft A changed draft B’s verifier message');
    assert.equal(await page.locator('#verifier-counts').textContent(), counts);
    assert.equal(await page.locator('#verifier-findings tr').count(), 49);
    await select(page, a);
    if (!success) assert.equal(await page.locator('#verifier-error-detail').textContent(), 'Draft A retry unavailable');
  }
  assert.equal(await page.locator('#verifier-findings tr').count(), 49);
}

async function heldRequest(page, url) {
  let arrive;
  const received = new Promise(resolve => { arrive = resolve; });
  // Keep interception active until both delayed replies have been delivered.
  await page.route(url, route => {
    if (!arrive) return route.continue();
    arrive(route);
    arrive = null;
  });
  return { received };
}

async function repeatedHour({ browser, page, base, a, waitFor, original, workingEntry, errors }) {
  const event = { start: '2026-10-25T00:30:00.000Z', end: '2026-10-25T03:30:00.000Z',
    startLocal: '2026-10-25T00:30', endLocal: '2026-10-25T03:30', timeZone: 'UTC' };
  const submission = await fetch(base + '/api/drafts', { method: 'POST', headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ ...a.capture, draftId: randomUUID(), event }) });
  assert.equal(submission.status, 200);
  const parent = await submission.json();
  await restore(page, base, [parent]);
  await select(page, parent); await page.click('#edit'); await page.fill('#start', '2026-10-25T01:30');
  const edited = { ...event, start: '2026-10-25T01:30:00.000Z', startLocal: '2026-10-25T01:30' };
  await waitFor(async () => (await workingEntry(page))?.event?.start === edited.start, 'UTC correction was not stored');
  const storageState = await page.context().storageState({ indexedDB: true });
  for (const changeFinish of [false, true]) {
    const moved = await browser.newContext({ storageState, timezoneId: 'Europe/Ljubljana', serviceWorkers: 'block' });
    try {
      const reopened = await moved.newPage();
      reopened.on('pageerror', error => errors.push(error.message));
      await reopened.goto(base);
      await waitFor(async () => await reopened.inputValue('#start') === '2026-10-25T02:30', 'Repeated local hour was not displayed');
      if (changeFinish) {
        let prompted = false;
        reopened.once('dialog', async dialog => { prompted = true; await dialog.dismiss(); });
        await reopened.click('#new-record');
        assert.equal(prompted, true, 'An instant-only correction must count as unfinished work');
        assert.deepEqual((await workingEntry(reopened)).event, edited);
        await reopened.fill('#end', '2026-10-25T04:45');
        await waitFor(async () => (await workingEntry(reopened))?.event?.end === '2026-10-25T03:45:00.000Z', 'New finish was not stored');
      }
      await reopened.click('#save');
      await waitFor(async () => (await original(reopened)).draftId !== parent.capture.draftId, 'Corrected copy was not saved');
      const saved = await original(reopened);
      assert.equal(saved.event.start, edited.start, 'The repeated clock time lost the edited UTC instant');
      if (changeFinish) {
        assert.equal(saved.event.end, '2026-10-25T03:45:00.000Z');
        assert.equal(saved.event.timeZone, 'Europe/Ljubljana');
      } else {
        assert.deepEqual(saved.event, edited);
        const changes = await reopened.locator('#review-correction li').allTextContents();
        assert.equal(changes.length, 1);
        assert.ok(changes[0].includes(event.start) && changes[0].includes(edited.start));
      }
    } finally { await moved.close(); }
  }
  const unchanged = await (await fetch(base + '/api/drafts/' + parent.capture.draftId)).json();
  assert.equal(unchanged.originalText, parent.originalText);
}

async function lateAcknowledgement({ page, base, a, b, waitFor, original, browserEntry }, success) {
  await restore(page, base, [a, b]);
  await select(page, b);
  await waitFor(() => page.locator('#acknowledge').isEnabled(), 'B did not finish loading');
  await select(page, a);
  await waitFor(() => page.locator('#acknowledge').isEnabled(), 'A did not finish loading');
  const url = base + '/api/drafts/' + a.capture.draftId + '/review';
  const pending = await heldRequest(page, url);
  await page.click('#acknowledge');
  const route = await pending.received;
  await select(page, b);
  const notice = await page.locator('#notice').textContent();
  const finished = page.waitForResponse(url);
  if (success) await route.fulfill({ response: await route.fetch() });
  else await route.fulfill({ status: 503, json: { error: 'A review temporarily unavailable' } });
  await (await finished).finished();
  if (success) await waitFor(async () => Boolean((await browserEntry(page, a.capture.draftId)).response.reviewedAt), 'A acknowledgement was not stored');
  await page.evaluate(() => new Promise(resolve => requestAnimationFrame(() => requestAnimationFrame(resolve))));
  assert.equal((await original(page)).draftId, b.capture.draftId, 'A review reply switched the screen away from B');
  assert.equal(await page.locator('#notice').textContent(), notice);
  assert.equal(await page.locator('#review-state').textContent(), 'Draft');
  assert.equal((await browserEntry(page, b.capture.draftId)).response.reviewedAt, null);
  await select(page, a);
  assert.equal(await page.locator('#review-state').textContent(), success ? 'Reviewed draft' : 'Draft');
  assert.equal(await page.locator('#acknowledge').isDisabled(), success);
  if (!success) assert.ok((await page.locator('#review-help').textContent()).includes('A review temporarily unavailable'));
}

async function orderedReplies({ page, base, a, b, waitFor, original, browserEntry }, firstRequest, firstReply) {
  const unavailable = unavailableReport(a);
  await restore(page, base, [unavailable, b]);
  await select(page, b);
  await waitFor(() => page.locator('#acknowledge').isEnabled(), 'B did not become reviewable');
  const urls = { check: verifyUrl(base, a), review: base + '/api/drafts/' + a.capture.draftId + '/review' };
  await page.route(urls.check, route => route.fulfill({ json: unavailable }), { times: 1 });
  await select(page, a);
  await waitFor(async () => await page.locator('#verifier-message').textContent() === unavailable.verification.message, 'A did not become retryable');
  await page.locator('#check-details > summary').click();
  const held = { check: await heldRequest(page, urls.check), review: await heldRequest(page, urls.review) };
  const other = kind => kind === 'review' ? 'check' : 'review';
  const buttons = { review: '#acknowledge', check: '#recheck' }, routes = {};
  for (const kind of [firstRequest, other(firstRequest)]) {
    await page.click(buttons[kind]);
    routes[kind] = await held[kind].received;
  }
  const confirmed = await (await routes.review.fetch()).json();
  assert.ok(confirmed.reviewedAt);
  assert.equal(a.reviewedAt, null);
  const receipts = { review: { ...confirmed, verification: unavailable.verification }, check: a };
  for (const kind of [firstReply, other(firstReply)]) {
    await routes[kind].fulfill({ json: receipts[kind] });
    await waitFor(async () => {
      const { response } = await browserEntry(page, a.capture.draftId);
      return kind === 'check' ? response.verification.state === 'REPORT_AVAILABLE' : response.reviewedAt === confirmed.reviewedAt;
    }, 'Expected ' + kind + ' response was not stored for A');
    if (kind === firstReply) await select(page, b);
  }
  const stored = await browserEntry(page, a.capture.draftId);
  assert.equal(stored.response.reviewedAt, confirmed.reviewedAt, 'A verifier reply erased the confirmed acknowledgement');
  assert.deepEqual(stored.response.verification, a.verification, 'A review reply replaced newer verifier findings');
  assert.equal(stored.raw, a.originalText);
  assert.equal(stored.response.gates.accepted, false);
  assert.equal(stored.response.gates.payload, null);
  assert.equal((await original(page)).draftId, b.capture.draftId);
  await select(page, a);
  assert.equal(await page.locator('#review-state').textContent(), 'Reviewed draft');
  assert.equal(await page.locator('#acknowledge').isDisabled(), true);
  assert.equal(await page.locator('#verifier-findings tr').count(), 49);
}

module.exports = async function runReviewCases(helpers) {
  const cases = [
    ['restored-findings-require-current-checker-and-original', restoredChecker],
    ['switch-correction-cancel-and-failed-write-preserve-work', switchCorrection],
    ['dose-only-correction-preserves-instants-across-device-zones', changedZone],
    ['late-verifier-retry-stays-with-requesting-draft', lateRetry],
    ['repeated-clock-hour-keeps-the-edited-instant-and-zone', repeatedHour],
    ['late-review-success-keeps-the-selected-draft', args => lateAcknowledgement(args, true)],
    ['late-review-failure-keeps-the-selected-draft', args => lateAcknowledgement(args, false)],
  ];
  for (const request of ['check', 'review']) for (const reply of ['check', 'review']) {
    cases.push([request + '-requested-first-' + reply + '-replied-first', args => orderedReplies(args, request, reply)]);
  }
  for (const [name, run] of cases) {
    const context = await helpers.browser.newContext({ timezoneId: 'UTC', serviceWorkers: 'block' });
    try {
      const page = await context.newPage();
      page.on('pageerror', err => helpers.errors.push(err.message));
      page.on('request', request => { if (!request.url().startsWith(helpers.base)) helpers.errors.push('Unexpected external request'); });
      const [a, b] = await records(helpers.base);
      await run({ ...helpers, page, a, b });
      helpers.results.push({ case: name, passed: true });
    } catch (error) {
      helpers.results.push({ case: name, passed: false, error: error.message });
    } finally { await context.close(); }
  }
  assert.ok(helpers.results.every(row => row.passed), JSON.stringify(helpers.results.filter(row => !row.passed)));
  assert.deepEqual(helpers.errors, []);
};
