> **English:** See below.

# Aine "Teoreetilise informaatika" Moodle'i tegevuste andmekogu

## Ülevaade

See andmekogu sisaldab Tartu ülikooli aine "Teoreetiline informaatika" Moodle'i tegevuste andmeid aastatest 2019 kuni 2026 pseudonümiseeritud kujul. Iga aasta kohta on olemas aine õppetöö kalender, Moodle'i sündmuste logi ja tulemuste tabel. Andmekogu on mõeldud kasutamiseks masinõppe aine projektis ning sobib pikemaajaliste mustrite ja seoste uurimiseks. Kõigi aastate andmed on ühtse veerustruktuuriga ja järjestikku aheldatavad.

## Aine korraldus

Aine toimub iga aasta kevadsemestril. Õppekorraldus on traditsiooniline: igal nädalal on loeng ja praktikum, lisaks antakse semestri jooksul teatud arv iseseisvaid kodutöid, mille lahendused tuleb esitada Moodle'i kaudu. Semestri keskel toimub kontrolltöö ja semestri lõpus eksam.

Aine punktisumma kujuneb kodutööde (20%), kontrolltöö (40%) ja eksami (40%) tulemuste summana, mille järgi määratakse täheline hinne skaala A ≥ 90, B ≥ 80, C ≥ 70, D ≥ 60, E ≥ 50, F < 50 järgi. Ametlik õppekeel on inglise ning Moodle'i vahendite nimed on kõik inglise keeles, aga osa praktikumirühmi töötab eesti keeles ja on olemas ka eestikeelsed kirjalikud õppematerjalid. Kodutöid, kontrolltöid ja eksamit võib teha emmas-kummas keeles. See korraldus on kogu vaadeldava ajavahemiku jooksul püsinud sama.

Ülalnimetatud tähelise hinde määramise skaala kehtib kõigil aastatel, välja arvatud 2019. Aastal 2019 määrati täheline hinne käsitsi, võttes arvesse ka muid aspekte.

Aastal 2019 oli loeng esmaspäeval ning praktikumid teisipäeval ja kolmapäeval, alates aastast 2020 aga on loeng reedel ja praktikumid nädala alguses, kusjuures semestri esimese nädala praktikumid jäävad ära. Riigipühade tõttu on loengute ja praktikumide ärajäämisi ja ümbertõstmisi olnud ka semestri keskel. Kontrolltööd toimuva alati loengu ajal. Eksamid toimusid 2019. aastal eksamisessioonil, alates 2020. aastast aga toimub esimene eksam semestri viimase nädala loengu ajal. Kõik kohapealsed kontrolltööd ja eksamid sooritati paberil. Hilisematel aastatel skanniti pärast kõik tööd sisse ja tulemused avaldati Moodle'is ülesande vahendi kaudu.

Igal aastal on muutunud õppejõudude koosseis, sest lisaks põhiõppejõududele osalevad aine läbiviimises ka õppeassistendid.

Üleminek distantsõppele mõjutas õppetöö vormi. 2019. aastal peeti loengud ja praktikumid ainult kohapeal klassis. 2020. aastal toimus õppetöö esimesed viis nädalat klassis, seejärel aga semestri lõpuni veebis. Üleülikooliline distantsõpe käivitus 16. märtsil. Veebiõppele üleminekul pandi senised viis praktikumirühma kokku üheks veebirühmaks. 2021. aastal toimus kogu õpe veebis, oli loeng ja kaks praktikumirühma (inglis- ja eestikeelne). 2022. aastast alates peetakse loengud ja praktikumid jälle kohapeal, aga paralleelselt pakutakse võimalust osaleda BigBlueButtoni kaudu veebi teel või vaadata hiljem salvestist. Loengute puhul on veebis osalemise võimalus jätkunud igal aastal, praktikumide puhul sai seda viimati kasutada 2024. aastal.

Ülevaade aine toimumiskordadest on failis `data/course_runs.csv`. 

## Osalejad

