# Audio, Acoustics & DSP

My background is in electronic engineering (bachelor's) and telecommunications engineering (master's), with a master's thesis on predicting how a loudspeaker is perceived from objective measurements. In a music production course I did sound design and audio post-production for a TV spot, and I built a VST3 plugin and a browser synthesizer in group projects.

Today audio is a personal interest, not my job. I am designing a pair of two-way studio monitors for a room that cannot be treated: the room model, the electroacoustic simulation and the DSP tooling exist, but no measurement or construction has been done yet. I also wrote tools that analyse the audio path of a phone and a local transcription tool built on existing speech models, and I documented the reverse engineering of a headphone amplifier with a USB DAC. I have not worked on audio in a professional setting.

## Tools and technologies

MATLAB, REW, GNU Octave (MATAA), VituixCAD, Akabak, CamillaDSP, JUCE, C++, Web Audio API, Reaper (OSC), Python (SciPy), WhisperX, ffmpeg, SPICE, Ardour, FreeCAD.

## Where it shows

### Personal projects

- [diy-2way-monitors-home](https://alesop95.github.io/projects/en/personal/diy-2way-monitors-home/) (06/2026 - ongoing): Design of a two-way studio monitor starting from the room: measurement, geometric model, simulation and crossover tools, with the target response declared in advance. The work is at design stage: no measurement taken, no driver bought, physical work suspended. Sole author.
- [feature-based_characterization_loudspeakers](https://alesop95.github.io/projects/en/personal/feature-based-characterization-loudspeakers/) (01/2020 - 02/2020, completed): Master's thesis: a controlled listening test with fifteen listeners, switching between loudspeakers driven from Reaper over OSC, and thirteen spectral features per driver from anechoic and distortion measurements. I wrote the test interface, the processing and the statistics.
- [gesture_glove_harmonizer](https://alesop95.github.io/projects/en/personal/gesture-glove-harmonizer/) (03/2019 - 08/2019, completed): A web app that adds harmonics to a MIDI keyboard, synthesised in the browser with Web Audio oscillators. A MATLAB script analysed real instrument samples to decide how many harmonics each timbre needs. A group project with a co-author; my share is not separated.
- [harmonic-tension-vst3](https://alesop95.github.io/projects/en/personal/harmonic-tension-vst3/) (03/2019 - 08/2019, completed): A VST3 plugin in C++ with JUCE that analyses incoming MIDI in real time and computes harmonic tension with the Spiral Array Model, tried live at a festival in 2019. Built by students with another person; the repository does not separate my share.
- [rodrainaudio-reverse-eng](https://alesop95.github.io/projects/en/personal/rodrainaudio-reverse-eng/) (12/2025 - 06/2026, paused): A LaTeX report on the signal path of a cheap headphone amplifier with a USB DAC, rebuilt from datasheets, board photos and observed behaviour. It keeps observation apart from hypothesis, corrects four wrong assumptions of an earlier draft and proposes a SPICE model.
- [local-audio-transcriptor](https://alesop95.github.io/projects/en/personal/local-audio-transcriptor/) (06/2026 - 10/2026, paused): An offline tool that transcribes audio and video with WhisperX, with voice activity detection, optional speaker diarization and bilingual subtitles. It builds on existing speech models: the work is the pipeline around them, not DSP I designed. On hold; sole developer.
- [sony-xperia-1-III-customization](https://alesop95.github.io/projects/en/personal/sony-xperia-1-iii-customization/) (2025, paused): Three Python scripts for the audio path of a phone: spectral audit of high-resolution files, benchmark calculation and comparison of tracks against a reference master. A small part of a documentation project; there is no audio runbook yet.

### Studies

- [Nonlinear devices in guitar speakers](https://alesop95.github.io/projects/en/academic/nonlinear-devices-guitar-speakers/) (01/2021 - 05/2021): A university project on nonlinear devices and guitar speakers using Volterra series and exponential sweeps. A classmate conducted it and took the exam; I contributed bibliographic study and help with the implementation, not the leadership of the work.
