# Sistemi embedded, hardware e reverse engineering

La mia base nell'hardware viene da ingegneria elettronica: la tesi triennale ha misurato la deriva dell'orologio di una scheda Arduino e di una STM32 rispetto al tempo GPS, con firmware su Contiki OS e HAL di STM. Da allora lavoro sull'hardware come attività personale, non come professione.

I progetti sono di tre tipi. Leggo e ripristino dati su dispositivi di consumo, come cartucce e console da gioco, con procedure documentate. Faccio reverse engineering di un amplificatore per cuffie commerciale da datasheet, fotografie della scheda e comportamento osservato, con una linea esplicita fra ciò che è osservato e ciò che è ipotesi. Assemblo e documento catene di acquisizione e personalizzazioni di dispositivi, come una catena per digitalizzare VHS e un telefono con sistema operativo alternativo. In un progetto di gruppo ho anche realizzato un controller gestuale indossabile con micro:bit. Non ho progettato schede né scritto firmware di produzione.

## Strumenti e tecnologie

Arduino, STM32 (HAL), Contiki OS, BBC micro:bit, C++, Python, pySerial, SPICE, LaTeX (circuitikz), ADB, LineageOS, OBS Studio, FreeCAD, Akabak, Web Bluetooth, MATLAB.

## Dove si vede

### Progetti personali

- [analog-to-digital-VHS-converter](https://alesop95.github.io/projects/personal/analog-to-digital-vhs-converter/) (06/2026, fermo): Una catena di acquisizione documentata da videoregistratore, tramite adattatore composito e scheda di cattura USB, a OBS Studio, con un master di conservazione che mantiene entrambi i campi interlacciati. Hardware, driver e OBS sono verificati con una cattura di prova; manca la prima cattura master.
- [gps-time-synchronization-arduino-stm32](https://alesop95.github.io/projects/personal/gps-time-synchronization-arduino-stm32/) (2017, concluso): Tesi triennale: sketch Arduino e firmware STM32 su Contiki OS e HAL che leggono le frasi GPS, più un logger Python. Su circa quattro ore l'Arduino è derivato di circa 5 secondi e l'RTC hardware dell'STM32 di circa 1,6. Autore unico.
- [retrogame-mod-pok-dev](https://alesop95.github.io/projects/personal/retrogame-mod-pok-dev/) (08/2026 - in corso): Ricerca e procedure per leggere, verificare e trasformare dati fra console e generazioni: dump delle cartucce, sostituzione della batteria, protocollo del cavo Link, modding delle console. Eseguo le procedure sul mio hardware e decido il perimetro. Autore unico, progetto ancora attivo.
- [sony-xperia-1-III-customization](https://alesop95.github.io/projects/personal/sony-xperia-1-iii-customization/) (2025, fermo): Runbook e script per personalizzare un telefono con un sistema operativo alternativo: controlli preliminari, installazione di APK in blocco via ADB e lo scheletro di un modulo Magisk. È configurazione di dispositivo e documentazione, non sviluppo di firmware. Fermo; autore unico.
- [diy-2way-monitors-home](https://alesop95.github.io/projects/personal/diy-2way-monitors-home/) (06/2026 - in corso): Progetto di un diffusore a due vie con strumenti di simulazione e CAD parametrico. È solo lavoro di progetto: nessun driver acquistato, nessun cabinet costruito e fase fisica sospesa. Autore unico.
- [gesture_glove_harmonizer](https://alesop95.github.io/projects/personal/gesture-glove-harmonizer/) (03/2019 - 08/2019, concluso): Un BBC micro:bit indossato come guanto invia roll e pitch della mano al browser via Bluetooth Low Energy per scegliere l'intervallo dell'armonica. Progetto di gruppo con un coautore; il repository non separa la mia parte.
- [rodrainaudio-reverse-eng](https://alesop95.github.io/projects/personal/rodrainaudio-reverse-eng/) (12/2025 - 06/2026, fermo): Reverse engineering di un amplificatore per cuffie con DAC USB da datasheet, ispezione della scheda e comportamento sotto Windows, con i fatti osservati tenuti separati dalle ipotesi. Corregge quattro assunzioni errate di una bozza precedente e chiude con procedure di misura e un modello SPICE.
