> **English:** See below.

# Andmete päritolu

Selles dokumendis kirjeldatakse andmekogu allikaid ja koostamisprotsessi.

Andmekogu katab aine toimumiskorrad aastatel 2019 kuni 2026. Selle koosseisu kuuluvad Moodle'i sündmuste logid, osalejate tulemuste tabelid (välja arvatud 2020), õppetegevuste kalendrid ning aine toimumiskordade koondtabel. 

## Algandmed

Sündmuste logid laaditi alla Moodle'ist CSV-vormingus. Iga aasta kohta võeti sisse ainult need sündmused, mille toimumise hetk jäi vastava aasta aine toimumise ajavahemikku.

Aastate 2019, 2021-2026 hinnete failid laaditi alla samamoodi Moodle'ist CSV-vormingus. Aasta 2020 hinnete fail loodi õppeinfosüsteemist saadud õppijate nimekirja põhjal tühjade veergudega.

Iga aasta kalender koostati õppeinfosüsteemis ja aine õppijatele saadetud ametlikes kirjades sisaldunud info põhjal. Kui allikate vahel esines vastuolu, siis lähtuti ametlikest kirjadest.

Lisaks koostati õppeinfosüsteemi andmete põhjal iga aasta kohta aine õpetamises osalenud õppejõudude nimekiri.

## Teisendamine

Algandmete põhjal loodi väljajagatav andmekogu automatiseeritud töötlusprotsessiga, mida suunasid käsitsi hallatavad konfigureerimisfailid. Kasutati Pythoni versiooni 3.14 ning pakette PyArrow ja PyYAML. Töötlusprotsess koosnes järgmistest etappidest.

1. **Inventuur.** Hinnete tabelitest koguti kokku õppijate nimed ja meiliaadressid. Logidest koguti kokku osalejate nimed, mis esinesid sündmuse algataja või mõjutatud kasutaja veerus. Hinnete tabelite õppetulemuste veerud seostati standardsete väljundveergudega käsitsi sellekohase vastavustabeli abil. Logide veergudes esinenud eestikeelsetele Moodle'i standardtekstidele määrati käsitsi ingliskeelsed vasted teise vastavustabeli abil. 

2. **Õppijate identiteetide ühtlustamine.** Õppijate esinemised eri aastate hinnete failides ühendati normaliseeritud meiliaadressi täpse võrdsuse alusel. Erineva meiliaadressi, kuid sama normaliseeritud nimega esinemised vaadati käsitsi üle ja otsustati, kas tegemist on sama isikuga. Igale tuvastatud isikule omistati läbi aastate püsiv juhuslik unikaalne tähis kujul `Sxxxxxx`, mis säilis teisendusprotsessi korduval käivitamisel.

3. **Rollide määramine.** Logidest kogutud osalejatest jäeti alles ainult need, kes esinesid vastava aasta hinnete tabelis või õppejõudude nimekirjas. Iga hinnete tabelis olev osaleja seostati õppija tähisega ning iga õppejõud ühise tähisega `T`. Roll oli aastapõhine: kui isik osales ühel aastal õppijana ja hilisemal aastal õppejõuna, siis omistati talle õppimise aastal õppija tähis ning õpetamise aastal õppejõu tähis. 

4. **Hinnete teisendamine.** Kõigi aastate hinnetetabelid teisendati ühtse struktuuriga failideks `grades.csv`. Nimed ja meiliaadressid asendati õppija tähistega. Tegevuste tulemused, kogusummad ja lõpphinded kopeeriti standardsetesse veergudesse konfiguratsioonifailis määratud vastavuse abil, kontrollides väärtuste vormingut ja lubatavat vahemikku. Isikuandmeid ja Moodle'i tehnilisi veerge väljundisse ei lisatud. Lõpuks järjestati väljundi read õppija tähise kasvamise järjekorras.

5. **Sündmuste logide teisendamine.** Kõigi aastate sündmuste logid teisendati failideks `events.parquet`. Privaatset ja tehnilist infot sisaldavad veerud jäeti välja. Ridadest jäeti alles ainult need, mis puudutasid vastava aasta õppijaid ja õppejõude, ülejäänud read ja nimed kustutati. Kellaajad lokaliseeriti ajavööndisse `Europe/Tallinn`, rakendades vastaval kuupäeval kehtinud tava- või suveaega. Osalejate nimed asendati rollide tabelist võetud tähistega. Veergudes esinevad Moodle'i standardtekstid asendati ingliskeelsetega eesti-inglise vastavustabeli järgi. Teisendamisel säilitati esialgne sündmuste järjekord. Allesjäänud ridadele omistati tähised `E_NNNN_XXXXXX`, kus lõpuosa on kuuekohaline järjekorranumber.

6. **Tugifailide loomine.** Esialgsete kalendrifailide põhjal loodi kõigi aastate jaoks ühtsel kujul failid `calendar.csv`. Loodi ülevaatefail `course_runs.csv`, kus iga aasta õppijate arv määrati vastava aasta hinnete tabeli ridade arvu, õppejõudude arv õppejõudude nimekirja ja kodutööde arv õppetulemuste veergude vastavustabeli põhjal. Loodi dokumentatsioon ja faililoend.