Andmekogu haarab parajasti parajasti kõiki õppijaid, kes on kirjas aine tulemuste tabelites. Tulemuste tabelid kajastavad õppeprotsessi seisu vahetult pärast aine lõppemist. Seega on välja jäetud näiteks õppijad, kes semestri jooksul ainelt maha registreerusid. Iga õppija tähis algab tähega `S`, millele järgneb juhuslik kuuesümboliline väiketähtedest ja numbritest koosnev kood. Õppija tähis on läbi aastate sama. Iga õppija on nii Moodle'i logis kui ka tulemuste tabelis sama tähisega.

Õppejõude individuaalselt välja toodud ei ole, vaid neid kajastab koondtähis `T`. Igal aastal sisaldab see parajasti neid õppejõude, kes olid vastaval aastal vahetult aine õpetamisega seotud, aga mitte muudel aastatel osalenud õppejõude, haridustehnolooge vms. Õppejõud esinevad ainult Moodle'i logides.

Muid kasutajaid, kellel otsene seos ainega puudub, Moodle'i logid ega tulemuste tabelid ei sisalda.

## Andmekogu struktuur

Andmekogu struktuur on alljärgnev. Kõigi aastate andmed on sama struktuuriga.

```text
README.md
data/
├── course_runs.csv
├── 2019/
│   ├── events.parquet
│   ├── calendar.csv
│   └── grades.csv
├── ...
└── 2026/
    ├── events.parquet
    ├── calendar.csv
    └── grades.csv
docs/
├── data_dictionary.csv
└── data_provenance.md
manifest.csv
```

Andmekogus on järgmised failid.

### `data/course_runs.csv`

Aine toimumiskordade üldandmed: toimumiskorra ID kujul `TCS_NNNN`, kus `NNNN` on aasta number, semestri ametlik algus- ja lõppkuupäev vastaval aastal, õppetöö vorm, osalenud õppijate ja õppejõudude arv, antud kodutööde arv, hindamistulemuste olemasolu ja märkused.

### `data/NNNN/events.parquet`

Moodle'i sündmused toimumise järjekorras, igas reas üks sündmus. Veergude tähendused on sellised.

- `course_run_id`: aine toimumiskorra ID kujul `TCS_NNNN`;
- `event_id`: sündmuse ID kujul `E_NNNN_MMMMMM`, kus `NNNN` on aasta ja `MMMMMM` selle aasta sündmuse järjekorranumber alates 000001;
- `event_time`: sündmuse toimumise kellaaeg Eesti aja järgi, arvestades ajavööndit;
- `actor_id`: sündmuse algataja tähis, kus `Snnnnnn` tähistab õppijat ja `T` õppejõudu;
- `affected_actor_id`: sündmusest mõjutatud kasutaja tähis, kui sündmus kedagi mõjutas;
- `event_context`: sündmuse kontekst, tavaliselt Moodle'i vahendi liik koos vahendi nimega;
- `component`: Moodle'i komponent, kus sündmus toimus;
- `event_name`: sündmuse lühike sõnaline kirjeldus;
- `origin`: sündmuse päritolu.

Mõnel aastal anti õppijatele Moodle'i kursuse juurdepääs alles pärast aine algust, mistõttu sisulised sündmused võivad alata hilisemast kuupäevast.

