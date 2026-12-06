export const translations = {
  en: {
    language: 'Language',
    restart: 'Restart',
    music: 'Ambient music',
    audioError: 'The music could not start. Press Ambient music to try again.',
    journal: 'Investigation notes',
    noNotes: 'The journal is empty. Search the library for clues.',
    wrongOrder: 'The branches do not line up. Start again and check the timestamps in your notes.',
    partial: count => `Clues recorded: ${count} of 3.`,
    clues: {
      terminal: '00:02 · The tests passed on a temporary branch. They checked that the lamp stayed on. Nobody had written a test for the names.',
      shelves: '23:58 · Archivist Mira left a warning before running the tests. The stable copy would keep the lights on, but erase the names on the library’s doors.',
      grimoire: '00:04 · Someone removed the temporary branch from the index. The cat’s pawprint stayed on the page beneath it. The changes can still be reconstructed.',
    },
    choices: {
      investigate: 'Investigate the library',
      terminal: 'Read the terminal log',
      shelves: 'Follow the cat to the shelves',
      grimoire: 'Examine the open grimoire',
      library: 'Return to the library',
      restore: 'Inspect the stable copy',
      puzzle: 'Reconstruct the missing commit',
      accept: 'Restore the stable copy',
      warning: 'Mira writes a warning',
      passing: 'The tests pass',
      missing: 'The branch disappears from the index',
      recover: 'Apply this sequence',
      clear: 'Clear the sequence',
      restart: 'Play again',
    },
    scenes: {
      intro: ['The library · midnight', 'The Lost Commit', [
        'Helena’s grimoire turns a page by itself. The latest commit, the saved record of her last change, disappears. A warning takes its place: “If you find this, do not restore the previous version.”',
        'A cup hits the floor. The cat runs into the stacks. On the terminal, a green checkmark says every test passed. Across the room, a brass nameplate fades until it reflects her face.',
      ]],
      library: ['The library', 'Three places to look', [
        'The room is still lit, but the door that used to read Mira is now blank. Helena can inspect the terminal, follow the cat, or look for what the grimoire left behind.',
        'The stable copy is ready to restore. To reconstruct the missing commit, she needs evidence from all three places.',
      ]],
      terminal: ['Workstation', 'The green checkmark', [
        'At 00:02 every test passed. Helena opens the test report and scrolls through its single assertion: the lamp is lit.',
        '“Of course,” she says. “A test can pass while the thing nobody thought to test disappears.” The report points to a temporary branch that no longer shows up in the index.',
      ]],
      shelves: ['Archive shelves', 'The warning', [
        'The cat stops beside a shelf of returned books and paws at a note folded around a brass key. Helena recognizes Archivist Mira’s handwriting.',
        '“23:58. Before the tests: the stable copy keeps the lights on by clearing every name from the doors. If the branch disappears, look under the page.” The cat settles on the key as if that settles the matter.',
      ]],
      grimoire: ['Reading desk', 'Under the page', [
        'The index has a clean white gap. Helena holds the page against the lantern and makes out the entry beneath it: at 00:04, the branch was removed from the index.',
        'A small pawprint marks the hidden copy. The changes are still there: one keeps the lantern lit, and another preserves each door’s name. Applied in order, they can work together.',
      ]],
      confirm: ['Workstation', 'The stable copy', [
        'Restoring this copy will keep the library lit and its doors unlocked. Mira’s name, along with every other name on a brass plate, will disappear.',
        'The lights are beginning to flicker. Helena can restore the copy now or return to the investigation.',
      ]],
      puzzle: ['Reading desk', 'Rebuild the sequence', [
        'The grimoire needs the three events in the order they happened. Select them from first to last, then apply the sequence. The timestamps are in your investigation notes.',
      ]],
      forgotten: ['Ending · The lit library', 'The lights stay on', [
        'The restore finishes. The lamps steady, the doors open, and the terminal prints a single green line.',
        'Blank brass plates reflect the candlelight. Helena says “Mira” aloud, then writes the name on paper before she can forget why it matters.',
      ]],
      remembered: ['Ending · The remembered library', 'Every name returns', [
        'The grimoire accepts the sequence. Helena keeps the lamp fix and restores the missing names, then adds a test that reads each nameplate.',
        'Mira’s door clicks open. The cat curls up beside the keyboard. Helena commits the recovery with a message she won’t need to decipher tomorrow: “Keep the lights and the names.”',
      ]],
    },
  },
  pt: {
    language: 'Idioma',
    restart: 'Reiniciar',
    music: 'Música ambiente',
    audioError: 'A música não pôde começar. Pressione Música ambiente para tentar novamente.',
    journal: 'Notas da investigação',
    noNotes: 'O diário está vazio. Procure pistas na biblioteca.',
    wrongOrder: 'As alterações não se encaixaram. Recomece e consulte os horários nas suas notas.',
    partial: count => `Pistas registradas: ${count} de 3.`,
    clues: {
      terminal: '00h02 · Os testes passaram em uma branch temporária. Eles verificavam se a lamparina continuava acesa. Ninguém tinha escrito um teste para os nomes.',
      shelves: '23h58 · A arquivista Mira deixou um aviso antes de rodar os testes. A versão estável manteria as luzes acesas, mas apagaria os nomes nas portas da biblioteca.',
      grimoire: '00h04 · Alguém removeu a branch temporária do índice. A pegada do gato ficou na página de baixo. Ainda dá para reconstruir as alterações.',
    },
    choices: {
      investigate: 'Investigar a biblioteca',
      terminal: 'Ler o registro do terminal',
      shelves: 'Seguir o gato até as estantes',
      grimoire: 'Examinar o grimório aberto',
      library: 'Voltar à biblioteca',
      restore: 'Examinar a versão estável',
      puzzle: 'Reconstruir o commit perdido',
      accept: 'Restaurar a versão estável',
      warning: 'Mira escreve um aviso',
      passing: 'Os testes passam',
      missing: 'A branch desaparece do índice',
      recover: 'Aplicar esta sequência',
      clear: 'Limpar a sequência',
      restart: 'Jogar de novo',
    },
    scenes: {
      intro: ['Biblioteca · meia-noite', 'The Lost Commit', [
        'O grimório de Helena vira uma página sozinho. O último commit, o registro da alteração que ela acabou de salvar, desaparece. No lugar dele surge um aviso: “Se encontrar isto, não restaure a versão anterior.”',
        'Uma xícara cai. O gato corre para as estantes. No terminal, um sinal verde diz que todos os testes passaram. Do outro lado da sala, uma placa de latão perde o nome até só refletir o rosto de Helena.',
      ]],
      library: ['Biblioteca', 'Três lugares para investigar', [
        'A sala continua iluminada, mas a placa que dizia Mira está em branco. Helena pode examinar o terminal, seguir o gato ou descobrir o que o grimório deixou para trás.',
        'A versão estável já pode ser restaurada. Para reconstruir o commit perdido, ela precisará das pistas dos três lugares.',
      ]],
      terminal: ['Estação de trabalho', 'O sinal verde', [
        'Às 00h02, todos os testes passaram. Helena abre o relatório e encontra uma única verificação: a lamparina está acesa.',
        '“Claro”, ela diz. “O teste passa, e aquilo que ninguém pensou em testar some.” O relatório aponta para uma branch temporária que já não aparece no índice.',
      ]],
      shelves: ['Estantes do arquivo', 'O aviso', [
        'O gato para junto aos livros devolvidos e cutuca um bilhete dobrado em torno de uma chave de latão. Helena reconhece a letra da arquivista Mira.',
        '“23h58. Antes dos testes: a versão estável mantém as luzes acesas apagando todos os nomes das portas. Se a branch sumir, olhe embaixo da página.” O gato se deita sobre a chave como se o assunto estivesse resolvido.',
      ]],
      grimoire: ['Mesa de leitura', 'Embaixo da página', [
        'Há um espaço em branco no índice. Helena ergue a folha contra a luz da lamparina e distingue a inscrição que ficou na página de baixo: às 00h04, a branch foi removida do índice.',
        'Uma pegada marca a cópia escondida. As alterações continuam ali. Uma mantém a lamparina acesa, a outra preserva o nome de cada porta. Aplicadas na ordem certa, podem funcionar juntas.',
      ]],
      confirm: ['Estação de trabalho', 'A versão estável', [
        'Restaurar esta versão manterá a biblioteca acesa e as portas destrancadas. O nome de Mira e todos os outros desaparecerão das placas de latão.',
        'As luzes começam a piscar. Helena pode restaurar a versão agora ou voltar à investigação.',
      ]],
      puzzle: ['Mesa de leitura', 'Reconstrua a sequência', [
        'O grimório precisa dos três eventos na ordem em que aconteceram. Selecione do primeiro ao último e aplique a sequência. Os horários estão nas suas notas.',
      ]],
      forgotten: ['Final · A biblioteca iluminada', 'As luzes continuam acesas', [
        'A restauração termina. As lamparinas se estabilizam, as portas abrem e o terminal imprime uma única linha verde.',
        'As placas de latão sem nome refletem a luz. Helena diz “Mira” em voz alta e escreve o nome num papel antes de esquecer por que ele importa.',
      ]],
      remembered: ['Final · A biblioteca lembrada', 'Todos os nomes voltam', [
        'O grimório aceita a sequência. Helena mantém a correção da lamparina, restaura os nomes desaparecidos e acrescenta um teste que lê cada placa.',
        'A porta de Mira se abre com um clique. O gato se enrola ao lado do teclado. Helena salva a recuperação num commit com uma mensagem que entenderá amanhã: “Preservar as luzes e os nomes.”',
      ]],
    },
  },
};