7. **Andmekogu valideerimine ja väljastamine.** Kontrolliti andmekogu kaustade ja failide olemasolu ja nende sisu struktuuri vastavust spetsifikatsioonile, osalejate ja sündmuste tähiste unikaalsust ja õigsust, ajahetkede vormingut ja järgnevust ning privaatse info (nimede, meiliaadresside, IP-aadresside, kaustateede jms) puudumist väljaantavates failides. Pärast edukat valideerimist moodustati lõplik väljajagatav andmekogu.

## Andmekaitse

Kõik algandmete failid ja teisendamise vahetulemusena tekkinud failid on privaatsed ning neid väljajagatavasse andmekogusse ei kaasata. Andmekogu sisaldab ainult pseudonüümitud ja valideeritud faile. Andmete töötlemisel järgitakse Tartu ülikooli andmekaitsetingimusi.

---

# Data provenance

This document describes the sources of the dataset and its preparation process.

The dataset covers course runs from 2019 to 2026. It includes Moodle event logs, participants' grade tables (excluding 2020), course calendars and a summary table of course runs. 

## Raw data

Event logs were exported from Moodle in CSV format. For each year, only those events were included whose occurrence fell within the course's delivery period for that year.

The grade files for the years 2019, 2021-2026 were exported in the same way from Moodle in CSV format. The grade file for 2020 was created from the student enrollment list obtained from the study information system, with blank columns.

The calendar for each year was compiled on the basis of information found in the study information system and in official letters sent to students enrolled on the course. Where there were discrepancies between the sources, the official letters were taken as the basis.

In addition, a list of teaching staff involved in delivering the course each year was compiled based on data from the study information system.

## Data processing

From the raw data, the released dataset was created using an automated processing workflow, guided by manually managed configuration files. Python version 3.14 and the PyArrow and PyYAML packages were used. The processing workflow consisted of the following stages.

1. **Inventory.** Students' names and email addresses were collected from the grade tables. Participant names appearing in the event initiator or affected user columns were collected from the logs. The activity score columns in the grade tables were manually linked to the standard output columns using a corresponding mapping table. English equivalents were manually assigned to the Estonian-language Moodle standard texts appearing in the log columns, using a second mapping table. 

2. **Reconciliation of student identities.** Student records in grade files from different years were reconciled on the basis of exact matches for normalised email addresses. Entries with different email addresses but the same normalised names were reviewed manually to determine whether they referred to the same person. Each identified individual was assigned a random, unique identifier in the format `Sxxxxxx`, which remained consistent across years and was preserved when the conversion process was run repeatedly.

3. **Assigning roles.** Of the participants collected from the logs, only those who appeared in the grade table or the list of teaching staff for the relevant year were retained. Each participant in the grade table was associated with a student identifier, and each teacher with the common identifier `T`. The role was year-based: if a person participated as a student in one year and as a teacher in a subsequent year, they were assigned the student identifier for the year they were studying and the teacher identifier for the year they were teaching. 

4. **Conversion of grades.** The grade tables for all years were converted into `grades.csv`files with a uniform structure. Names and email addresses were replaced with student identifiers. Activity scores, total scores and final grades were copied into standard columns using the mappings defined in the configuration file, whilst checking the format of the values and the permissible range. Personal data and Moodle's technical columns were not included in the output. Finally, the output rows were sorted in ascending order by student ID.

5. **Conversion of event logs.** Event logs for all years were converted into `events.parquet` files. Columns containing private and technical information were omitted. Only those rows relating to students and teachers for the respective year were retained; the remaining rows and names were deleted. Times were localised to the `Europe/Tallinn` time zone, applying standard or summer time as applicable on the relevant date. Participants' names were replaced with identifiers taken from the roles table. The standard Moodle texts appearing in the columns were replaced with English equivalents according to the Estonian–English mapping table. The original sequence of events was retained during the conversion. The remaining rows were assigned the identifiers `E_NNNN_XXXXXX`, where the final part is a six-digit serial number.

6. **Creation of the supporting files.** Based on the original calendar files, standardized `calendar.csv` files were created for all years. An overview file `course_runs.csv` was created, in which the number of students for each year was determined by the number of rows in the grade table for that year, the number of teachers based on the list of teachers, and the number of assignments based on the mapping table for the activity score columns. Documentation and a manifest were created.

7. **Validation and delivery of the dataset.** The existence of the dataset's folders and files was verified, as was the compliance of their content structure with the specification, the uniqueness and correctness of participant and event identifiers, the format and sequence of timestamps, and the absence of private information (names, email addresses, IP addresses, folder paths, etc.) in the release files. Following successful validation, the final dataset was compiled.

## Data Protection

All raw data files and files generated as intermediate results of the conversion process are confidential and are not included in the released dataset. The dataset contains only pseudonymised and validated files. Data processing complies with the University of Tartu's data protection policy.