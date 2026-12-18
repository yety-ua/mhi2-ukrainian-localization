# 🇺🇦 Ukrainian localization for Audi MHI2 — A4 / A5 / Q5 / Q7

**K3344 / K3346 · MU1438 · G22 · EvoHigh · stable v1.1.2 · source v1.1.3-rc.5**

[Українська](#українська) · [English](#english) · [Покрокова інструкція / Step-by-step guide](docs/INSTALL_GUIDE.md) · [Download / Завантажити](https://github.com/yety-ua/mhi2-ukrainian-localization/releases) · [Глибина / Coverage](docs/LOCALIZATION_DEPTH.md) · [A4 provenance](docs/A4_PROVENANCE.md)

![Українське головне меню Audi A4 K3346 / Ukrainian Audi A4 K3346 main menu](docs/images/main-menu.png)

## Українська

> Код v1.1.3-rc.5 проходить локальні перевірки. Відомості про випробування в авто стосуються попередніх версій.
> Для [переобладнаних US → EU блоків](https://github.com/yety-ua/mhi2-ukrainian-localization/issues/2) збігу HMI замало.
> Якщо CHECK виявив інший 2D00 або 0x280, зупиніться. У RC журнал показує окремо кожну розбіжність.
> У v1.1.2 для цього є [окрема діагностична збірка](https://github.com/yety-ua/mhi2-ukrainian-localization/releases/tag/v1.1.3-diag.1).

Українська локалізація для штатної прошивки **Audi MHI2 K3344 / K3346 на A4, A5, Q5 та Q7**: українські тексти меню, вибір мови з прапорцем, українська клавіатура, а також англійський голосовий помічник і англійські підказки навігації (українського голосу немає). Встановлюється з SD-карти через [M.I.B.](https://github.com/Mr-MIBonk/M.I.B._More-Incredible-Bash); прошивка не перепрошивається, оригінал можна повернути (`RESTORE`).

**Перевірено на одному авто** (A4 B9, K3346 / MU1438): встановлення, `RESTORE` і повторне встановлення з SD пройшли, українська працює в меню MMI; англійський голосовий помічник і підказки навігації перевірено окремо на тому ж авто. Інші авто й версії прошивки не перевірялися. Не всі екрани й команди перекладено ([що саме](docs/LOCALIZATION_DEPTH.md)).

**K3344 / MU1438: адаптовано, але в автомобілі ще не протестовано.** HMI та штатні мовні файли з архіву K3344 точно збігаються з K3346; перевірки HMI, штатних файлів і датасетів збережено. Для K3344 завантажуйте окремий `mhi2-ukrainian-localization-k3344-k3346-v1.1.2.zip` та `.sha256`; старий ZIP v1.1.0 підтримує лише K3346.

Після встановлення в списку лишаються 19 мов. Українська замінює арабську (`ar_SA`). Якщо потрібна арабська, залиште штатний список.

### Швидке встановлення

1. Завантажте [стабільний ZIP і файл SHA-256](https://github.com/yety-ua/mhi2-ukrainian-localization/releases/tag/v1.1.2). Звірте контрольну суму й підготуйте резервну копію та доступ для відновлення за [інструкцією](docs/INSTALL_GUIDE.md).
2. M.I.B. вже має стояти в голові (повний M.I.B. лежить на SD1). Розпакуйте архів і скопіюйте **вміст** його теки `mod/` у наявну `mod/` на SD-карті (саму теку `mod` не замінюйте).
3. Вставте карту в SD1 → GEM → `m.i.b.` → `Advanced Settings` → **`Run individual script`**.
4. **Залиште `ACTION.txt` у режимі `CHECK`.** Перший запуск перевіряє стан, другий показує умови, третій виконує вказану дію. Перед повторним запуском звірте назву дії. За помилки зупиніться й відкрийте інструкцію.
   - Нова голова: `CHECK PASS` → `INSTALL` (інтерфейс і англійський голос ставляться разом).
   - Уже стоїть попередня версія пакета (зокрема v1.0.0, щоб отримати голос): `CHECK` запропонує `RESTORE` → потім `CHECK` → `INSTALL`.
5. Після `SUCCESS: INSTALL` повністю вимкніть запалювання (двері, замок, 3–5 хвилин) і ввімкніть. Виберіть «Українська» в Налаштування → MMI → Мова. Перевірте помічник (кнопка PTT на кермі: він слухає й говорить англійською) і підказки навігації англійською.

**Вперше з M.I.B.?** [Покрокова інструкція](docs/INSTALL_GUIDE.md#українська): словник, страховка (telnet, резервні копії), що робити, якщо щось пішло не так.
**Щось пішло не так?** Автоматичний відкат підтверджує лише `ROLLED BACK`. Якщо залишився `PENDING`, не перезавантажуйте MMI. Після зупинки попереднього запису виконайте `RESTORE` за інструкцією. Докладно: [довідка](docs/INSTALL_GUIDE.md#довідка-українська).

### Що включено

- Український інтерфейс MMI (22 модулі, понад 15 000 рядків), вибір мови з прапорцем.
- Клавіатура: 33 українські літери (смуга для ручки/тачпада, не QWERTY), кирилиця за замовчуванням.
- Перевірка точної прошивки й контрольних сум, резервні копії на SD та в голові, автоматичний відкат.
- Англійський голосовий помічник (PTT) і англійські підказки навігації при українському інтерфейсі встановлюються разом з інтерфейсом (пункт GEM «встановити»). Українського голосу й розпізнавання мовлення немає. Перевірено на одному авто A4 B9 K3346/MU1438 (2026-11-06). Лише інтерфейс без голосу: `INSTALL` через `ACTION.txt`. Якщо стоїть v1.0.0: зробіть `RESTORE` і встановіть заново.
- Повний список англійських фраз для помічника: [docs/VOICE_COMMANDS_EN_UK.md](docs/VOICE_COMMANDS_EN_UK.md).

### Сумісність

Лише `MHI2_ER_AUG22_K3344` або `MHI2_ER_AUG22_K3346`, MU `1438`, HMI `HMI_AU_MIB2_H_EU_G22_C6_190300` (G22 / MLB Evo; A4, A5, Q5, Q7). Потрібні M.I.B. V3.6+ (на авто пробувалась V3.7.1) і SD-карта FAT32 у **SD1** (повнорозмірна, від 4 ГБ, без захисту від запису).
Інші MHI2 (зокрема A3 AU37x/P5089), MHI2Q, MIB3 та інші версії MU не підтримуються: інсталятор звіряє точний хеш образу HMI й зупиняється при розбіжності. Докладно: [яких авто стосується пакет](docs/COMPATIBILITY.md), [походження ресурсів](docs/A4_PROVENANCE.md).

### Українська у Virtual Cockpit

Українська в MMI не означає автоматично українську в кокпіті: панель приладів має власні мовні ресурси, цей пакет їх не встановлює й VC не перепрошиває.

| Авто / гілка VC | Версія VC | Результат |
| --- | --- | --- |
| A4/A5/Q5, AU491 | **0313** | Українську не підхопить: штатна версія відхиляє код мови 43 |
| A4/A5/Q5, AU491 | **0379** | **Працює на авто:** на A4 B9 (блок 8W5 920 790 D, H15, ПЗ 0379, оновлено з 0313) українська показується в кокпіті, 2026-10-31 |
| Q7, AU736 | **0310** | Українську не підхопить: бінарник відхиляє код мови 43 |
| Q7, AU736 | **0378**, **0416** | Мовна підтримка є за аналізом бінарників; на авто не перевірено |

H15 не є автоматичною забороною для 0379, але результати роботи компаса після оновлення суперечливі. Не вибирайте прошивку лише за номером версії. [Повне дослідження VC](docs/VC_COMPATIBILITY.md).

### Безкоштовне поширення

Автор поширює мод **безкоштовно для всіх**. **Продаж, перепродаж і заробіток заборонені**: не можна брати плату за пакет, доступ до нього, встановлення чи активацію або включати його в платні пакети й послуги. При поширенні зберігайте ці умови, авторство й посилання на [репозиторій](https://github.com/yety-ua/mhi2-ukrainian-localization). M.I.B. і ресурси третіх сторін мають власні ліцензії.

Ще: [скріншоти](docs/SCREENSHOTS.md) · [глибина локалізації](docs/LOCALIZATION_DEPTH.md) · [розробка й джерела](docs/DEVELOPMENT.md)

## English

> Source v1.1.3-rc.5 is under local review. Vehicle results below apply to earlier builds.
> On [US → EU conversions](https://github.com/yety-ua/mhi2-ukrainian-localization/issues/2), a matching HMI alone is insufficient.
> Stop if CHECK reports a different 2D00 or 0x280. The RC reports each mismatch individually.
> For v1.1.2 see the [diagnostic build](https://github.com/yety-ua/mhi2-ukrainian-localization/releases/tag/v1.1.3-diag.1).

A Ukrainian localization for the stock **Audi MHI2 K3344 / K3346 firmware on A4, A5, Q5 and Q7**: Ukrainian menu texts, a language entry with flag, a Ukrainian keyboard, and an English voice assistant and English navigation prompts (there is no Ukrainian voice). It installs from an SD card through [M.I.B.](https://github.com/Mr-MIBonk/M.I.B._More-Incredible-Bash); no firmware flash, and the original can be restored (`RESTORE`).

**K3344 / MU1438: adapted, but not yet tested in a vehicle.** Its archived HMI and stock language files exactly match K3346; all HMI, stock-file and dataset checks remain in place. For K3344, download the separate `mhi2-ukrainian-localization-k3344-k3346-v1.1.2.zip` and `.sha256`; the old v1.1.0 ZIP supports K3346 only.

**Verified on one car** (A4 B9, K3346 / MU1438): install, `RESTORE` and re-install from the SD card passed, and Ukrainian works in the MMI menus; the English voice assistant and navigation prompts were verified separately on the same car. Other cars and firmware versions are untested. Not every screen and command is translated ([details](docs/LOCALIZATION_DEPTH.md)).

The list keeps 19 languages. Ukrainian replaces Arabic (`ar_SA`). Keep the original list if you need Arabic.

### Quick install

1. Download the [stable ZIP and SHA-256 file](https://github.com/yety-ua/mhi2-ukrainian-localization/releases/tag/v1.1.2). Verify the checksum and prepare backups and recovery access using the [guide](docs/INSTALL_GUIDE.md).
2. M.I.B. must already be installed (its full folder on SD1). Unpack the archive and copy the **contents** of its `mod/` folder into the existing `mod/` on the card (do not replace `mod` itself).
3. Insert the card in SD1 → GEM → `m.i.b.` → `Advanced Settings` → **`Run individual script`**.
4. **Leave `ACTION.txt` at `CHECK`.** The first run checks status, the second shows prerequisites and the third performs the named action. Confirm the action before repeating. On error, stop and consult the guide.
   - Fresh unit: `CHECK PASS` → `INSTALL` (the UI and the English voice are installed together).
   - An earlier version of this package is installed (including v1.0.0, to get the voice): `CHECK` offers `RESTORE` → then `CHECK` → `INSTALL`.
5. After `SUCCESS: INSTALL` switch the ignition fully off (doors, lock, 3-5 minutes) and on. Choose "Українська" in Settings > MMI > Language. Test the assistant (PTT button on the steering wheel: it listens and speaks English) and the navigation prompts in English.

**First time with M.I.B.?** [Step-by-step guide](docs/INSTALL_GUIDE.md#english): glossary, safety net (telnet, backups), troubleshooting.
**Something went wrong?** Only `ROLLED BACK` confirms automatic rollback. With `PENDING`, do not reboot. Once the previous write has stopped, follow the recovery guide for `RESTORE`. Details: [reference](docs/INSTALL_GUIDE.md#reference-english).

### What is included

- Ukrainian MMI interface (22 modules, over 15,000 strings) with a language entry and flag.
- Keyboard: 33 Ukrainian letters (an alphabet band for the rotary/touch controller, not QWERTY), Cyrillic by default.
- Exact firmware and checksum verification, backups on the SD and the unit, automatic rollback.
- English voice (installed together with the UI by the GEM install item; UI only via `INSTALL` in `ACTION.txt`; if v1.0.0 is installed, run `RESTORE` and install again): English voice assistant (PTT) and English navigation prompts while the interface is Ukrainian. There is no Ukrainian voice or speech recognition. Verified on one A4 B9 K3346/MU1438 unit on 2026-11-06 (English female voice, also after a cold start). Without this component the voice assistant and navigation prompts follow the stock behaviour of the unit (on the tested car: German prompts, no assistant for English).
- Phrases to say are shown in English on the assistant screens (the assistant listens and speaks English); instructions for the user stay Ukrainian. Full parallel list: [docs/VOICE_COMMANDS_EN_UK.md](docs/VOICE_COMMANDS_EN_UK.md).
- Why English did not work on the stock unit: the language list marks `en_SA` (male voice) and the firmware then asks for an English voice that is not installed in the European voice set. The voice component fixes the voice number of `en_GB` to the installed female voice.

### Compatibility

Only `MHI2_ER_AUG22_K3344` or `MHI2_ER_AUG22_K3346`, MU `1438`, HMI `HMI_AU_MIB2_H_EU_G22_C6_190300` (G22 / MLB Evo; A4, A5, Q5, Q7). Needs M.I.B. V3.6+ (V3.7.1 was tried on the car) and a FAT32 SD card in **SD1** (full-size, 4 GB or more, not write-protected).
Other MHI2 (including A3 AU37x/P5089), MHI2Q, MIB3 and other MU versions are not supported: the installer checks the exact HMI image hash and stops on a mismatch. Details: [which cars the package fits](docs/COMPATIBILITY.md), [provenance](docs/A4_PROVENANCE.md).

### Ukrainian in Virtual Cockpit

Ukrainian MMI does not automatically make the cluster Ukrainian: the cluster has its own language resources, this package neither installs them nor flashes VC firmware.

| Models / VC family | VC software | Result |
| --- | --- | --- |
| A4/A5/Q5, AU491 | **0313** | No native Ukrainian: stock VC rejects language code 43 |
| A4/A5/Q5, AU491 | **0379** | **Works on a car:** on an A4 B9 (cluster 8W5 920 790 D, H15, SW 0379, updated from 0313) Ukrainian is shown in the cluster, 2026-10-31 |
| Q7, AU736 | **0310** | No native Ukrainian: inspected binary rejects language code 43 |
| Q7, AU736 | **0378**, **0416** | Language support found in binary analysis; not tested on a car |

H15 is not a proven blocker for 0379, but compass results after updates conflict. Do not pick firmware by version number alone. [Full VC research](docs/VC_COMPATIBILITY.md).

### Free distribution

The mod is provided **free of charge to everyone**. **Selling, reselling or making money from it is prohibited**: no charging for the package, access, installation or activation, and no inclusion in paid bundles or services. When sharing, keep these terms, attribution and a link to the [repository](https://github.com/yety-ua/mhi2-ukrainian-localization). M.I.B. and third-party resources keep their own licenses.

More: [screenshots](docs/SCREENSHOTS.md) · [localization depth](docs/LOCALIZATION_DEPTH.md) · [development and references](docs/DEVELOPMENT.md)
