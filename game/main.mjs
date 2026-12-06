import { actions, advance, newGame } from './engine.mjs';
import { translations } from './story.mjs';

const $ = id => document.getElementById(id);
const art = {
  terminal: 'character/workstation-still.png',
  shelves: 'hero/helena-quest-banner.png',
  grimoire: 'character/about-portrait.webp',
  confirm: 'character/workstation-still.png',
  puzzle: 'character/about-portrait.webp',
  remembered: 'character/workstation-still.png',
};
const defaultArt = 'hero/helena-quest-banner.png';
const ambience = $('ambience');
let audioFailed = false;
let state = newGame();
const requestedLanguage = new URLSearchParams(location.search).get('lang');
let language = requestedLanguage === 'pt' || (!requestedLanguage && navigator.language.startsWith('pt')) ? 'pt' : 'en';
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

$('sound').addEventListener('click', async () => {
  audioFailed = false;
  if (ambience.paused) {
    try {
      await ambience.play();
    } catch (error) {
      audioFailed = error.name !== 'AbortError';
    }
  } else {
    ambience.pause();
  }
  renderAudio();
});
for (const event of ['play', 'pause']) ambience.addEventListener(event, renderAudio);

function render(focus = false) {
  const copy = translations[language];
  const [locationName, heading, paragraphs] = copy.scenes[state.scene];
  const previousChoice = document.activeElement?.dataset.choice;
  document.documentElement.lang = language === 'pt' ? 'pt-BR' : 'en';
  $('language-control').setAttribute('aria-label', copy.language);
  for (const button of languageButtons) {
    button.setAttribute('aria-pressed', String(button.dataset.language === language));
  }
  $('back-label').textContent = copy.back;
  $('restart').setAttribute('aria-label', copy.restart);
  $('restart').title = copy.restart;
  renderAudio();
  $('journal-title').textContent = copy.journal;
  $('scene-art').src = `../assets/${art[state.scene] ?? defaultArt}`;
  $('location').textContent = locationName;
  $('scene-title').textContent = heading;
  listText($('story'), paragraphs, 'p');
  $('rules').hidden = state.scene !== 'intro';
  $('rules-title').textContent = copy.rulesTitle;
  listText($('rules-list'), copy.rules, 'li');

  const journal = state.notes.length ? state.notes.map(note => copy.clues[note]) : [copy.noNotes];
  listText($('journal'), journal, 'p');
  $('sequence').hidden = state.scene !== 'puzzle' || !state.sequence.length;
  listText($('sequence'), state.sequence.map(event => copy.choices[event]), 'li');
  const instructions = state.scene === 'library' ? copy.partial(state.notes.length) : '';
  $('feedback').textContent = state.feedback ? copy[state.feedback] : instructions;

  const buttons = actions(state).map(action => {
    const button = document.createElement('button');
    button.type = 'button';
    button.dataset.choice = action;
    button.textContent = copy.choices[action];
    button.addEventListener('click', () => {
      const previousScene = state.scene;
      state = advance(state, action);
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
    render();
  });
}
$('restart').addEventListener('click', () => {
  state = newGame();
  $('journal').parentElement.open = false;
  render(true);
});
render();
