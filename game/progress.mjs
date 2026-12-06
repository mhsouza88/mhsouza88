import { actions, events, locations } from './engine.mjs';

const key = 'helenas-quest:lost-commit:run:v1';

function isSelection(value, options) {
  return Array.isArray(value) && new Set(value).size === value.length &&
    value.every(item => options.includes(item));
}

export function loadRun(storage) {
  try {
    const state = JSON.parse(storage?.getItem(key) ?? 'null');
    if (!state || !isSelection(state.notes, locations) || !isSelection(state.sequence, events) ||
      typeof state.hiddenIndex !== 'boolean' || ![null, 'wrongOrder'].includes(state.feedback) ||
      !actions(state).length) return null;
    return state;
  } catch {
    return null;
  }
}

export function saveRun(storage, state) {
  try {
    storage?.setItem(key, JSON.stringify(state));
  } catch {
    // Play continues in memory if browser storage is unavailable.
  }
}
