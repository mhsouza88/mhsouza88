import assert from 'node:assert/strict';
import test from 'node:test';
import { actions, advance, events, locations, newGame } from './engine.mjs';
import { translations } from './story.mjs';

const start = () => advance(newGame(), 'investigate');
const discover = state => locations.reduce((current, location) =>
  advance(advance(current, location), 'library'), state);

test('the stable copy asks for confirmation and reaches its own ending', () => {
  const library = start();
  assert.equal(actions(library).includes('puzzle'), false);
  const confirm = advance(library, 'restore');
  assert.equal(confirm.scene, 'confirm');
  assert.equal(advance(confirm, 'library').scene, 'library');
  assert.equal(advance(confirm, 'accept').scene, 'forgotten');
});

test('all distinct clues unlock reconstruction; repeated visits do not add clues', () => {
  let state = start();
  state = advance(advance(state, 'terminal'), 'library');
  state = advance(advance(state, 'terminal'), 'library');
  assert.deepEqual(state.notes, ['terminal']);
  assert.equal(advance(state, 'puzzle'), state);
  assert.equal(actions(discover(state)).includes('puzzle'), true);
});

test('wrong orders allow retry and the correct order reaches the recovery ending', () => {
  const puzzle = advance(discover(start()), 'puzzle');
  const wrong = events.reduce(advance, puzzle);
  const retry = advance(wrong, 'recover');
  assert.equal(retry.feedback, 'wrongOrder');
  assert.deepEqual(retry.sequence, []);
  assert.equal(actions(retry).includes('recover'), false);
  const ending = advance(['warning', 'passing', 'missing'].reduce(advance, retry), 'recover');
  assert.equal(ending.scene, 'remembered');
  assert.deepEqual(advance(ending, 'restart'), newGame());
});

test('both translations provide all scenes and actions', () => {
  assert.deepEqual(Object.keys(translations.en.scenes), Object.keys(translations.pt.scenes));
  assert.deepEqual(Object.keys(translations.en.choices), Object.keys(translations.pt.choices));
  for (const [scene, copy] of Object.entries(translations.en.scenes)) {
    assert.equal(copy.length, 3);
    assert.equal(copy[2].length, translations.pt.scenes[scene][2].length);
    for (const action of actions({ ...newGame(), scene })) {
      assert.ok(translations.en.choices[action]);
      assert.ok(translations.pt.choices[action]);
    }
  }
});

test('the hidden entry needs three clues and a deliberate return to the grimoire', () => {
  const early = advance(start(), 'grimoire');
  assert.equal(actions(early).includes('inspectIndex'), false);
  const library = discover(start());
  assert.equal(library.hiddenIndex, false);
  assert.equal(advance(library, 'inspectIndex'), library);
  const secondVisit = advance(library, 'grimoire');
  assert.equal(actions(secondVisit).includes('inspectIndex'), true);
  const warning = advance(secondVisit, 'inspectIndex');
  assert.equal(warning.scene, 'sealedIndex');
  assert.equal(advance(warning, 'library').scene, 'library');
  const reveal = advance(warning, 'rebuildIndex');
  assert.equal(reveal.scene, 'beyond');
  const finalLine = advance(reveal, 'lastLine');
  assert.equal(finalLine.scene, 'beyondLastLine');
  assert.deepEqual(advance(finalLine, 'restart'), newGame());
});
