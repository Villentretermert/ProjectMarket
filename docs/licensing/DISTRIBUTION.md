# Лицензии и подготовка к распространению

30 ноября: [четыре Alpine attribution gaps исследованы](ALPINE_ATTRIBUTION.md).
Добавлено scoped netbase 6.4 copyright для двух точных файлов baselayout-data;
83 файла доказательств и отдельная проверка. Полное авторство четырёх пакетов
остаётся открытым; исторические inventories/kits не переписаны.

24 ноября: [offline Go rebuild](GO_REBUILD.md) проверяет воспроизведение
двух Go binaries из переданных inputs с готовым закреплённым компилятором.
Bootstrap compiler и полный Docker/native rebuild остаются отдельными проверками.


24 ноября: [Go source supplement](GO_SOURCES.md) содержит весь go.sum union
двух builders, Go 1.26.10/gosu 1.19 source archives и автономную проверку.
Ранее добавлены PyPI/CPython sources; полный build closure, bootstrap и
оставшиеся attribution/release gaps всё ещё открыты.


3 ноября 2026. D49 фиксирует выбор владельцем Apache License 2.0 для собственного
кода MarkeTOB. Канонические [LICENSE](../../LICENSE) и [NOTICE](../../NOTICE)
скопированы в четыре Python-пакета. Сборки wheel включают оба файла и выражение
`License-Expression: Apache-2.0`. Получатели сторонних компонентов сохраняют
права и обязанности по лицензиям этих компонентов.

## Готовый результат

[Реестр](../../third_party/68958f1-native/inventory.json) привязан к immutable image IDs
API, бота, PostgreSQL и proxy. [Архив](../../third_party/68958f1-native/texts.tar.gz)
содержит 539 уникальных текстов. Сохранены их байты, исходные пути и SHA-256.
Debian binary packages сопоставлены с source package/version. Для Alpine
сохранены origin, версия, commit aports и заявленная лицензия.

Для Go проверено совпадение бинарников builder/runtime и module sums с `go.sum`.
`go mod verify` прошёл в обоих builders. Тексты взяты из этих проверенных caches.
Это список модулей бинарника с полными найденными файлами их лицензий,
включая дополнительные notices для исходных поддеревьев модулей.

Wheel `jsonschema_rs` не содержит найденного файла лицензии. Два совпадающих
MIT-текста извлечены из sdist 0.57.1 с SHA-256 из `uv.lock`. Они относятся к
исходному пакету. Добавлены уведомления source-lock inputs; точный linked Rust graph ещё не установлен.

[Результат Rust/C source collection](../task-results/PM-023-embedded-licenses-20261103.md)
сохраняет различие между исходными зависимостями и фактически связанным кодом.

[Дополнение 4 ноября](../task-results/PM-023-native-provenance-20261104.md):
добавлены version-matched Rust notices и libffi LICENSE; saved SBOM/ELF evidence
проверяется отдельно от точного binary linkage и воспроизводимости сборки.

Для передачи уведомлений приложите также дополнение для десяти Rust-пакетов.
Вместе оба архива содержат 546 различных текстов. Инструкция позволяет собрать
482 проверенных входных файла для Python и Rust. [Дополнение и команды](../../third_party/68958f1-crate-notices/README.md).

5 ноября подготовлен проверенный комплект Debian для всех 95 исходных версий. Получатель может проверить комплект без сети и распаковать любой пакет вместе с патчами. [Комплект и инструкция](../../third_party/debian-68958f1/README.md).

7 ноября [проверена замена psycopg-c](REPLACING_LIBRARIES.md) из изменённых C-исходников. Оба расширения загружены, все 13 групп TLS/DB/pool-проверок прошли. Сохранены исходный архив, изменённое дерево и результаты. Этот рецепт относится к Linux API.

8 ноября [собран единый комплект](SOURCE_HANDOVER.md). Исходники, уведомления,
Git-снимки и инструкция связаны манифестом с четырьмя image IDs. Комплект
проверен на Windows и в Linux без сети. Его охват partial и список открытых
пунктов сохранены внутри. [Квитанция](../task-results/assets/PM-023/handover-20261108/receipt.json).

24 ноября: [дополнение Python runtime](PYTHON_RUNTIME_SOURCES.md) содержит все
30 installed PyPI sdists, включая 24 ранее отсутствовавших. URL/size/SHA-256
из release lock и корневые PKG-INFO проверены; offline Windows/Linux PASS.
CPython/Go/build dependencies и полный rebuild остаются открытыми.

24 ноября: [CPython supplement](CPYTHON_SOURCES.md) содержит официальный
source tar 3.14.9 и observed build files. Source hash/лицензия/header совпали
с установленными API/ботом. Go/compiler/build closure и полный rebuild открыты.

## Следующие действия перед передачей образов

| Пункт | Состояние | Проверяемый результат |
| --- | --- | --- |
| Собственная лицензия | Готово | Apache-2.0 и полные LICENSE/NOTICE в четырёх wheel |
| Извлечение доступных текстов | Готово | 546 различных текстов в двух архивах, проверенные хеши и ссылки |
| Alpine | Частично | 28/32 packages с source notices, 20 origins и все checksum inputs проверены. Четыре attribution gaps открыты |
| Встроенный код | Частично | 450 registry inputs и 6 sdists проверены; 315 SBOM entries сопоставлены; Rust compiler evidence и libffi recipe сохранены. Все 10 пропущенных crate notices восстановлены. 3 декабря восстановлены пять workspace manifests и получены три Linux source graphs с неизменными locks. Открыты точный producer link map/rebuild и вложенные компоненты |
| Соответствующие исходники | Частично | Все 95 исходных пакетов Debian/PGDG и их патчи собраны и распакованы. Проверена замена psycopg-c получателем. Единый комплект собран и проверен. Открыты остальные исходные входы и рецепты полного rebuild |
| Проверка новых образов | Частично | schema-20261109 inventory/binding проверены; source tar включён в [локальный Docker-комплект](../task-results/PM-024-docker-kit-20261110.md). Остальные source/build gaps и внешняя приёмка сохраняются |
| Windows/Android и инструменты разработки | Отдельный охват | Уведомления фактических распространяемых бинарников этих платформ |

Для Alpine подготовлен отдельный локальный архив проверенных source inputs,
[результат](../task-results/PM-023-alpine-licenses-20261103.md). Четыре attribution gaps
и проверка воспроизводимости сборок открыты. Полные исходники системных пакетов
в текущий notice archive не входят.
Ссылки на upstream и source versions дают основу для их подготовки, но сами
по себе не заменяют выбранный способ выполнения условий передачи исходников.
Собственная Apache-2.0 также не отменяет проверку условий замены или повторного
связывания LGPL-библиотек в конечной поставке.

## Основания

- [Apache 2.0, разделы 3–4](https://www.apache.org/licenses/LICENSE-2.0)
  описывает патентную лицензию, сохранение лицензии/уведомлений и отметки изменений.
- [Текст LGPL v3 в psycopg 3.3.6](https://github.com/psycopg/psycopg/blob/3.3.6/LICENSE.txt)
  содержит условия для приложения и Combined Work, включая предоставление
  нужных материалов или подходящий механизм совместного использования библиотеки.
- [Debian Policy 12.5](https://www.debian.org/doc/debian-policy/ch-docs.html#copyright-information)
  определяет package copyright и ссылки на общие тексты лицензий. Поэтому
  collection сохраняет и package notices, и `/usr/share/common-licenses`.

Эта запись является инженерным перечнем материалов и открытых проверок.
Полная лицензионная готовность внешней поставки пока не подтверждена.
