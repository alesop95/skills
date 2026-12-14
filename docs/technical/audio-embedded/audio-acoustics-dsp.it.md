# Audio, acustica e DSP

La mia formazione è in ingegneria elettronica (triennale) e in ingegneria delle telecomunicazioni (magistrale), con una tesi magistrale sulla previsione della percezione di un altoparlante dalle misure oggettive. In un corso di music production ho fatto sound design e post-produzione audio di uno spot televisivo, e in progetti di gruppo ho realizzato un plugin VST3 e un sintetizzatore nel browser.

Oggi l'audio è un interesse personale, non il mio lavoro. Sto progettando una coppia di monitor da studio a due vie per una stanza non trattabile: il modello della stanza, la simulazione elettroacustica e gli strumenti DSP esistono, ma non è ancora stata fatta nessuna misura né costruzione. Ho scritto anche strumenti che analizzano il percorso audio di un telefono e uno strumento di trascrizione locale basato su modelli vocali esistenti, e ho documentato il reverse engineering di un amplificatore per cuffie con DAC USB. Non ho lavorato sull'audio in un contesto professionale.

## Strumenti e tecnologie

MATLAB, REW, GNU Octave (MATAA), VituixCAD, Akabak, CamillaDSP, JUCE, C++, Web Audio API, Reaper (OSC), Python (SciPy), WhisperX, ffmpeg, SPICE, Ardour, FreeCAD.

## Dove si vede

### Progetti personali

- [diy-2way-monitors-home](https://alesop95.github.io/projects/personal/diy-2way-monitors-home/) (06/2026 - in corso): Progetto di un monitor da studio a due vie a partire dalla stanza: misura, modello geometrico, simulazione e crossover, con la risposta obiettivo dichiarata in anticipo. Lavoro di progetto: nessuna misura fatta, nessun driver acquistato, parte fisica sospesa. Autore unico.
- [feature-based_characterization_loudspeakers](https://alesop95.github.io/projects/personal/feature-based-characterization-loudspeakers/) (01/2020 - 02/2020, concluso): Tesi magistrale: un test d'ascolto controllato con quindici ascoltatori, con commutazione fra i diffusori pilotata da Reaper via OSC, e tredici descrittori spettrali per driver da misure anecoiche e di distorsione. Ho scritto l'interfaccia di test, l'elaborazione e la statistica.
- [gesture_glove_harmonizer](https://alesop95.github.io/projects/personal/gesture-glove-harmonizer/) (03/2019 - 08/2019, concluso): Una web app che aggiunge armoniche a una tastiera MIDI, sintetizzate nel browser con oscillatori Web Audio. Uno script MATLAB ha analizzato campioni di strumenti reali per decidere quante armoniche servono. Progetto di gruppo con un coautore; la mia parte non è separata.
- [harmonic-tension-vst3](https://alesop95.github.io/projects/personal/harmonic-tension-vst3/) (03/2019 - 08/2019, concluso): Un plugin VST3 in C++ con JUCE che analizza il MIDI in tempo reale e calcola la tensione armonica con lo Spiral Array Model, provato dal vivo a un festival nel 2019. Realizzato da studenti con un'altra persona; la mia parte non è separata.
- [rodrainaudio-reverse-eng](https://alesop95.github.io/projects/personal/rodrainaudio-reverse-eng/) (12/2025 - 06/2026, fermo): Un report in LaTeX sul percorso del segnale di un economico amplificatore per cuffie con DAC USB, ricostruito da datasheet, foto della scheda e comportamento osservato. Separa osservazione e ipotesi, corregge quattro assunzioni errate di una bozza precedente e propone un modello SPICE.
- [local-audio-transcriptor](https://alesop95.github.io/projects/personal/local-audio-transcriptor/) (06/2026 - 10/2026, fermo): Uno strumento offline che trascrive audio e video con WhisperX, con rilevamento dell'attività vocale, diarizzazione facoltativa e sottotitoli bilingui. Si appoggia a modelli vocali esistenti: il lavoro è la pipeline intorno a essi, non DSP progettato da me. Fermo; unico sviluppatore.
- [sony-xperia-1-III-customization](https://alesop95.github.io/projects/personal/sony-xperia-1-iii-customization/) (2025, fermo): Tre script Python per il percorso audio di un telefono: audit spettrale di file ad alta risoluzione, calcolo di benchmark e confronto di tracce con un master di riferimento. È una parte piccola di un progetto di documentazione; il runbook per l'audio non esiste ancora.

### Studi

- [Dispositivi non lineari in diffusori per chitarra](https://alesop95.github.io/projects/academic/nonlinear-devices-guitar-speakers/) (01/2021 - 05/2021): Un progetto universitario su dispositivi non lineari e diffusori per chitarra con serie di Volterra ed exponential sweep. L'ha condotto un collega di corso, che ha sostenuto l'esame; il mio contributo è stato lo studio bibliografico e l'aiuto all'implementazione, non la conduzione del lavoro.
