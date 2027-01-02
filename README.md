English | [Polski](README.pl.md)

<a href="https://hapole0n.github.io">
<picture>
  <source srcset="assets/header.avif" type="image/avif">
  <img src="assets/header.webp" width="840" alt="A desktop from 1995. A cursor opens films of projects and hackathons one after another, next to them a page with the name Oleh Kropyva and a photo of the same event.">
</picture>
</a>

I build hardware, robots and the software that runs them. I am a master's student at Lublin University of Technology and I lead the student research group PRIvE. Alongside my studies I repaired car electronics for four years. In 2026 I went to nine hackathons and founded DDDS, a system that finds small drones by their sound.

Mail: [mail@kropyva.com](mailto:mail@kropyva.com)

The desktop above is a film. The one on **[hapole0n.github.io](https://hapole0n.github.io)** works: type a secret and watch a power attack read it back, drive a motor, look for a drone with four microphones, move a robot arm.

## Start here

<!-- cards:start -->
<p align="center">
<a href="https://github.com/hapole0n/bcm-can-stand"><img src="assets/cards/bcm-can-stand.en.webp" width="400" alt="BCM stand: the switches of the stand are pressed, then an oscilloscope shows a CAN frame"></a>
<a href="https://github.com/hapole0n/aes128-power-attack"><img src="assets/cards/aes128-power-attack.en.webp" width="400" alt="AES power attack: 256 guesses for a key byte, the right one stands out"></a>
<a href="https://github.com/hapole0n/bus-lock"><img src="assets/cards/bus-lock.en.webp" width="400" alt="Bus Lock: signals on a scope and four locks that open one after another"></a>
<a href="https://github.com/hapole0n/npz-zmiany-skorne"><img src="assets/cards/npz-zmiany-skorne.en.webp" width="400" alt="Skin lesions: borders between five classes move while features are added"></a>
<a href="https://github.com/hapole0n/trashdrop"><img src="assets/cards/trashdrop.en.webp" width="400" alt="TrashDrop: a hand seen through smart glasses, then two robot arms"></a>
<a href="https://github.com/hapole0n/ddds"><img src="assets/cards/ddds.en.webp" width="400" alt="DDDS: a radar on a laptop turns from blue to magenta when a drone is heard"></a>
</p>
<!-- cards:end -->

The <!-- repo:bcm-can-stand -->[BCM stand](https://github.com/hapole0n/bcm-can-stand)<!-- /repo --> is my engineering thesis: a body control module from an Opel Astra J, its lamps, its switches and its two CAN buses on one board. The hard part was waking the module up without the car. The stand is at the university now and students learn on it.

The <!-- repo:aes128-power-attack -->[AES attack](https://github.com/hapole0n/aes128-power-attack)<!-- /repo --> starts from a cipher core in Verilog. Its simulated power use is enough to calculate the secret key. A second, masked core is there to stop exactly this.

## Work

| When | Where | What I did |
|---|---|---|
| 10.2022 to 10.2026 | SAHIB, Lublin | part-time, diagnostics and repair of car electronics |
| 07.2026 to 10.2026 | Toyota Auto Park, Lublin | diagnostics and repair of car electrics, hybrids |
| summer 2025 | CRH Żagiel Auto (Škoda), Lublin | internship in the workshop of a dealer |
| 10.2024 to 11.2024 | PZL-Świdnik | internship, design work in CATIA |
| summer 2024 | Volvo Trucks, Kalinówka | internship, board level repair of control units |

**Studies:** first degree in engineering (inżynier, comparable to a BSc), 2022 to 2026, and since March 2026 master's studies in Engineering Applications of Computer Science in Electrical Engineering, both at Lublin University of Technology. Master's thesis: a Galaxea A1X robot arm controlled by a VLM and by a VLA, and a comparison of the two, together with Dmytro Verheles.

## What I work with

| | |
|---|---|
| Languages | Python, C, C++, C#, Java, TypeScript, Verilog, MATLAB, LaTeX |
| Buses | CAN, GMLAN, UART, SPI, Modbus RTU |
| Car diagnostics | Launch, Toyota Techstream, ODIS, Volvo Tech Tool, oscilloscope |
| Simulink and CAD | motor models, controllers, signals, code for TI boards; parts and drawings in CATIA and Inventor |
| Boards | Raspberry Pi 5, TI LaunchPad (C2000), AVR, soldering, board repair |
| Robots | SO-101 and reBot arms, Snap Spectacles, Galaxea A1X |
| Data | NumPy, scikit-learn, OpenCV |
| Web and the rest | React, NestJS, PostgreSQL, Linux, Docker, GitHub Actions |
| Used in coursework | Siemens S7-1200 with TIA Portal, Vivado, Ansys Maxwell |

## Hackathons in 2026

| Place | Event | What we built | City | Date | Team |
|---|---|---|---|---|---|
| **2nd** of 16 | Detect and Defend | <!-- repo:ddds -->[DDDS](https://github.com/hapole0n/ddds)<!-- /repo -->, a drone heard by microphones | Rzeszów | 6-8.03 | Oleh Kropyva, Denys Kril, Karol Skroban |
| took part | EUDIS Defence Hackathon | DDDS, with a simulation of the map | Kraków | 26-28.03 | Oleh Kropyva, Denys Kril, Ihor Paukov, Aleks Nowacki |
| **5th** of 21 | CASSINI, Space for Water | [Municipal Water Disaster Copilot](https://github.com/hapole0n/flood-copilot): where more flood retention is needed first ([film](https://www.youtube.com/watch?v=VRYYEZ5DVx0)) | Wrocław | 24-26.04 | Irrigator: Oleh Kropyva, Dmytro Verheles, Ihor Paukov, Vladyslav Mytrofanov |
| took part | Hackology II | [ShelfSight](https://github.com/hapole0n/shelfsight), products on photos of shop shelves | Lublin | weekend of 23.05 | Oleh Kropyva, Dmytro Verheles |
| **2nd** place | Drone Innovation Hackathon 2, counter-UAS challenge | AeroRozum Detect, small drones found on video | Tampere | 9-11.06 | DDDS joined the team AeroRozum: Oleh Kropyva, Dmytro Verheles, Illia Lipsha, Yehor Tereshchenko, Vladyslav Stadnichuk |
| took part | European Defense Tech Hackathon | Joint work with the team AeroRozum | Warsaw | 19-21.06 | with AeroRozum, 3D design by Kateryna Zinchuk |
| **4th** of 20 | Alien Bazaar | [TrashDrop](https://github.com/hapole0n/trashdrop), robot arms that sort trash | Warsaw | 25-27.09 | Oleh Kropyva, Dmytro Verheles, Ihor Paukov, Valerii Prykhodzhenko, Vladyslav Mytrofanov |
| took part | HackNation | [KROPKA](https://github.com/hapole0n/hacknation_2026_bydgoszcz_cebularz_team), finds who published a crypto address | Bydgoszcz | 21-22.11 | solo |
| took part | Ho Ho Hack | Protection that keeps the AI agents of online shops from leaking API keys | Warsaw | 12.12 | with a team |

I was the captain of my team every time. In Tampere two teams joined forces, and I was captain of the DDDS part. At HackNation the captain had a team of one and no complaints were filed.

My part: in Wrocław the map, the data, code, slides and the film. In Lublin the idea, code and the talk. In Tampere the sound of the drones and the talk. At Alien Bazaar the glasses, the assembly and the tuning of the arms.

<p align="center">
<img src="assets/gallery/01_pitch.webp" width="268" alt="Rzeszów: Oleh with a microphone during the pitch">
<img src="assets/gallery/02_2am.webp" width="268" alt="Rzeszów, two in the morning: Oleh smiles and draws a smiley on paper">
<img src="assets/gallery/03_capybara.webp" width="268" alt="Kraków: the plush capybara of the team with a note">
<img src="assets/gallery/04_yellow.webp" width="268" alt="Kraków: Oleh at a laptop covered with stickers">
<img src="assets/gallery/05_interview.webp" width="268" alt="Wrocław: an interview, Oleh holds the capybara">
<img src="assets/gallery/06_fifth.webp" width="268" alt="Wrocław: the team on the stage with the organisers">
<img src="assets/gallery/07_inventory.webp" width="268" alt="Wrocław: the capybara on a table full of cans">
<img src="assets/gallery/08_arena.webp" width="268" alt="Tampere: the detector finds a small drone in Nokia Arena">
<img src="assets/gallery/09_award.webp" width="268" alt="Tampere: the award for the second place">
<img src="assets/gallery/10_warsaw.webp" width="268" alt="Warsaw: Kateryna and Oleh in front of the screen of EDTH">
<img src="assets/gallery/11_humanoid.webp" width="268" alt="Warsaw: Oleh reaches out to a humanoid robot">
<img src="assets/gallery/12_walk.webp" width="268" alt="Warsaw: a humanoid robot walks in a garden">
<img src="assets/gallery/13_stage.webp" width="268" alt="Bydgoszcz: Oleh at the lectern of HackNation">
<img src="assets/gallery/14_hall.webp" width="268" alt="Bydgoszcz: the full hall of HackNation in red light">
<img src="assets/gallery/15_mascot.webp" width="268" alt="Bydgoszcz: Oleh with the mascot of the event">
</p>

The capybara belongs to the team. It was in Kraków and in Wrocław, attended one interview and has not written a line of code.

<sub>Photos: European Defense Tech Hub (pitch.jpg), CASSINI Hackathon Wrocław (interview.jpg), Ultrahack (2nd_place.jpg). Photos by all three are also in the header. The rest: our teams.</sub>

**Coverage:** the faculty on [Rzeszów](https://weii.pollub.pl/aktualnosci/hackathon-okiem-studentow-weii-851.html) and on [Wrocław](https://weii.pollub.pl/aktualnosci/cassini-hackathons-space-for-water-we-wroclawiu-884.html), the [city of Wrocław](https://www.wroclaw.pl/przedsiebiorczy-wroclaw/we-wroclawiu-ruszyl-cassini-hackathon-stworza-innowacyjne-rozwiazania-dla-przyszlosci) with a quote from me (all in Polish).

## DDDS

<p align="center">
<picture>
  <source srcset="assets/ddds/post.avif" type="image/avif">
  <img src="assets/ddds/post.webp" width="804" alt="3D model of the planned DDDS post in a foggy field: a tripod, a box, a solar panel and four microphones on arms. A drone flies past">
</picture>
</p>

<sub>3d_model.avi: a listening post that is planned and not built yet. Kateryna Zinchuk made the 3D design of the post for EDTH in Warsaw in June 2026. The model in this film was made in Blender in December 2026, after the blueprint by Ihor Paukov from April 2026.</sub>

<p align="center">
<img src="assets/ddds/sound.webp" width="400" alt="Kraków: a live spectrogram of the sound on a laptop">
<img src="assets/ddds/map.webp" width="400" alt="Kraków: a simulation of the DDDS map on a laptop, the drones on it are invented">
</p>

<sub>spectrogram.avi: a live spectrogram of the sound. simulation.avi: a simulation of the map, the drones on it are invented.</sub>

DDDS, the <!-- repo:ddds -->[Distributed Drone Detection System](https://github.com/hapole0n/ddds)<!-- /repo -->, listens for small drones that fly low. Shown live so far, on a laptop with 4 to 8 external microphones: a neural network tells the sound of a drone from the wind, a car or a generator, the system gives the direction, and the result is shown on a radar and on a map. In Kraków the nodes and drones on the map were simulated. Cheap listening posts that talk to each other without the internet are planned, not built.

DDDS is my idea, and friends come to hackathons with me and help with everything. The code is not public, I keep it for the product. The [repository](https://github.com/hapole0n/ddds) has photos, results and a small teaching demo with code of its own. The team is Dmytro Verheles and me. We are looking for people in sound and neural networks, circuit boards and C/C++ firmware, and for investors: [mail@kropyva.com](mailto:mail@kropyva.com).

## Book and talks

<p align="center">
<img src="assets/gallery/energetics.webp" width="400" alt="Oleh at the lectern of the ENERGETICS trade fair">
<img src="assets/gallery/book.png" width="400" alt="The book: Problemy Współczesnej Inżynierii, KAPRINT 2025">
</p>

- **Chapter, 2025.** S. M. Słupski, O. Kropyva, S. Metelska, V. Yurevich, D. Czerw: *Alternatywna metoda diagnostyczna wykorzystująca moduły pokładowe jako miejsce niezbędnych parametrów eksploatacyjnych w przypadku trudnych usterek w samochodach*. In: *Problemy Współczesnej Inżynierii: wybrane zagadnienia z zakresu elektrotechniki stosowanej*, Lublin: Wydawnictwo KAPRINT, pp. 75-82, ISBN 978-83-943382-4-4 ([record](https://pub.pollub.pl/publication/34833/)). The control units of a car already measure a lot. We read them to find faults that the usual methods miss, on real cars, Ford and Tesla.
- **Speaker, ENERGETICS trade fair**, Lublin, 18-20.11.2025.
- **Talk, XV Symposium SNEiI**, Lublin, 10.04.2025: how AI came into car diagnostics, with Launch testers as the example. With Valeryia Yurevich and Sofiia Metelska.

## PRIvE

<p align="center">
<img src="assets/gallery/prive_1.webp" width="268" alt="PRIvE at a car fair in 2023, group photo with balloons">
<img src="assets/gallery/prive_2.webp" width="268" alt="PRIvE at a car fair in 2023, the stand with testers">
<img src="assets/gallery/prive_3.webp" width="268" alt="PRIvE at a car fair in 2023, work at a black Ford">
</p>

PRIvE is the student research group for automotive and consumer electronics at our faculty, and I have been its president since October 2024 (a member since 2023). I lead the meetings, recruit people, teach car diagnostics and organise trips, also to trade fairs, where the yellow T-shirt is hard to miss. The faculty [wrote about us](https://weii.pollub.pl/aktualnosci/aktywni-studenci-w-kole-naukowym-elektroniki-samochodowej-i-uzytkowej-prive-619.html) in 2023, in Polish.

<sub>Photos: PRIvE, WEiI Politechnika Lubelska.</sub>

## More projects

A click opens a group. The same list with pictures, a search field and a filter by language is in the window [Projects](https://hapole0n.github.io/#projects) of my page.

<!-- projects:start -->
<details>
<summary><b>The projects from the cards, with results</b> (6)</summary>

- [bcm-can-stand](https://github.com/hapole0n/bcm-can-stand): A car control module on a board, lamps and two CAN buses. *2 live CAN buses, 12 lamps, 8 faults*
- [aes128-power-attack](https://github.com/hapole0n/aes128-power-attack): A cipher core gives away its key through its power use. *whole key from 500 simulated traces without noise (600 with noise 2), masked core checked with 1 million*
- [bus-lock](https://github.com/hapole0n/bus-lock): A lock with four levels, opened by reading voltages. *2,400 of 2,400 random locks opened, 448 tests*
- [npz-zmiany-skorne](https://github.com/hapole0n/npz-zmiany-skorne): Skin lesions told apart by texture, partly by the camera. *43.1% on the test set, 33.1% on an unseen source*
- [trashdrop](https://github.com/hapole0n/trashdrop): Pinch the air, and a robot arm follows your hand. *4th place of 20 teams, 486 tests*
- [ddds](https://github.com/hapole0n/ddds): Finds small drones by the sound of their propellers. *2nd of 16 in Rzeszów, 2nd place in Tampere, counter-UAS challenge*

</details>
<details>
<summary><b>Hardware and robots</b> (2)</summary>

- [a1x-mac-driver](https://github.com/hapole0n/a1x-mac-driver): A robot arm on a Mac, without ROS, in simulation so far. *stops 55 ms after the cable is pulled (simulated), 279 tests*
- [shearing-machine-3d](https://github.com/hapole0n/shearing-machine-3d): A shear for sheet metal that could not cut, now it can. *177 N at the handle cut 1.5 mm of aluminium, calculated*

</details>
<details>
<summary><b>Machine learning and vision</b> (6)</summary>

- [flood-copilot](https://github.com/hapole0n/flood-copilot): Which place on a river should get flood storage first. *5th place of 21 teams, the best site stays first in 73 of 100 trials*
- [football-offside](https://github.com/hapole0n/football-offside): The offside line, with its error in centimetres. *0.17% wrong decisions in 10 000 simulated situations with given boxes*
- [npz-tekstury-kylberg](https://github.com/hapole0n/npz-tekstury-kylberg): Ten materials named by their texture. *98.8% on unseen photos, 16.7% on a second dataset*
- [shelfsight](https://github.com/hapole0n/shelfsight): Finds products and gaps on photos of shop shelves. *mAP 94.5% on 40 synthetic photos*
- [machine-learning-labs](https://github.com/hapole0n/machine-learning-labs): Six labs measured again, with stricter tests. *100% in the lab, 96.3% over 2000 splits*
- [sunspots](https://github.com/hapole0n/sunspots): The Sun since 1749, and its next five years. *error 24.6, mean cycle 33.2, a method from 1949 24.8*

</details>
<details>
<summary><b>Electronics and signals</b> (6)</summary>

- [motor-control-labs](https://github.com/hapole0n/motor-control-labs): A DC motor that starts without passing its speed. *100 rad/s in 0.13 s, at most 30 A*
- [avr-evb-labs](https://github.com/hapole0n/avr-evb-labs): Three programs for an ATmega32, tested on a simulated board. *period right up to 650 kHz instead of 50 kHz, 86 tests*
- [spark-plug-fem](https://github.com/hapole0n/spark-plug-fem): A spark plug warms up in finite elements. *15.0 kV for a gap of 1 mm, 654 C at the tip (calculated)*
- [tesla-coil](https://github.com/hapole0n/tesla-coil): One transistor lights a tube without wires. *4.4 kV at 3.2 MHz from 5 V in the simulation, 0.24% from ngspice*
- [dsp-labs](https://github.com/hapole0n/dsp-labs): Seven lab reports of 2024, checked by experiment. *39 statements of 2024 checked: 12 right, 11 partly, 16 wrong*
- [plc-two-tanks](https://github.com/hapole0n/plc-two-tanks): A PLC program from class and two tanks of water. *no overflow with any single lying sensor*

</details>
<details>
<summary><b>Buildings and power</b> (6)</summary>

- [electrical-installation-toolkit](https://github.com/hapole0n/electrical-installation-toolkit): What a fault does before the breaker opens. *breaker 17 s, residual current device 22 ms*
- [accessible-service-centre](https://github.com/hapole0n/accessible-service-centre): Installations of a service centre for everybody. *6 of 35 checks in June, 34 now*
- [cctv-planner](https://github.com/hapole0n/cctv-planner): Finds places for cameras and shows the blind corners. *blind floor 24.5 to 7.6 m²*
- [iot-home-lab](https://github.com/hapole0n/iot-home-lab): Finds rules of a smart home that contradict each other. *lamp on for 1 s or 23.5 h*
- [radio-433-lab](https://github.com/hapole0n/radio-433-lab): One press of a button, 24 bits on the air, one lamp. *95% of the presses at 6.9 dB, first good frame 8.0 dB*
- [zigbee-button-lab](https://github.com/hapole0n/zigbee-button-lab): A lamp is switched off and a button stops working. *light again after 0.72 s, 4.7 s (one press every 2 s) or never, simulated*

</details>
<details>
<summary><b>Security</b> (2)</summary>

- [hacknation_2026_bydgoszcz_cebularz_team](https://github.com/hapole0n/hacknation_2026_bydgoszcz_cebularz_team): Who stands behind a crypto address, from public sources. *10 addresses in the demo case, 3 linked at 95 or more, 533 tests*
- [cbsa_2026_docker_lab_pollub](https://github.com/hapole0n/cbsa_2026_docker_lab_pollub): A vulnerable machine, a scanner and 601 results. *601 results, 55 sure ones in the file, 12 repairs*

</details>
<details>
<summary><b>Games and tools</b> (4)</summary>

- [petryk](https://github.com/hapole0n/petryk): A pixel hare in the taskbar that hears its name. *237 of 320 calls heard, 2 false alarms in 2 hours*
- [telegram-lamp-bot](https://github.com/hapole0n/telegram-lamp-bot): Write to a lamp in Telegram. *300 of 300 orders answered once while a third of the requests failed, 306 tests*
- [java-swing-games](https://github.com/hapole0n/java-swing-games): Five Java programs on one desktop, each can play itself. *50.1% of plain shuffles cannot be solved, 62 tests*
- [readme-check](https://github.com/hapole0n/readme-check): Shows a README like GitHub and finds what is broken. *330 findings in 49 public repositories, 3 false alarms*

</details>
<details>
<summary><b>Design and texts</b> (4)</summary>

- [beamer-theme-desktop95](https://github.com/hapole0n/beamer-theme-desktop95): A LaTeX theme that turns slides into a desktop from 1995. *53 icons, 4 colour schemes, three LaTeX engines*
- [car-diagnostics-papers](https://github.com/hapole0n/car-diagnostics-papers): Two papers, a talk and a test of one sentence. *drift seen in the fuel trims at 9%, in the sensor itself at 16% (simulated)*
- [desktop95-films](https://github.com/hapole0n/desktop95-films): Films of a 1995 desktop for a README, from one YAML file. *10 s of film in 87 kB, without loss*
- [desktop95-web](https://github.com/hapole0n/desktop95-web): A desktop from 1995 for the browser, in two files. *a window in 19 lines of HTML*

</details>
<!-- projects:end -->

## Staff of this desktop

<img src="assets/icons/cebularz.png" width="32" alt="Icon of a cebularz"> **Cebularz.** A flatbread with onion from Lublin. My display name and my Start button.

<img src="assets/icons/capybara.png" width="32" alt="Icon of a capybara"> **Capybara.** Public relations. See interview.jpg.

<img src="assets/icons/hare.png" width="32" alt="Icon of a hare"> **Petryk.** A pixel hare that lives in the taskbar of my laptop and reacts to its name. Carrots are not supported.

## Contact

[mail@kropyva.com](mailto:mail@kropyva.com) | [LinkedIn](https://www.linkedin.com/in/oleh-kropyva/) | [kropyva.com](https://kropyva.com)

<sub>Texts, films and photos: mine and my teams', all rights reserved. Photos with a credit belong to their authors.</sub>