Et sündmuste logid on suhteliselt mahukad, on nad esitatud [Parquet-vormingus](https://en.wikipedia.org/wiki/Apache_Parquet). Pythonis saab neid faile sisse lugeda näiteks mooduli `pandas` funktsiooniga `read_parquet`.

### `data/NNNN/calendar.csv`

Aine ametlike tegevuste ajavahemikud ja kodutööde tähtajad: loengud (`lecture`), praktikumid (`lab`), kodutööd (`homework`) ning kontrolltööde (`midterm_exam`) ja eksami (`final_exam`) katsed. Kodutöödel on kirjas ainult lõpptähtaeg, ülejäänud tegevustel alguse ja lõpu aeg. Ajahetked on kirja pandud ISO 8601 standardis koos UTC-nihkega. Et aine toimub kevadsemestril, siis minnakse selle jooksul üle suveajale.

### `data/NNNN/grades.csv`

Õppijate tulemused aine tegevustes: kodutööd, kontrolltöö katsed, eksami katsed, lisapunktid, aine kogusumma ja lõpphinne. Üksikuid tegevusi on hinnatud enamasti skaalal 0 kuni 110 (mõnikord 120), mistõttu võib aine kogusumma olla suurem kui 100. Hindeskaala on siiski selline nagu ülal nimetatud.

Tühjad punktilahtrid tähendavad tulemuse puudumist, tühi lõpphinne tähendab hinnet mitteilmunud. Hinnete tabelis on kirjas kõik õppijad, sealhulgas need, kes Moodle'is sündmusi ei tekitanud.

Aastal 2019 ei eristatud kontrolltöö ja eksami tulemustes kolme katset ja keeli, mistõttu põhitöö ja järeltöö punktid on kirjutatud ingliskeelsete tööde veergudesse.

Aasta 2020 tulemused ei ole säilinud, seetõttu on selle aasta tabelis kõik tulemuste lahtrid tühjad.

### `docs/data_dictionary.csv`

Info andmefailide veergude kohta: iga faili kohta veergude nimed, tüübid, väärtuse olemasolu kohustuslikkus, veeru tähendus ja lubatavate väärtuste hulk.

### `docs/data_provenance.md`

Andmete päritolu selgitus ja ettevalmistamise kirjeldus.

### `manifest.csv`

Andmekogu failide loetelu ja tabelites olevate andmeridade arvud.

## Andmekogu iseärasused

Aasta 2020 kohta puuduvad kõik punktilised tulemused. Vastavas hinnete tabelis on seetõttu kõik väärtused tühjad. Seal on siiski kirjas tol aastal osalenud õppijad. Ülejäänud aastate punktilised tulemused on täielikud.

Aastate jooksul on mitu korda uuendatud Moodle'i versiooni, mis võib olla mõjutanud logidesse kirjutatavaid sündmusi. Üldiselt on Moodle'i logide kuju püsinud suhteliselt ühesugune, aga mõnel üksikul juhul võib näiteks olla mõne sündmuse tehniline nimi muutunud vms.

Samuti on muutunud aine Moodle'i leht ise. Õppejõud on lisanud uusi linke või vahendeid ning kustutanud või peitnud seniseid. Logides võib esineda õppejõudude tegevusi aegunud ressurssidega, aga õppijatele peaksid olema kättesaadavad ainult need ressursid, mis olid mõeldud vastaval aastal avaldamiseks.

Erinevate aastate õppijate hulgad ei ole lõikumatud, sest mõned õppijad võisid seda ainet võtta hilisemal aastal uuesti. Õppijate koodid püsivad läbi aastate samad: kui õppija võttis ainet uuesti, siis esineb ta järgmise aasta andmekogus sama koodi all.

Kogu õppejõudude tegevus on koondatud ühe tähise alla, et kirjeldada õppejõudude mõju õppijate õpikogemusele terviklikult. Siiski on eri aastatel õppejõudude koosseis olnud erinev. Eeskätt on see muutunud õppeassistentide võrra, põhilised õppejõud on jäänud samaks.

Tasub arvestada, et andmekogu kajastab ainult Moodle'i tegevusi, mitte kogu õppimist ja õpetamist. Näiteks loengus ja praktikumis kohapeal osalemist logid ei kirjelda. Samuti puudutab andmekogu ainult ühte ainet, mitte kõiki aineid. Seega tuleks järelduste tegemisel olla sobival määral ettevaatlik.

## Kontakt

Reimo Palm  
reimo.palm@ut.ee

---

# Dataset of Moodle activities in the course ‘Theoretical Computer Science'

## Overview

This dataset contains pseudonymised data on Moodle activities in the University of Tartu course ‘Theoretical Computer Science' from 2019 to 2026. For each year, there is a course calendar, a Moodle event log and a results table. The dataset is intended for use in a machine learning project and is suitable for investigating long-term patterns and correlations. The data for all years has a consistent column structure and can be concatenated.

## Course Organisation

The course takes place each year during the spring semester. The organization of the course is traditional: each week, there is a lecture and a lab session, and a certain number of homework assignments throughout the semester, the solutions to which must be submitted via Moodle. A midterm exam takes place halfway through the semester and a final exam at the end of the semester.

The final score for the course is calculated as the sum of the scores for the homework assignments (20%), the midterm exam (40%) and the exam (40%), based on which a letter grade is determined according to the scale: A ≥ 90, B ≥ 80, C ≥ 70, D ≥ 60, E ≥ 50, F < 50. The official language of instruction is English and the names of all Moodle resources are in English; however, some lab groups work in Estonian and written study materials are also available in Estonian. Homeworks, midterms and final exams may be completed in either language. This arrangement has remained unchanged throughout the entire period.

The letter grade scale mentioned above applies to all years except 2019. In 2019, letter grades were assigned manually, taking other factors into account as well.

In 2019, lectures were held on Mondays and lab sessions on Tuesdays and Wednesdays; however, from 2020 onwards, lectures have been held on Fridays and lab sessions at the start of the week, with no labs taking place during the first week of the semester. Due to public holidays, lectures and labs have also been cancelled or rescheduled in the middle of the semester. Midterm exams always take place during lectures. In 2019, final exams were held during the exam session; from 2020 onwards, however, the first final exam takes place during the lecture in the final week of the semester. All in-class exams were taken on paper. In later years, all exam papers were scanned afterwards and the exam results were published in Moodle via the assignment tool.

The teaching staff has changed every year, as teaching assistants also take part in delivering the course alongside the core teaching staff.

The transition to distance learning affected the format of teaching. In 2019, lectures and lab sessions were held exclusively in person in the classroom. In 2020, the first five weeks of teaching took place in the classroom, but the rest of the semester was conducted online. University-wide distance learning began on 16 March. With the switch to online learning, the five existing lab groups were merged into a single online group. In 2021, all teaching took place online, comprising one lecture and two lab groups (one in English and one in Estonian). From 2022 onwards, lectures and labs have once again been held in the classroom, but the option to participate online via BigBlueButton or to watch a recording later is offered alongside it. For lectures, the option to participate online has continued every year; for labs, this option was last available in 2024.

An overview of the course runs is available in the file `data/course_runs.csv`. 

## Participants

The dataset includes exactly all students listed in the course grade tables. The grade tables reflect the status of the learning process immediately after the course has ended. Consequently, students who withdrew from the course during the semester, for example, have been excluded. Each student's identifier begins with the letter `S`, followed by a random six-character code consisting of lowercase letters and numbers. The student identifier remains the same from year to year. Each student has the same identifier both in the Moodle log and in the grade table.

Teachers are not listed individually, but are represented by the collective identifier `T`. Each year, this includes only those teachers who were directly involved in teaching the course in that particular year, but not teachers who participated in other years, educational technologists or similar staff. Teachers appear only in the Moodle logs.

Other users who have no direct connection to the course are not included in the Moodle logs or the grade tables.

## Data set structure

The structure of the dataset is as follows. The data for all years follow the same structure:

```text
README.md
data/
├── course_runs.csv
├── 2019/
│   ├── events.parquet
│   ├── calendar.csv
│   └── grades.csv
├── ...
└── 2026/
    ├── events.parquet
    ├── calendar.csv
    └── grades.csv
docs/
├── data_dictionary.csv
└── data_provenance.md
manifest.csv
```

The dataset contains the following files:

### `data/course_runs.csv`

General information on course runs: the run ID in the format `TCS_NNNN`, where `NNNN` is the year, the official start and end dates of the semester in the corresponding year, the mode of delivery, the number of students and teaching staff involved, the number of homework assignments given, whether assessment results are available, and comments.

### `data/NNNN/events.parquet`

Moodle events listed in chronological order, with one event per row. The columns have the following meanings:

- `course_run_id`: the course run ID in the format `TCS_NNNN`;
- `event_id`: the event ID in the format `E_NNNN_MMMMMM`, where `NNNN` is the year and `MMMMMM` is the serial number of the event within that year, starting from 000001;
- `event_time`: the time the event took place in Estonian time, taking the time zone into account;
- `actor_id`: the identifier of the person who initiated the event, where `Snnnnnn` denotes a student and `T` denotes a teacher;
- `affected_actor_id`: the identifier of the user affected by the event, if the event affected anyone;
- `event_context`: the context of the event, usually the type of Moodle resource along with the resource name;
- `component`: the Moodle component in which the event took place;
- `event_name`: a short description of the event;
- `origin`: the origin of the event.

In some years, students were only given access to a Moodle course after the course had started, which is why content-related events can begin on a later date.

As the event logs are relatively large, they are presented in [Parquet format](https://en.wikipedia.org/wiki/Apache_Parquet). In Python, these files can be read using the `read_parquet` function from the `pandas` module, for example.

### `data/NNNN/calendar.csv`

Time periods for the course's official activities and homework deadlines: lectures (`lecture`), labs (`lab`), homework assignments (`homework`) and midterm exam (`midterm_exam`) and final exam (`final_exam`) attempts. For homework assignments, only the due date is listed; for the other activities, the start and end times are given. Times follow the ISO 8601 standard, including the UTC offset. As the course takes place during the spring semester, daylight saving time comes into effect during the study period.

### `data/NNNN/grades.csv`

Students' results for course activities: homework assignments, midterm exam results, final exam results, bonus score, total course score and final grade. Individual assessments are mostly graded on a scale of 0 to 110 (sometimes 120), which means the total course score may exceed 100. However, the scale for the final grade is the same as above.

Empty score fields mean a missing result; an empty final grade means no grade. The grade table lists all students, including those who did not generate any activity records in Moodle.

In 2019, no distinction was made between the three attempts and languages in the results of midterm and final exams; consequently, scores for main assignments and follow-up assignments have been entered in the columns for English versions.

The results for 2020 have not been retained; therefore, all result fields in this year's table are empty.

### `docs/data_dictionary.csv`

Information about the columns in the data files: for each file, the column names, types, whether a value is required, the meaning of the column and the range of permitted values.

### `docs/data_provenance.md`

Explanation of the data's provenance and a description of its preparation.

### `manifest.csv`

A list of the dataset's files and the numbers of data rows in the tables.

## Specific features of the dataset

All raw results for the year 2020 are missing. Consequently, all values in the corresponding grade table are blank. However, the students who participated in that year are listed there. The results for the remaining years are complete.

The version of Moodle has been updated several times over the years, which may have affected the events recorded in the logs. Generally, the format of the Moodle logs has remained relatively consistent, but in a few isolated cases, the technical name of an event may have changed, for example.

The course's Moodle page itself has also changed. Teachers have added new links or resources and deleted or hidden existing ones. The logs may contain records of teacher' actions on outdated resources, but students should only have access to those resources that were intended for publication in the relevant year.

The cohorts of students from different years are not disjoint, as some students may have retaken the course in a subsequent year. Student codes remain the same across years: if a student retakes the course, they will appear under the same code in the following year's dataset.

All teaching staff activities are grouped under a single code to provide a picture of the whole impact of teaching staff on students' learning experience. However, the composition of the teaching staff has varied from year to year. This change has primarily concerned teaching assistants; the core teaching staff has remained the same.

It is worth noting that the dataset reflects only activities on Moodle, not the entirety of teaching and learning. For example, logs do not record in-person attendance at lectures and lab sessions. Furthermore, the dataset relates to only one courses, not all courses. Consequently, a degree of caution should be exercised when drawing conclusions.

## Contact

Reimo Palm  
reimo.palm@ut.ee