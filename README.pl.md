[English](README.md) | Polski

<a href="https://hapole0n.github.io">
<picture>
  <source srcset="assets/header.avif" type="image/avif">
  <img src="assets/header.webp" width="840" alt="Pulpit z 1995 roku. Kursor otwiera po kolei filmy z projektów i hackathonów, obok strona z nazwiskiem Oleh Kropyva i zdjęcie z tego samego wydarzenia.">
</picture>
</a>

Buduję sprzęt, roboty i oprogramowanie, które nimi steruje. Jestem na studiach magisterskich na Politechnice Lubelskiej i prowadzę koło naukowe PRIvE. Równolegle ze studiami przez cztery lata naprawiałem elektronikę samochodową. W 2026 roku byłem na dziewięciu hackathonach i założyłem DDDS, system, który znajduje małe drony po dźwięku.

E-mail: [mail@kropyva.com](mailto:mail@kropyva.com)

Pulpit u góry to film. Ten na stronie **[hapole0n.github.io](https://hapole0n.github.io)** działa: można wpisać sekret i patrzeć, jak atak odczytuje go z poboru prądu, sterować silnikiem, szukać drona czterema mikrofonami i ruszać ramieniem robota.

## Na początek

<!-- cards:start -->
<p align="center">
<a href="https://github.com/hapole0n/bcm-can-stand"><img src="assets/cards/bcm-can-stand.pl.webp" width="400" alt="Stanowisko BCM: przełączniki stanowiska, potem ramka CAN na oscyloskopie"></a>
<a href="https://github.com/hapole0n/aes128-power-attack"><img src="assets/cards/aes128-power-attack.pl.webp" width="400" alt="Atak na AES: 256 prób dla jednego bajtu klucza, właściwa się wyróżnia"></a>
<a href="https://github.com/hapole0n/bus-lock"><img src="assets/cards/bus-lock.pl.webp" width="400" alt="Bus Lock: sygnały na oscyloskopie i cztery zamki, które otwierają się po kolei"></a>
<a href="https://github.com/hapole0n/npz-zmiany-skorne"><img src="assets/cards/npz-zmiany-skorne.pl.webp" width="400" alt="Zmiany skórne: granice między pięcioma klasami przesuwają się z każdą nową cechą"></a>
<a href="https://github.com/hapole0n/trashdrop"><img src="assets/cards/trashdrop.pl.webp" width="400" alt="TrashDrop: dłoń widziana przez okulary, potem dwa ramiona robota"></a>
<a href="https://github.com/hapole0n/ddds"><img src="assets/cards/ddds.pl.webp" width="400" alt="DDDS: radar na laptopie zmienia kolor z niebieskiego na różowy, gdy słychać drona"></a>
</p>
<!-- cards:end -->

Moja praca inżynierska to <!-- repo:bcm-can-stand -->[stanowisko BCM](https://github.com/hapole0n/bcm-can-stand)<!-- /repo -->: moduł sterujący nadwoziem z Opla Astry J, jego lampy, przełączniki i dwie magistrale CAN na jednej płycie. Najtrudniej było obudzić moduł bez samochodu. Stanowisko stoi teraz na uczelni i uczą się na nim studenci.

W projekcie <!-- repo:aes128-power-attack -->[atak na AES](https://github.com/hapole0n/aes128-power-attack)<!-- /repo --> punktem wyjścia jest układ szyfrujący w Verilogu. Z symulacji jego poboru prądu da się obliczyć tajny klucz. Drugi układ, z maskowaniem, ma właśnie temu zapobiec.

## Praca

| Kiedy | Gdzie | Co robiłem |
|---|---|---|
| 10.2022 do 10.2026 | SAHIB, Lublin | w niepełnym wymiarze godzin, diagnostyka i naprawa elektroniki samochodowej |
| 07.2026 do 10.2026 | Toyota Auto Park, Lublin | diagnostyka i naprawa instalacji elektrycznych w samochodach, także w hybrydach |
| lato 2025 | CRH Żagiel Auto (Škoda), Lublin | praktyka w warsztacie dealera |
| 10.2024 do 11.2024 | PZL-Świdnik | praktyka, projektowanie w CATIA |
| lato 2024 | Volvo Trucks, Kalinówka | praktyka, naprawa płytek elektronicznych w sterownikach |

**Studia:** inżynierskie od 2022 do 2026 roku, a od marca 2026 magisterskie na specjalności Inżynierskie Zastosowania Informatyki w Elektrotechnice, jedne i drugie na Politechnice Lubelskiej. Praca magisterska: ramię Galaxea A1X sterowane przez VLM i przez VLA oraz porównanie obu sposobów, wspólnie z Dmytrem Verhelesem.

## Z czym pracuję

| | |
|---|---|
| Języki | Python, C, C++, C#, Java, TypeScript, Verilog, MATLAB, LaTeX |
| Magistrale | CAN, GMLAN, UART, SPI, Modbus RTU |
| Diagnostyka samochodów | Launch, Toyota Techstream, ODIS, Volvo Tech Tool, oscyloskop |
| Simulink i CAD | modele silników, regulatory, sygnały, kod na płytki TI; części i rysunki w CATIA i Inventorze |
| Płytki | Raspberry Pi 5, TI LaunchPad (C2000), AVR, lutowanie, naprawa płytek |
| Roboty | ramiona SO-101 i reBot, okulary Snap Spectacles, Galaxea A1X |
| Dane | NumPy, scikit-learn, OpenCV |
| Aplikacje i reszta | React, NestJS, PostgreSQL, Linux, Docker, GitHub Actions |
| Używane na zajęciach | Siemens S7-1200 z TIA Portal, Vivado, Ansys Maxwell |

## Hackathony w 2026 roku

| Miejsce | Wydarzenie | Co zrobiliśmy | Miasto | Data | Zespół |
|---|---|---|---|---|---|
| **2.** z 16 | Detect and Defend | <!-- repo:ddds -->[DDDS](https://github.com/hapole0n/ddds)<!-- /repo -->, mikrofony słyszą drona | Rzeszów | 6-8.03 | Oleh Kropyva, Denys Kril, Karol Skroban |
| udział | EUDIS Defence Hackathon | DDDS z symulacją mapy | Kraków | 26-28.03 | Oleh Kropyva, Denys Kril, Ihor Paukov, Aleks Nowacki |
| **5.** z 21 | CASSINI, Space for Water | [Municipal Water Disaster Copilot](https://github.com/hapole0n/flood-copilot): gdzie najpierw potrzeba większej retencji ([film](https://www.youtube.com/watch?v=VRYYEZ5DVx0)) | Wrocław | 24-26.04 | Irrigator: Oleh Kropyva, Dmytro Verheles, Ihor Paukov, Vladyslav Mytrofanov |
| udział | Hackology II | [ShelfSight](https://github.com/hapole0n/shelfsight), produkty na zdjęciach półek sklepowych | Lublin | weekend 23.05 | Oleh Kropyva, Dmytro Verheles |
| **2.** miejsce | Drone Innovation Hackathon 2, zadanie Counter UAS | AeroRozum Detect, małe drony wykrywane na filmie | Tampere | 9-11.06 | DDDS dołączyło do zespołu AeroRozum: Oleh Kropyva, Dmytro Verheles, Illia Lipsha, Yehor Tereshchenko, Vladyslav Stadnichuk |
| udział | European Defense Tech Hackathon | Wspólna praca z zespołem AeroRozum | Warszawa | 19-21.06 | z AeroRozum, projekt 3D: Kateryna Zinchuk |
| **4.** z 20 | Alien Bazaar | [TrashDrop](https://github.com/hapole0n/trashdrop), ramiona robotów, które sortują śmieci | Warszawa | 25-27.09 | Oleh Kropyva, Dmytro Verheles, Ihor Paukov, Valerii Prykhodzhenko, Vladyslav Mytrofanov |
| udział | HackNation | [KROPKA](https://github.com/hapole0n/hacknation_2026_bydgoszcz_cebularz_team), ustala, kto opublikował adres kryptowalutowy | Bydgoszcz | 21-22.11 | solo |
| udział | Ho Ho Hack | Ochrona, dzięki której agenci AI sklepów internetowych nie zdradzają kluczy API | Warszawa | 12.12 | z zespołem |

Za każdym razem byłem kapitanem swojego zespołu. W Tampere połączyły się dwa zespoły i tam byłem kapitanem DDDS. Na HackNation kapitan miał jednoosobowy zespół i nikt nie złożył skargi.

Moja część: we Wrocławiu mapa, dane, kod, prezentacja i film. W Lublinie pomysł, kod i wystąpienie. W Tampere dźwięk dronów i wystąpienie. Na Alien Bazaar okulary, montaż i strojenie ramion.

<p align="center">
<img src="assets/gallery/01_pitch.webp" width="268" alt="Rzeszów: Oleh z mikrofonem podczas prezentacji">
<img src="assets/gallery/02_2am.webp" width="268" alt="Rzeszów, druga w nocy: Oleh uśmiecha się i rysuje buźkę na kartce">
<img src="assets/gallery/03_capybara.webp" width="268" alt="Kraków: pluszowa kapibara zespołu z karteczką">
<img src="assets/gallery/04_yellow.webp" width="268" alt="Kraków: Oleh przy laptopie oklejonym naklejkami">
<img src="assets/gallery/05_interview.webp" width="268" alt="Wrocław: wywiad, Oleh trzyma kapibarę">
<img src="assets/gallery/06_fifth.webp" width="268" alt="Wrocław: zespół na scenie z organizatorami">
<img src="assets/gallery/07_inventory.webp" width="268" alt="Wrocław: kapibara na stole pełnym puszek">
<img src="assets/gallery/08_arena.webp" width="268" alt="Tampere: detektor znajduje małego drona w Nokia Arena">
<img src="assets/gallery/09_award.webp" width="268" alt="Tampere: nagroda za drugie miejsce">
<img src="assets/gallery/10_warsaw.webp" width="268" alt="Warszawa: Kateryna i Oleh przed ekranem EDTH">
<img src="assets/gallery/11_humanoid.webp" width="268" alt="Warszawa: Oleh wyciąga rękę do robota humanoidalnego">
<img src="assets/gallery/12_walk.webp" width="268" alt="Warszawa: robot humanoidalny spaceruje po ogrodzie">
<img src="assets/gallery/13_stage.webp" width="268" alt="Bydgoszcz: Oleh przy mównicy HackNation">
<img src="assets/gallery/14_hall.webp" width="268" alt="Bydgoszcz: pełna hala HackNation w czerwonym świetle">
<img src="assets/gallery/15_mascot.webp" width="268" alt="Bydgoszcz: Oleh z maskotką wydarzenia">
</p>

Kapibara należy do zespołu. Była w Krakowie i we Wrocławiu, wystąpiła w jednym wywiadzie i nie napisała ani linijki kodu.

<sub>Zdjęcia: European Defense Tech Hub (pitch.jpg), CASSINI Hackathon Wrocław (interview.jpg), Ultrahack (2nd_place.jpg). Zdjęcia tych trzech autorów są też w filmie na górze strony. Pozostałe: nasze zespoły.</sub>

**Napisali o tym:** wydział o [Rzeszowie](https://weii.pollub.pl/aktualnosci/hackathon-okiem-studentow-weii-851.html) i o [Wrocławiu](https://weii.pollub.pl/aktualnosci/cassini-hackathons-space-for-water-we-wroclawiu-884.html), a [miasto Wrocław](https://www.wroclaw.pl/przedsiebiorczy-wroclaw/we-wroclawiu-ruszyl-cassini-hackathon-stworza-innowacyjne-rozwiazania-dla-przyszlosci) zacytowało moją wypowiedź.

## DDDS

<p align="center">
<picture>
  <source srcset="assets/ddds/post.avif" type="image/avif">
  <img src="assets/ddds/post.webp" width="804" alt="Model 3D planowanego punktu nasłuchowego DDDS na zamglonej łące: statyw, skrzynka, panel słoneczny i cztery mikrofony na ramionach. Obok przelatuje dron">
</picture>
</p>

<sub>3d_model.avi: punkt nasłuchowy, który dopiero planujemy, jeszcze go nie zbudowaliśmy. Projekt 3D punktu na EDTH w Warszawie przygotowała w czerwcu 2026 Kateryna Zinchuk. Model na tym filmie powstał w Blenderze w grudniu 2026 na podstawie rysunku technicznego Ihora Paukova z kwietnia 2026.</sub>

<p align="center">
<img src="assets/ddds/sound.webp" width="400" alt="Kraków: spektrogram dźwięku na żywo na laptopie">
<img src="assets/ddds/map.webp" width="400" alt="Kraków: symulacja mapy DDDS na laptopie, drony na niej są zmyślone">
</p>

<sub>spectrogram.avi: spektrogram dźwięku na żywo. simulation.avi: symulacja mapy, drony na niej są zmyślone.</sub>

DDDS, czyli <!-- repo:ddds -->[Distributed Drone Detection System](https://github.com/hapole0n/ddds)<!-- /repo -->, nasłuchuje małych dronów, które latają nisko. Na żywo pokazaliśmy ten system na laptopie z 4 do 8 zewnętrznymi mikrofonami: sieć neuronowa odróżnia dźwięk drona od wiatru, samochodu i agregatu, system podaje kierunek, a wynik widać na radarze i na mapie. W Krakowie węzły i drony na mapie były symulowane. Tanie punkty nasłuchowe, które łączą się ze sobą bez internetu, są dopiero w planach.

DDDS to mój pomysł, a koledzy jeżdżą ze mną na hackathony i pomagają we wszystkim. Kod nie jest publiczny, zachowuję go dla produktu. W [repozytorium](https://github.com/hapole0n/ddds) są zdjęcia, wyniki i małe demo do nauki, które ma osobny kod. Zespół tworzymy we dwóch z Dmytrem Verhelesem. Szukamy ludzi do dźwięku i sieci neuronowych, do płytek drukowanych, do C, C++ i oprogramowania układowego, a także inwestorów: [mail@kropyva.com](mailto:mail@kropyva.com).

## Książka i wystąpienia

<p align="center">
<img src="assets/gallery/energetics.webp" width="400" alt="Oleh przy mównicy targów ENERGETICS">
<img src="assets/gallery/book.png" width="400" alt="Książka: Problemy Współczesnej Inżynierii, KAPRINT 2025">
</p>

- **Rozdział, 2025.** S. M. Słupski, O. Kropyva, S. Metelska, V. Yurevich, D. Czerw: *Alternatywna metoda diagnostyczna wykorzystująca moduły pokładowe jako miejsce niezbędnych parametrów eksploatacyjnych w przypadku trudnych usterek w samochodach*. W: *Problemy Współczesnej Inżynierii: wybrane zagadnienia z zakresu elektrotechniki stosowanej*, Lublin: Wydawnictwo KAPRINT, s. 75-82, ISBN 978-83-943382-4-4 ([rekord](https://pub.pollub.pl/publication/34833/)). Sterowniki w samochodzie i tak mierzą wiele parametrów. Odczytujemy je, żeby znaleźć usterki, których nie wykrywają zwykłe metody, a dane zebraliśmy na prawdziwych samochodach, Fordzie i Tesli.
- **Prelegent, targi ENERGETICS**, Lublin, 18-20.11.2025.
- **Referat, XV Sympozjum SNEiI**, Lublin, 10.04.2025: *Ewolucja zastosowania sztucznej inteligencji w diagnostyce samochodowej, wprowadzana przez firmę Launch*. Z Valeryią Yurevich i Sofiią Metelską.

## PRIvE

<p align="center">
<img src="assets/gallery/prive_1.webp" width="268" alt="PRIvE na targach motoryzacyjnych w 2023 roku, zdjęcie grupowe z balonami">
<img src="assets/gallery/prive_2.webp" width="268" alt="PRIvE na targach motoryzacyjnych w 2023 roku, stoisko z testerami">
<img src="assets/gallery/prive_3.webp" width="268" alt="PRIvE na targach motoryzacyjnych w 2023 roku, praca przy czarnym Fordzie">
</p>

PRIvE to koło naukowe elektroniki samochodowej i użytkowej na naszym wydziale, a ja jestem jego prezesem od października 2024 (członkiem od 2023). Prowadzę spotkania, zapraszam nowe osoby, uczę diagnostyki samochodów i organizuję wyjazdy, także na targi, na których trudno przeoczyć nasze żółte koszulki. W 2023 roku [napisał o nas wydział](https://weii.pollub.pl/aktualnosci/aktywni-studenci-w-kole-naukowym-elektroniki-samochodowej-i-uzytkowej-prive-619.html).

<sub>Zdjęcia: PRIvE, WEiI Politechnika Lubelska.</sub>

## Więcej projektów

Kliknięcie otwiera grupę. Ta sama lista z obrazkami, wyszukiwarką i filtrem według języka programowania jest w oknie [Projekty](https://hapole0n.github.io/#projects) na mojej stronie.

<!-- projects:start -->
<details>
<summary><b>Projekty z kart, z wynikami</b> (6)</summary>

- [bcm-can-stand](https://github.com/hapole0n/bcm-can-stand): Moduł z samochodu na płycie, lampki i dwie magistrale CAN. *2 magistrale CAN na żywo, 12 lampek, 8 usterek*
- [aes128-power-attack](https://github.com/hapole0n/aes128-power-attack): Rdzeń szyfrujący zdradza klucz przez pobór mocy. *cały klucz z 500 symulowanych śladów bez szumu (600 przy szumie 2), rdzeń z maską sprawdzony na milionie*
- [bus-lock](https://github.com/hapole0n/bus-lock): Zamek o czterech poziomach, otwierany przez odczyt napięć. *otwarte 2400 z 2400 losowych zamków, 448 testów*
- [npz-zmiany-skorne](https://github.com/hapole0n/npz-zmiany-skorne): Zmiany skórne rozpoznawane po teksturze i źródle zdjęcia. *43,1% na zbiorze testowym, 33,1% na nieznanym źródle*
- [trashdrop](https://github.com/hapole0n/trashdrop): Złącz palce w powietrzu, a ramię robota pójdzie za ręką. *4. miejsce na 20 zespołów, testy: 486*
- [ddds](https://github.com/hapole0n/ddds): Wykrywa małe drony po dźwięku śmigieł. *2. miejsce z 16 w Rzeszowie, 2. miejsce w Tampere, zadanie Counter UAS*

</details>
<details>
<summary><b>Sprzęt i roboty</b> (2)</summary>

- [a1x-mac-driver](https://github.com/hapole0n/a1x-mac-driver): Ramię robota na Macu, bez ROS, na razie w symulacji. *zatrzymanie 55 ms po wyciągnięciu kabla (symulacja), 279 testów*
- [shearing-machine-3d](https://github.com/hapole0n/shearing-machine-3d): Nożyce do blachy, które nie mogły ciąć, a teraz mogą. *177 N na rękojeści tnie 1,5 mm aluminium, obliczenie*

</details>
<details>
<summary><b>Uczenie maszynowe i obraz</b> (6)</summary>

- [flood-copilot](https://github.com/hapole0n/flood-copilot): Które miejsce na rzece powinno pierwsze dostać zbiornik. *5. miejsce na 21 zespołów, najlepsze miejsce na rzece zostaje pierwsze w 73 próbach na 100*
- [football-offside](https://github.com/hapole0n/football-offside): Linia spalonego i jej błąd w centymetrach. *0,17% błędnych decyzji w 10 000 symulowanych sytuacji przy podanych ramkach*
- [npz-tekstury-kylberg](https://github.com/hapole0n/npz-tekstury-kylberg): Dziesięć materiałów rozpoznawanych po teksturze. *98,8% na nowych zdjęciach, 16,7% na drugim zbiorze*
- [shelfsight](https://github.com/hapole0n/shelfsight): Znajduje produkty i puste miejsca na półkach. *mAP 94,5% na 40 syntetycznych zdjęciach*
- [machine-learning-labs](https://github.com/hapole0n/machine-learning-labs): Sześć laboratoriów zmierzonych jeszcze raz, ostrzejszymi testami. *100% na zajęciach, 96,3% dla 2000 podziałów*
- [sunspots](https://github.com/hapole0n/sunspots): Słońce od 1749 roku i jego następne pięć lat. *błąd 24,6, średni cykl 33,2, metoda z 1949 roku 24,8*

</details>
<details>
<summary><b>Elektronika i sygnały</b> (6)</summary>

- [motor-control-labs](https://github.com/hapole0n/motor-control-labs): Silnik prądu stałego, który nie przekracza prędkości. *100 rad/s w 0,13 s, najwyżej 30 A*
- [avr-evb-labs](https://github.com/hapole0n/avr-evb-labs): Trzy programy na ATmega32 i symulowana płytka do testów. *okres poprawny do 650 kHz zamiast 50 kHz, 86 testów*
- [spark-plug-fem](https://github.com/hapole0n/spark-plug-fem): Świeca zapłonowa nagrzewa się w obliczeniach. *15,0 kV dla przerwy 1 mm, 654 C na czubku (obliczone)*
- [tesla-coil](https://github.com/hapole0n/tesla-coil): Jeden tranzystor zapala świetlówkę bez przewodów. *4,4 kV przy 3,2 MHz z 5 V w symulacji, 0,24% różnicy względem ngspice*
- [dsp-labs](https://github.com/hapole0n/dsp-labs): Siedem sprawozdań z 2024 roku, sprawdzonych na nowo. *39 stwierdzeń z 2024 roku: 12 dobrych, 11 częściowo, 16 złych*
- [plc-two-tanks](https://github.com/hapole0n/plc-two-tanks): Program z zajęć i dwa zbiorniki z wodą. *bez przelewu przy jednym dowolnym kłamiącym czujniku*

</details>
<details>
<summary><b>Budynki i energia</b> (6)</summary>

- [electrical-installation-toolkit](https://github.com/hapole0n/electrical-installation-toolkit): Co robi zwarcie, zanim zadziała wyłącznik. *wyłącznik nadprądowy 17 s, różnicowoprądowy 22 ms*
- [accessible-service-centre](https://github.com/hapole0n/accessible-service-centre): Instalacje centrum obsługi, z którego skorzysta każdy. *6 z 35 wymagań w czerwcu, teraz 34*
- [cctv-planner](https://github.com/hapole0n/cctv-planner): Szuka miejsc na kamery i pokazuje martwe pola. *martwe pole z 24,5 do 7,6 m²*
- [iot-home-lab](https://github.com/hapole0n/iot-home-lab): Znajduje reguły domu, które sobie przeczą. *lampa świeci 1 s albo 23,5 h*
- [radio-433-lab](https://github.com/hapole0n/radio-433-lab): Jedno naciśnięcie, 24 bity w eterze, jedna żarówka. *95% naciśnięć przy 6,9 dB, pierwsza dobra ramka 8,0 dB*
- [zigbee-button-lab](https://github.com/hapole0n/zigbee-button-lab): Ktoś gasi lampę i przestaje działać przycisk. *światło wraca po 0,72 s, po 4,7 s (naciśnięcie co 2 s) albo wcale, symulacja*

</details>
<details>
<summary><b>Bezpieczeństwo</b> (2)</summary>

- [hacknation_2026_bydgoszcz_cebularz_team](https://github.com/hapole0n/hacknation_2026_bydgoszcz_cebularz_team): Kto stoi za adresem krypto, z jawnych źródeł. *10 adresów w sprawie demonstracyjnej, 3 z oceną co najmniej 95, 533 testów*
- [cbsa_2026_docker_lab_pollub](https://github.com/hapole0n/cbsa_2026_docker_lab_pollub): Podatna maszyna, skaner i 601 wyników. *601 wyników, 55 pewnych w pliku, 12 napraw*

</details>
<details>
<summary><b>Gry i narzędzia</b> (4)</summary>

- [petryk](https://github.com/hapole0n/petryk): Pikselowy zając na pasku zadań, który słyszy swoje imię. *237 z 320 zawołań usłyszanych, 2 fałszywe alarmy w 2 godziny*
- [telegram-lamp-bot](https://github.com/hapole0n/telegram-lamp-bot): Napisz do lampy na Telegramie. *300 z 300 poleceń z jedną odpowiedzią, gdy zawodziła jedna trzecia zapytań, 306 testów*
- [java-swing-games](https://github.com/hapole0n/java-swing-games): Pięć programów w Javie na jednym pulpicie, każdy umie grać sam. *50,1% zwykłych tasowań nie ma rozwiązania, 62 testy*
- [readme-check](https://github.com/hapole0n/readme-check): Pokazuje README jak GitHub i znajduje, co jest zepsute. *330 wyników w 49 cudzych repozytoriach, fałszywe alarmy: 3*

</details>
<details>
<summary><b>Projekty graficzne i teksty</b> (4)</summary>

- [beamer-theme-desktop95](https://github.com/hapole0n/beamer-theme-desktop95): Motyw LaTeX, który zamienia slajdy w pulpit z 1995 roku. *53 ikony, 4 zestawy kolorów, trzy silniki LaTeX*
- [car-diagnostics-papers](https://github.com/hapole0n/car-diagnostics-papers): Dwie prace, prezentacja i test jednego zdania. *usterka widoczna w korektach paliwa przy 9%, w samym czujniku przy 16% (symulacja)*
- [desktop95-films](https://github.com/hapole0n/desktop95-films): Filmy z pulpitem z 1995 roku do README, z jednego pliku. *10 s filmu w 87 kB, bez strat*
- [desktop95-web](https://github.com/hapole0n/desktop95-web): Pulpit z 1995 roku do przeglądarki, w dwóch plikach. *okno w 19 wierszach HTML-a*

</details>
<!-- projects:end -->

## Załoga tego pulpitu

<img src="assets/icons/cebularz.png" width="32" alt="Ikona cebularza"> **Cebularz.** Lubelski placek z cebulą. Moja nazwa na GitHubie i mój przycisk Start.

<img src="assets/icons/capybara.png" width="32" alt="Ikona kapibary"> **Kapibara.** Kontakt z mediami. Dowód: interview.jpg.

<img src="assets/icons/hare.png" width="32" alt="Ikona zająca"> **Petryk.** Pikselowy zając, który mieszka na pasku zadań mojego laptopa i reaguje na swoje imię. Marchewek nie obsługuje.

## Kontakt

[mail@kropyva.com](mailto:mail@kropyva.com) | [LinkedIn](https://www.linkedin.com/in/oleh-kropyva/) | [kropyva.com](https://kropyva.com)

<sub>Teksty, filmy i zdjęcia: moje i moich zespołów, wszelkie prawa zastrzeżone. Podpisane zdjęcia należą do ich autorów.</sub>
