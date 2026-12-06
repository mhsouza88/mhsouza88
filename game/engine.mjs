export const locations = ['terminal', 'shelves', 'grimoire'];
export const events = ['passing', 'missing', 'warning'];
const chronologicalOrder = ['warning', 'passing', 'missing'];

export function newGame() {
  return { scene: 'intro', notes: [], sequence: [], feedback: null, hiddenIndex: false };
}

export function actions(state) {
  switch (state.scene) {
    case 'intro':
      return ['investigate'];
    case 'library':
      return [...locations, 'restore', ...(state.notes.length === locations.length ? ['puzzle'] : [])];
    case 'terminal':
    case 'shelves':
      return ['library'];
    case 'grimoire':
      return state.hiddenIndex ? ['inspectIndex', 'library'] : ['library'];
    case 'sealedIndex':
      return ['rebuildIndex', 'library'];
    case 'beyond':
      return ['lastLine'];
    case 'beyondLastLine':
      return ['restart'];
    case 'puzzle':
      return [
        ...events.filter(event => !state.sequence.includes(event)),
        ...(state.sequence.length === events.length ? ['recover'] : []),
        ...(state.sequence.length ? ['clear'] : []),
        'library',
      ];
    case 'confirm':
      return ['accept', 'library'];
    case 'remembered':
    case 'forgotten':
      return ['restart'];
    default:
      return [];
  }
}

export function advance(state, action) {
  if (!actions(state).includes(action)) return state;
  if (action === 'restart') return newGame();
  if (action === 'investigate' || action === 'library') return { ...state, scene: 'library', feedback: null };
  if (locations.includes(action)) {
    const hiddenIndex = state.hiddenIndex || (action === 'grimoire' &&
      ['terminal', 'shelves'].every(location => state.notes.includes(location)));
    return { ...state, scene: action, notes: [...new Set([...state.notes, action])], hiddenIndex };
  }
  if (action === 'inspectIndex') return { ...state, scene: 'sealedIndex' };
  if (action === 'rebuildIndex') return { ...state, scene: 'beyond' };
  if (action === 'lastLine') return { ...state, scene: 'beyondLastLine' };
  if (events.includes(action)) {
    return { ...state, sequence: [...state.sequence, action], feedback: null };
  }
  if (action === 'clear') return { ...state, sequence: [], feedback: null };
  if (action === 'restore') return { ...state, scene: 'confirm' };
  if (action === 'accept') return { ...state, scene: 'forgotten' };
  if (action === 'puzzle') return { ...state, scene: 'puzzle', sequence: [], feedback: null };
  if (action === 'recover') {
    return state.sequence.every((event, index) => event === chronologicalOrder[index])
      ? { ...state, scene: 'remembered', feedback: null }
      : { ...state, sequence: [], feedback: 'wrongOrder' };
  }
  return state;
}
