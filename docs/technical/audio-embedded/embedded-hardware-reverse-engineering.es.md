# Sistemas embebidos, hardware e ingeniería inversa

Mi base en hardware viene de la ingeniería electrónica: mi trabajo de fin de grado midió la deriva del reloj de una placa Arduino y de una STM32 frente al tiempo GPS, con firmware sobre Contiki OS y la HAL de STM. Desde entonces trabajo con hardware como actividad personal, no como profesión.

Los proyectos son de tres tipos. Leo y restauro datos en dispositivos de consumo, como cartuchos y consolas de juegos, con procedimientos documentados. Hago ingeniería inversa de un amplificador de auriculares comercial a partir de hojas de datos, fotografías de la placa y comportamiento observado, con una línea explícita entre lo observado y lo hipotético. Monto y documento cadenas de captura y personalizaciones de dispositivos, como una cadena para digitalizar VHS y un teléfono con sistema operativo alternativo. En un proyecto de grupo también realicé un controlador gestual vestible con micro:bit. No he diseñado placas ni escrito firmware de producción.

## Herramientas y tecnologías

Arduino, STM32 (HAL), Contiki OS, BBC micro:bit, C++, Python, pySerial, SPICE, LaTeX (circuitikz), ADB, LineageOS, OBS Studio, FreeCAD, Akabak, Web Bluetooth, MATLAB.

## Dónde se ve

### Proyectos personales

- [analog-to-digital-VHS-converter](https://alesop95.github.io/projects/es/personal/analog-to-digital-vhs-converter/) (06/2026, en pausa): Una cadena de captura documentada desde un vídeo VHS, con adaptador compuesto y capturadora USB, hasta OBS Studio, con un máster de conservación que mantiene ambos campos entrelazados. Se comprobó con una captura de prueba; falta la primera captura máster.
- [gps-time-synchronization-arduino-stm32](https://alesop95.github.io/projects/es/personal/gps-time-synchronization-arduino-stm32/) (2017, finalizado): Trabajo de fin de grado: sketch de Arduino y firmware STM32 sobre Contiki OS y HAL que leen tramas GPS, más un logger en Python. En unas cuatro horas el Arduino derivó unos 5 segundos y el RTC del STM32 unos 1,6. Autor único.
- [retrogame-mod-pok-dev](https://alesop95.github.io/projects/es/personal/retrogame-mod-pok-dev/) (08/2026 - en curso): Investigación y procedimientos para leer, verificar y transformar datos entre consolas y generaciones: volcado de cartuchos, sustitución de la batería, protocolo del cable Link, modding de consolas. Ejecuto los procedimientos en mi propio hardware y decido el alcance. Autor único, proyecto aún activo.
- [sony-xperia-1-III-customization](https://alesop95.github.io/projects/es/personal/sony-xperia-1-iii-customization/) (2025, en pausa): Runbooks y scripts para personalizar un teléfono con un sistema operativo alternativo: comprobaciones previas, instalación de APK por lotes mediante ADB y el esqueleto de un módulo Magisk. Es configuración de dispositivo y documentación, no desarrollo de firmware. Parado; autor único.
- [diy-2way-monitors-home](https://alesop95.github.io/projects/es/personal/diy-2way-monitors-home/) (06/2026 - en curso): Diseño de un altavoz de dos vías con herramientas de simulación y CAD paramétrico. Es solo trabajo de diseño: ningún driver comprado, ningún recinto construido y la fase física suspendida. Autor único.
- [gesture_glove_harmonizer](https://alesop95.github.io/projects/es/personal/gesture-glove-harmonizer/) (03/2019 - 08/2019, finalizado): Un BBC micro:bit llevado como guante envía el roll y el pitch de la mano al navegador por Bluetooth Low Energy para elegir el intervalo del armónico. Proyecto de grupo con un coautor; el repositorio no separa mi parte.
- [rodrainaudio-reverse-eng](https://alesop95.github.io/projects/es/personal/rodrainaudio-reverse-eng/) (12/2025 - 06/2026, en pausa): Ingeniería inversa de un amplificador de auriculares con DAC USB a partir de hojas de datos, inspección de la placa y comportamiento bajo Windows, separando hechos e hipótesis. Corrige cuatro suposiciones erróneas de un borrador y termina con procedimientos de medición y un modelo SPICE.
