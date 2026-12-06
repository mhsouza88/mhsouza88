import assert from 'node:assert/strict';
import test from 'node:test';
import { actions, advance, events, locations, newGame } from './engine.mjs';
import { translations } from './story.mjs';
import { loadLanguage, loadRun, saveLanguage, saveRun } from './progress.mjs';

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

test('the hidden route opens after the terminal and shelf clues in any visit order', () => {
  const orders = [
    ['terminal', 'shelves', 'grimoire'],
    ['shelves', 'terminal', 'grimoire'],
    ['grimoire', 'terminal', 'shelves'],
    ['grimoire', 'shelves', 'terminal'],
    ['terminal', 'grimoire', 'shelves'],
    ['shelves', 'grimoire', 'terminal'],
  ];
  for (const order of orders) {
    let state = start();
    for (const location of order) {
      if (state.scene !== 'library') state = advance(state, 'library');
      state = advance(state, location);
    }
    if (state.scene !== 'grimoire') state = advance(advance(state, 'library'), 'grimoire');
    assert.equal(state.notes.length, 3);
    assert.equal(actions(state).includes('inspectIndex'), true, order.join(', '));
    const warning = advance(state, 'inspectIndex');
    assert.equal(advance(warning, 'library').scene, 'library');
    const reveal = advance(warning, 'rebuildIndex');
    assert.equal(reveal.scene, 'beyond');
    const finalLine = advance(reveal, 'lastLine');
    assert.equal(finalLine.scene, 'beyondLastLine');
    assert.deepEqual(advance(finalLine, 'restart'), newGame());
  }
  assert.equal(actions(advance(start(), 'grimoire')).includes('inspectIndex'), false);
});

test('progress survives a reload and a restart replaces the saved run', () => {
  const values = new Map();
  const storage = {
    getItem: key => values.get(key),
    setItem: (key, value) => values.set(key, value),
  };
  let state = advance(start(), 'terminal');
  saveRun(storage, state);
  state = loadRun(storage);
  assert.deepEqual(state.notes, ['terminal']);
  state = advance(advance(state, 'library'), 'shelves');
  saveRun(storage, state);
  assert.deepEqual(loadRun(storage).notes, ['terminal', 'shelves']);
  const returned = advance(advance(loadRun(storage), 'library'), 'grimoire');
  assert.equal(actions(returned).includes('inspectIndex'), true);
  saveRun(storage, returned);
  assert.equal(actions(loadRun(storage)).includes('inspectIndex'), true);
  saveRun(storage, newGame());
  assert.deepEqual(loadRun(storage), newGame());
  storage.getItem = () => '{broken';
  assert.equal(loadRun(storage), null);
  assert.equal(loadRun(null), null);
  assert.doesNotThrow(() => saveRun(null, newGame()));
});

test('language defaults to English, remembers a choice, and keeps game progress separate', () => {
  const values = new Map();
  const storage = {
    getItem: key => values.get(key),
    setItem: (key, value) => values.set(key, value),
  };
  assert.equal(loadLanguage(storage), 'en');
  saveLanguage(storage, 'pt');
  saveRun(storage, newGame());
  assert.equal(loadLanguage(storage), 'pt');
  assert.equal(loadLanguage(storage, 'en'), 'en');
  assert.equal(loadLanguage(storage, 'unknown'), 'pt');
  saveLanguage(storage, 'en');
  assert.equal(loadLanguage(storage), 'en');
  assert.deepEqual(loadRun(storage), newGame());
  assert.equal(loadLanguage(null), 'en');
});
