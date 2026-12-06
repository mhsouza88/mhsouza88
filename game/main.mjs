import { actions, advance, newGame } from './engine.mjs';
import { translations } from './story.mjs';
import { loadLanguage, loadRun, saveLanguage, saveRun } from './progress.mjs';

const $ = id => document.getElementById(id);
const art = {
  terminal: 'character/workstation-still.png',
  shelves: 'hero/helena-quest-banner.png',
  grimoire: 'character/about-portrait.webp',
  confirm: 'character/workstation-still.png',
  puzzle: 'character/about-portrait.webp',
  sealedIndex: 'character/about-portrait.webp',
  remembered: 'character/workstation-still.png',
};
const defaultArt = 'hero/helena-quest-banner.png';
const ambience = $('ambience');
const regularTrack = './audio/the-unwritten-archive.mp3';
const beyondTrack = './audio/the-index-beyond.mp3';
let soundtrack = regularTrack;
let audioFailed = false;
const storage = (() => {
  try { return window.localStorage; }
  catch { return null; }
})();
let state = loadRun(storage) ?? newGame();
$('journal').parentElement.open = state.notes.length > 0;
const requestedLanguage = new URLSearchParams(location.search).get('lang');
let language = loadLanguage(storage, requestedLanguage);
const languageButtons = document.querySelectorAll('[data-language]');

function listText(element, values, tag) {
  element.replaceChildren(...values.map(value => {
    const item = document.createElement(tag);
    item.textContent = value;
    return item;
  }));
}

function renderAudio() {
  const copy = translations[language];
  $('sound').setAttribute('aria-label', copy.music);
  $('sound').title = ambience.paused ? copy.playMusic : copy.muteMusic;
  $('sound').setAttribute('aria-pressed', String(!ambience.paused));
  $('audio-status').textContent = audioFailed ? copy.audioError : '';
}

async function playAmbience() {
  const expectedTrack = soundtrack;
  audioFailed = false;
  try {
    await ambience.play();
  } catch (error) {
    if (soundtrack === expectedTrack && error.name !== 'AbortError') audioFailed = true;
  }
  renderAudio();
}

function syncSoundtrack(isBeyond) {
  const track = isBeyond ? beyondTrack : regularTrack;
  if (soundtrack === track) return;
  const wasPlaying = !ambience.paused;
  soundtrack = track;
  audioFailed = false;
  ambience.src = track;
  if (wasPlaying) void playAmbience();
}

$('sound').addEventListener('click', () => {
  audioFailed = false;
  if (ambience.paused) void playAmbience();
  else ambience.pause();
  renderAudio();
});
for (const event of ['play', 'pause']) ambience.addEventListener(event, renderAudio);

function render(focus = false) {
  const copy = translations[language];
  const [locationName, heading, paragraphs] = copy.scenes[state.scene];
  const previousChoice = document.activeElement?.dataset.choice;
  const isBeyond = state.scene === 'beyond' || state.scene === 'beyondLastLine';
  document.documentElement.dataset.theme = isBeyond ? 'beyond' : 'library';
  syncSoundtrack(isBeyond);
  document.documentElement.lang = language === 'pt' ? 'pt-BR' : 'en';
  $('language-control').setAttribute('aria-label', copy.language);
  for (const button of languageButtons) {
    button.setAttribute('aria-pressed', String(button.dataset.language === language));
  }
  $('back-label').textContent = copy.back;
  $('copyright').textContent = copy.copyright;
  $('developed-by').textContent = copy.developedBy;
  $('restart').setAttribute('aria-label', copy.restart);
  $('restart').title = copy.restart;
  renderAudio();
  $('journal-title').textContent = copy.journal;
  const artwork = $('scene-art');
  const artworkSource = isBeyond ? './art/the-index-beyond.webp' : `../assets/${art[state.scene] ?? defaultArt}`;
  if (artwork.getAttribute('src') !== artworkSource) {
    const frame = artwork.parentElement;
    delete frame.dataset.reveal;
    artwork.src = artworkSource;
    if (isBeyond) {
      void artwork.decode().then(() => {
        if (artwork.getAttribute('src') === artworkSource) frame.dataset.reveal = 'true';
      }).catch(() => {});
    }
  }
  artwork.alt = isBeyond ? copy.beyondAlt : '';
  $('location').textContent = locationName;
  $('scene-title').textContent = heading;
  const showIndexHint = state.scene === 'grimoire' && state.hiddenIndex;
  listText($('story'), showIndexHint ? [...paragraphs, copy.indexHint] : paragraphs, 'p');
  $('rules').hidden = state.scene !== 'intro';
  $('rules-title').textContent = copy.rulesTitle;
  listText($('rules-list'), copy.rules, 'li');

  const journal = state.notes.length ? state.notes.map(note => copy.clues[note]) : [copy.noNotes];
  listText($('journal'), journal, 'p');
  $('sequence').hidden = state.scene !== 'puzzle' || !state.sequence.length;
  listText($('sequence'), state.sequence.map(event => copy.choices[event]), 'li');
  const progress = copy.partial(state.notes.length);
  const instructions = state.scene === 'library'
    ? (state.notes.length === 3 && !state.hiddenIndex ? `${progress} ${copy.revisitHint}` : progress)
    : '';
  $('feedback').textContent = state.feedback ? copy[state.feedback] : instructions;

  const buttons = actions(state).map(action => {
    const button = document.createElement('button');
    button.type = 'button';
    button.dataset.choice = action;
    button.textContent = copy.choices[action];
    button.addEventListener('click', () => {
      const previousScene = state.scene;
      const previousCount = state.notes.length;
      state = advance(state, action);
      if (state.notes.length > previousCount) $('journal').parentElement.open = true;
      if (action === 'restart') $('journal').parentElement.open = false;
      saveRun(storage, state);
      render(previousScene !== state.scene);
    });
    return button;
  });
  $('choices').replaceChildren(...buttons);
  if (focus) $('scene-title').focus();
  else if (previousChoice) (buttons.find(button => button.dataset.choice === previousChoice) ?? buttons[0])?.focus();
}

for (const button of languageButtons) {
  button.addEventListener('click', () => {
    language = button.dataset.language;
    saveLanguage(storage, language);
    const url = new URL(window.location.href);
    if (url.searchParams.has('lang')) {
      url.searchParams.delete('lang');
      window.history.replaceState(window.history.state, '', url);
    }
    render();
  });
}
$('restart').addEventListener('click', () => {
  state = newGame();
  saveRun(storage, state);
  $('journal').parentElement.open = false;
  render(true);
});
render();
