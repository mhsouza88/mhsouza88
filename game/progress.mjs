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

const languageKey = 'helenas-quest:lost-commit:language';
const isLanguage = value => value === 'en' || value === 'pt';

export function loadLanguage(storage, requestedLanguage) {
  if (isLanguage(requestedLanguage)) return requestedLanguage;
  try {
    const saved = storage?.getItem(languageKey);
    if (isLanguage(saved)) return saved;
  } catch {
    // A blocked storage API does not prevent play.
  }
  return 'en';
}

export function saveLanguage(storage, language) {
  if (!isLanguage(language)) return;
  try {
    storage?.setItem(languageKey, language);
  } catch {
    // The selected language still applies to the current page.
  }
}
