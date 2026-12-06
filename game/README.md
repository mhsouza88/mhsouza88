# The Lost Commit

A bilingual browser mystery for Helena’s Quest. Investigate three locations, consult the journal and choose what to restore.

Run from the repository root with any local static server:

```sh
python3 -m http.server 8080
```

Open [the English game](http://localhost:8080/game/?lang=en) or [the Brazilian Portuguese game](http://localhost:8080/game/?lang=pt). English is the default. The language flags save your preference in the browser without resetting the current run. The links above explicitly choose a language for that visit. The browser saves progress locally when storage is available. Use the circular restart button to start a new run. The regular scenes reuse the profile’s approved still images. The hidden route has its own approved illustration and soundtrack.

The original ambient track, “The Unwritten Archive,” is optional. Use the **speaker icon** to start or pause it. It loops while you play and starts in silence by default.

Run the game logic tests with Node.js:

```sh
node --test game/engine.test.mjs
```

## Rights and permissions

The Lost Commit is available to play. For terms covering reuse of the code and creative materials, see [LICENSE.md](LICENSE.md).
