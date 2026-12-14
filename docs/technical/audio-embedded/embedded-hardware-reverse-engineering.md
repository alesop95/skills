# Embedded Systems, Hardware & Reverse Engineering

My hardware background comes from electronic engineering: my bachelor's thesis measured the clock drift of an Arduino and an STM32 board against GPS time, with firmware on Contiki OS and the STM HAL. Since then I have worked on hardware as a personal activity, not as a profession.

The projects are of three kinds. I read and repair data on consumer devices, such as game cartridges and consoles, with documented procedures. I reverse engineer a commercial headphone amplifier from datasheets, board photos and observed behaviour, with an explicit line between what is observed and what is hypothesis. I assemble and document capture chains and device customizations, such as a VHS digitization chain and a phone with a custom operating system. I also designed a wearable gesture controller based on a micro:bit in a group project. I have not designed boards or written production firmware.

## Tools and technologies

Arduino, STM32 (HAL), Contiki OS, BBC micro:bit, C++, Python, pySerial, SPICE, LaTeX (circuitikz), ADB, LineageOS, OBS Studio, FreeCAD, Akabak, Web Bluetooth, MATLAB.

## Where it shows

### Personal projects

- [analog-to-digital-VHS-converter](https://alesop95.github.io/projects/en/personal/analog-to-digital-vhs-converter/) (06/2026, paused): A documented capture chain from a VCR through a composite adapter and a USB capture card to OBS Studio, with a preservation master that keeps both interlaced fields. Hardware, drivers and OBS were checked with a test capture; the first master capture is still missing.
- [gps-time-synchronization-arduino-stm32](https://alesop95.github.io/projects/en/personal/gps-time-synchronization-arduino-stm32/) (2017, completed): Bachelor's thesis: Arduino sketch and STM32 firmware on Contiki OS and HAL reading GPS sentences, plus a Python logger. Over about four hours the Arduino drifted about 5 seconds and the STM32 hardware RTC about 1.6. Sole author.
- [retrogame-mod-pok-dev](https://alesop95.github.io/projects/en/personal/retrogame-mod-pok-dev/) (08/2026 - ongoing): Research and procedures to read, verify and transform data between consoles and generations: cartridge dumping, battery replacement, link cable protocol, console modding. I run the procedures on my own hardware and decide the scope. Sole author, project still active.
- [sony-xperia-1-III-customization](https://alesop95.github.io/projects/en/personal/sony-xperia-1-iii-customization/) (2025, paused): Runbooks and scripts for customizing a phone with an alternative operating system: preflight checks, batch APK installation over ADB and the skeleton of a Magisk module. It is device configuration and documentation, not firmware development. On hold; sole author.
- [diy-2way-monitors-home](https://alesop95.github.io/projects/en/personal/diy-2way-monitors-home/) (06/2026 - ongoing): Design of a two-way loudspeaker with simulation and parametric CAD tools. It is design work only: no driver bought, no cabinet built, and the physical stage is suspended. Sole author.
- [gesture_glove_harmonizer](https://alesop95.github.io/projects/en/personal/gesture-glove-harmonizer/) (03/2019 - 08/2019, completed): A BBC micro:bit worn as a glove sends hand roll and pitch to the browser over Bluetooth Low Energy to choose the harmonic interval. A group project with a co-author; the repository does not separate my share.
- [rodrainaudio-reverse-eng](https://alesop95.github.io/projects/en/personal/rodrainaudio-reverse-eng/) (12/2025 - 06/2026, paused): Reverse engineering of a headphone amplifier with a USB DAC from datasheets, board inspection and behaviour under Windows, with observed facts kept apart from hypotheses. It corrects four wrong assumptions of an earlier draft and ends with measurement procedures and a SPICE model.
