# Audio, acústica y DSP

Mi formación es en ingeniería electrónica (grado) e ingeniería de telecomunicaciones (máster), con una tesis de máster sobre la predicción de cómo se percibe un altavoz a partir de medidas objetivas. En un curso de música hice diseño sonoro y postproducción de audio de un anuncio de televisión, y en proyectos de grupo realicé un plugin VST3 y un sintetizador en el navegador.

Hoy el audio es un interés personal, no mi trabajo. Estoy diseñando un par de monitores de estudio de dos vías para una sala que no se puede tratar: el modelo de la sala, la simulación electroacústica y las herramientas de DSP existen, pero aún no se ha hecho ninguna medición ni construcción. También escribí herramientas que analizan la ruta de audio de un teléfono y una herramienta de transcripción local basada en modelos de voz existentes, y documenté la ingeniería inversa de un amplificador de auriculares con DAC USB. No he trabajado con audio.

## Herramientas y tecnologías

MATLAB, REW, GNU Octave (MATAA), VituixCAD, Akabak, CamillaDSP, JUCE, C++, Web Audio API, Reaper (OSC), Python (SciPy), WhisperX, ffmpeg, SPICE, Ardour, FreeCAD.

## Dónde se ve

### Proyectos personales

- [diy-2way-monitors-home](https://alesop95.github.io/projects/es/personal/diy-2way-monitors-home/) (06/2026 - en curso): Diseño de un monitor de estudio de dos vías a partir de la sala: medición, modelo geométrico, simulación y filtro de cruce, con la respuesta objetivo declarada de antemano. Trabajo de diseño: ninguna medición hecha, ningún driver comprado, parte física suspendida. Autor único.
- [feature-based_characterization_loudspeakers](https://alesop95.github.io/projects/es/personal/feature-based-characterization-loudspeakers/) (01/2020 - 02/2020, finalizado): Tesis de máster: una prueba de escucha controlada con quince oyentes, con conmutación entre altavoces controlada desde Reaper por OSC, y trece descriptores espectrales por driver a partir de medidas anecoicas y de distorsión. Escribí la interfaz de prueba, el procesamiento y la estadística.
- [gesture_glove_harmonizer](https://alesop95.github.io/projects/es/personal/gesture-glove-harmonizer/) (03/2019 - 08/2019, finalizado): Una aplicación web que añade armónicos a un teclado MIDI, sintetizados en el navegador con osciladores de Web Audio. Un script de MATLAB analizó muestras de instrumentos reales para decidir cuántos armónicos usar. Proyecto de grupo con un coautor; mi parte no está separada.
- [harmonic-tension-vst3](https://alesop95.github.io/projects/es/personal/harmonic-tension-vst3/) (03/2019 - 08/2019, finalizado): Un plugin VST3 en C++ con JUCE que analiza el MIDI en tiempo real y calcula la tensión armónica con el Spiral Array Model, probado en directo en un festival en 2019. Realizado por estudiantes con otra persona; mi parte no está separada.
- [rodrainaudio-reverse-eng](https://alesop95.github.io/projects/es/personal/rodrainaudio-reverse-eng/) (12/2025 - 06/2026, en pausa): Un informe en LaTeX sobre la ruta de señal de un amplificador de auriculares económico con DAC USB, reconstruida con hojas de datos, fotos y comportamiento observado. Separa observación e hipótesis, corrige cuatro suposiciones erróneas de un borrador y propone un modelo SPICE.
- [local-audio-transcriptor](https://alesop95.github.io/projects/es/personal/local-audio-transcriptor/) (06/2026 - 10/2026, en pausa): Una herramienta sin conexión que transcribe audio y vídeo con WhisperX, con detección de actividad de voz, diarización opcional y subtítulos bilingües. Se apoya en modelos de voz existentes: el trabajo es la pipeline que los rodea, no DSP diseñado por mí. Parado; único desarrollador.
- [sony-xperia-1-III-customization](https://alesop95.github.io/projects/es/personal/sony-xperia-1-iii-customization/) (2025, en pausa): Tres scripts de Python para la ruta de audio de un teléfono: auditoría espectral de archivos de alta resolución, cálculo de benchmarks y comparación de pistas con un máster. Parte pequeña de un proyecto de documentación; el runbook de audio aún no existe.

### Estudios

- [Dispositivos no lineales en altavoces de guitarra](https://alesop95.github.io/projects/es/academic/nonlinear-devices-guitar-speakers/) (01/2021 - 05/2021): Un proyecto universitario sobre dispositivos no lineales y altavoces de guitarra con series de Volterra y barridos exponenciales. Lo dirigió un compañero de curso, que hizo el examen; mi contribución fue el estudio bibliográfico y la ayuda con la implementación, no la dirección del trabajo.
