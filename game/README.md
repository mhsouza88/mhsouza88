# The Lost Commit

A bilingual browser mystery for Helena’s Quest. Investigate three locations, consult the journal and choose what to restore.

Run from the repository root with any local static server:

```sh
python3 -m http.server 8080
```

Open [the English game](http://localhost:8080/game/?lang=en) or [the Brazilian Portuguese game](http://localhost:8080/game/?lang=pt). The language menu keeps the current run. The scene illustrations reuse the profile’s approved still images.

Run the game logic tests with Node.js:

```sh
node --test game/engine.test.mjs
```
