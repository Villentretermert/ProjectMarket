# Журнал изменений

## 2026-12-03 — итоговая презентация и результаты CI

- 75 редактируемых слайдов для клиента, продукта и CTO, новые экраны, схемы,
  конспект и MP4 2:41 с пояснениями. Каждый слайд просмотрен.
- Все четыре задания CI 47027729638 PASS: 584 Python-теста, 69 browser checks,
  Docker/HTTPS/HTTP2/backup/restore.
- Обновлены инструкция запуска, матрица оставшихся действий и source status;
  владелец и инженерные gaps разделены. Счётчик 19/24 и отсрочки сохранены.

## 2026-12-03 — PM-023/024: sources, проверяемая передача и локальный запуск

- Восстановлены пять недостающих jsonschema workspace manifests; добавлены
  проверка архивов и полный перечень сравнений с историческим sdist.
- Три Linux Cargo graphs разрешены offline/locked с первоначальными locks;
  source resolution отделено от недоказанного producer binary provenance.
- Собран единый комплект семи компонентов, 633 файла / 2 386 851 295 байт,
  standalone integrity verifier прошёл на Windows и Linux без сети.
- Добавлены повторяемый start_local_pilot.ps1 и START_HERE; повтор start
  сохраняет контейнеры. Первый Compose up пересоздал db/proxy, прежние
  volumes/образы/БД сохранены. Вход, данные и HTTP/HTTPS проверены.
- 35 новых тестов, Ruff/format/mypy138 PASS. Полный CI записывается отдельно.
- Записан новый изолированный Web/API/два Python-бота сценарий для презентации.
  Не закрыты Android, полный L2, внешняя/личная приёмка и native/build gaps.

## 2026-11-30 · PM-023-ALPATTR — проверяемая атрибуция Alpine

- Сохранены решения по четырём пакетам, точные aports revisions/inputs и ограниченный обзор родительских каталогов. Найдено netbase 6.4 copyright только для двух совпадающих source/runtime файлов; все четыре package-level gaps остаются открытыми.
- Добавлены отдельный evidence archive (83 файла), Python verifier/replay/probe, инструкция, таблица решений и схема. Исторические inventories/kits и рабочий пилот сохранены.
- 35 новых негативных/положительных тестов; 89 focused tests, Ruff/format/mypy133, offline Windows/Linux, повтор 76 публичных входов и immutable-image probe PASS. Все четыре задания CI 46337805166 на 2bd7cd7 PASS: 549 Python-тестов, 69 browser checks, Docker/HTTPS/backup/restore; новые проверки прошли на обеих ОС, 76 входов повторены на Linux.
- Полная PM-023, native/build/bootstrap и приёмочные условия открыты. Счётчик 19/24 и отсрочки сохраняются; сообщения сопровождающим не отправлялись.

## 2026-11-29 · LOCAL-SERVER — локальный сервер и боты

- По запросу владельца проверен и оставлен доступным существующий Docker-стенд на `http://127.0.0.1:19000/app/`; четыре контейнера healthy. Образы, БД, volumes и CA сохранены.
- Возобновлены каталог и Meduza RSS с прежними ключами/журналами; успешные циклы подтверждены. Фоновые процессы запускаются без окон.
- HTTP/readiness/Web, HTTPS с проверкой CA и браузерный вход/My Space/Live/logout PASS; layouts совпали, page errors отсутствуют. Новые заявки не создавались.
- Сохранены отчёт, безопасные результаты и инструкции запуска/остановки. Android/LAN/облако/L2 и счётчик 19/24 не меняются; автозапуск ботов после перезагрузки не настраивался.

## 2026-11-24 · PROJECT-REVIEW — полный обзор и видеодемонстрация

- По запросу владельца создана презентация из 68 редактируемых слайдов: клиентские сценарии, продукт и этапы, архитектура и технические сущности. Добавлены заметки, источники, конспект и реальные экраны.
- Записан новый сценарий на закреплённых Docker-образах с отдельной БД, тестовыми товарами/RSS и двумя настоящими Python-ботами. Ровно одна confirmed-заявка, отсутствие page errors, удаление временной среды PASS.
- Финальный MP4: 2:47, 1440 × 1000, русские пояснения поверх английского UI, без звука. Сохранены сценарий записи, таймкоды и машинные результаты.
- Все 68 слайдов просмотрены по отдельности; исправлены направление HTTP, разделение maintenance/backup, связи сущностей, маршрут регистрации и отмена до ACK. Полное декодирование видео и проверка кадров глав входят в отчёт.
- Код продукта и рабочая БД не изменены. Android/виджет/облако/Google/полный L2 и полная приёмка остаются открытыми. Счётчик 19/24 и G05 не меняются.
- План четырёх Alpine attribution gaps сохранён отдельно; работа переключена на обзор до реализации. GitHub #38 отслеживает материалы презентации.

## 2026-11-24 · PM-023-GOBUILD — пересборка Go без сети

- Добавлен Python recipe для компиляции Caddy/gosu из проверенного kit-03 в чистом закреплённом Go image.
- Обе сборки совпали с установленными SHA-256/build metadata; проверены UID/GID и HTTPS/HTTP2 с отрицательными TLS сценариями.
- Новый пустой volume, network=none, readonly containers, ограничение CPU/RAM; временные объекты компилятора на отдельном диске.
- 67 targeted tests (27 новых), Ruff/format/mypy131 PASS. Финальный recipe run-04 и четыре jobs CI 45421327206 на ca8b195 PASS: 514 Python-тестов, 69 browser checks, Web/API/bot, Docker/HTTPS/HTTP2/backup/restore. Linux подтвердил source/compiler/input/binary hashes.
- CI Python shell читает pin из проверенного Dockerfile: его временный script находится вне repository import path. Сбой прямого import воспроизведён локально; product/recipe code сохранён.
- Для Linux output bind mount новый каталог получает 0775, compiler container — группу владельца; root с cap_drop=ALL иначе получает Permission denied. Отказ и исправление проверены в отдельном Linux volume; добавлен вывод CI diagnostics.
- Повторные CI downloads отвергли один ZIP по pinned SHA; добавлены размер/SHA и отдельный диагностический refetch без замены отвергнутых входов. Windows/Linux refetch совпали; следующий CI успешно повторил весь source kit. Причина прежнего отказа не доказана; диагностика сохранена.
- Runtime и прежние kits сохранены; bootstrap/full-image/native gaps и полная приёмка открыты, 19/24.


## 2026-11-24 · PM-023-GO — исходные материалы Go

- Собраны 591 записи go.sum и Go/gosu sources; binary/build evidence связаны с установленными proxy/db.
- Python collector/probe/standalone verifier проверяют SHA-256/h1 без исполнения исходников.
- 91 targeted tests (40 новых), Ruff/format/mypy129, повторный probe и Windows/Linux offline PASS; Linux пересбор дал тот же manifest.
- 247 МБ, 584 файла локально; все четыре jobs CI 45412698032 на 96f275d PASS: 487 Python-тестов, Web/API/bot, Docker/HTTPS/HTTP2/backup/restore. Повторный сетевой сбор подтвердил опубликованный manifest.
- Полный локальный Windows прогон: 374 PASS/2 Linux-only skips; sandbox socketpair ожидание устранено запуском с loopback-доступом без изменений кода.
- Runtime и прежние комплекты сохранены; full rebuild/bootstrap/прочие gaps и PM-023 открыты, 19/24.


## 2026-11-24 · PM-023-CPY — исходный комплект CPython

- Собран официальный CPython 3.14.9, source SHA совпал с API/bot images и Python release.
- LICENSE/patchlevel совпали с установленными; сохранены compiler/build observations и standalone verifier.
- 51 targeted tests (22 новых), Ruff/format/mypy127 и повторный probe/Windows/Linux offline PASS; все четыре jobs CI 45402033433 PASS (447 Python-тестов, Web/Docker/restore).
- Исправлен различающийся порядок Path на Windows/Linux; повторные offline-сборки дали одинаковый manifest. CI теперь требует опубликованный SHA-256.
- Комплект kit-02 24,9 МБ локальный; runtime/БД и прежние kits сохранены. Полный rebuild/приёмка открыты, 19/24.

## 2026-11-24 · PM-023-PGDG — доступность закреплённых build inputs

- CI выявил исчезновение libpq5 18.6-1.pgdg12+2 из live PGDG.
- API и recipient replacement используют также официальный подписанный PGDG archive; прежние version pins сохранены.
- Оба .deb проверены; библиотека совпала с установленной. Локальная замена драйвера/13 групп и все четыре jobs CI 45396695801 PASS; рабочий runtime не заменён.

## 2026-11-24 · PM-023-PY — исходники Python runtime

- Собраны все 30 runtime sdists по inventory/uv.lock установленного release; 24 ранее отсутствовали.
- Добавлены standalone verifier, точный mapping и проверка PKG-INFO без выполнения package code.
- 85 targeted tests, Ruff/format/mypy125, offline Windows/Linux PASS; все четыре jobs CI 45396695801 PASS (425 Python-тестов, Web/Docker/restore).
- Архив локальный, прежние kits/runtime сохранены. Полное build closure/приёмка открыты, 19/24.

## 2026-11-10 — PM-024-R2 · переносимые Docker-образы

- Добавлены сборщик/standalone verifier Docker-комплекта и отдельный генератор
  новой приватной конфигурации. Четыре tagless tar, исходный архив и инструкции
  связываются внешним SHA-256 квитанции; Compose использует immutable IDs.
- 22 теста проверяют повреждение/подмену архива, лишние images/tags, несовпадение
  исходников, платформу, самостоятельный verifier и сохранность прежнего .env.
  Ruff/format/mypy123 PASS. Комплект около 1,76 ГБ собран; standalone Windows/Linux
  offline verification, четыре Docker load и новая Compose-копия прошли.
- HTTPS/Secure cookie, 4 товара/6 news/chart records, ответы confirmed/failed и
  сохранность после stop/up проверены. Временные ресурсы удалены; Container IDs
  рабочего пилота и API tags сохранились. [Результат](docs/task-results/PM-024-docker-kit-20261110.md).
- Все четыре задания CI 42849734668 на tooling 6fab0e6 PASS. Квитанция комплекта
  078418fb… опубликована; 15 файлов (включая receipt/SHA256SUMS), 1 764 728 433 байта.
- [План](docs/follow-ups/DOCKER-KIT-2026-11-10.md),
  [инструкция](docs/setup/DOCKER_KIT.md). Рабочий пилот и глобальный счётчик 19/24 сохранены.

## 2026-11-09 — PM-024-R1 · чистая копия текущих образов

- Добавлен `scripts.smoke_release`: recipe проверяется до запуска, сервисы
  закреплены по image IDs. Создаются отдельные БД/CA/порты и два HTTP-бота,
  после проверки удаляются только ресурсы нового проекта.
- На чистой копии прошли миграции, worker, HTTPS/CA/Secure cookie, image IDs,
  публикация товаров/RSS и закрытый доступ. 5 браузерных проверок PASS,
  0 JS errors; в БД ровно 1 confirmed-заявка от настоящего Docker-бота.
- Обновлены инструкция владельцу, текущий release в LOCAL_DELIVERY и
  [команды повторения](docs/setup/CURRENT_DELIVERY.md). Ruff/format/mypy120 PASS.
  [Результат и иллюстрации](docs/task-results/PM-024-clean-delivery-20261109.md).
- Все четыре задания итогового CI 42663866512 на ca772a3 PASS. После очистки
  тестового стека рабочие четыре сервиса healthy, API ready/database=ok.

## 2026-11-09 — PM-023-R1/R2 · LF в историческом recipe

- CI 42661445208 обнаружил, что новый binding использовал локальный CRLF-хеш
  старого recipe вместо сохранённых LF-байтов Git. Исторический Git-файл не
  меняется; исправлены binding/recipe новой поставки.
- При сборе теперь обязательно совпадение исторического файла с Git blob;
  добавлены регрессии на stale CRLF checkout и хеши всех материалов.
- 34 focused tests PASS. Первый архив c3ab3a24… сохраняется как диагностический;
  новый комплект 1a3dd882… (774 492 160 байт, tooling 0e8c986) прошёл автономную
  проверку Windows/Linux. Публичная текущая квитанция обновлена.

## 2026-11-09 — PM-023-R2 · выбор исходного комплекта

- Архиватор получил `--recipe`; исторический вариант остаётся по умолчанию.
  Recipe schema-20261109 проверяет release binding и переносит те же четыре
  source-архива с прежними SHA-256. Новый архив имеет отдельное имя/инструкцию.
- Добавлены семь проверок нового recipe и отказов на неверные образы, commit,
  gaps, путь, пропущенный binding и подменённые source inputs.
- 32 focused tests, Ruff/format/mypy119 PASS. Комплект 774 471 680 байт собран
  из tooling 75f61ab и исходного 896449b. Самостоятельная проверка Windows и
  Linux без сети — PASS; исторический архив также проверен и сохранён.
  [Квитанция и результат](docs/task-results/PM-023-source-kit-20261109.md).

## 2026-11-09 — PM-023-R1 · текущие образы и source evidence

- Повторно собраны 584 component entries/259 texts из schema-20261109; notices и
  native bytes сопоставлены с прежними материалами, собственный код — с 896449b.
- Добавлен проверяемый release binding и 10 проверок. 25 focused tests,
  Ruff/mypy119 PASS. Исторические gaps сохраняются.
- [Результат](docs/task-results/PM-023-release-binding-20261109.md); рабочие сервисы
  не менялись. Первая из трёх подзадач поставки, глобальный счётчик 19/24.

## 2026-11-09 — PM-023 · конкурентная инициализация схем

- Воспроизведена гонка временных warning-фильтров FastAPI/Pydantic при двух
  одновременных запусках API. `create_app` теперь последовательно завершает
  сборку маршрутов/OpenAPI до допуска запросов; HTTP-обработчики параллельны.
- Добавлен тест с управляемым чередованием, падающий на прежнем коде, и проверка
  четырёх одновременно работающих запросов/границ query-параметра. В pytest
  `UnsupportedFieldAttributeWarning` стал ошибкой; подавления не добавлено.
- 17 focused, 242 unit tests и Ruff/format/mypy117 PASS (2 Windows skip).
  Docker: 31 версия пакетов/54 пути OpenAPI сохранены, 8 параллельных factory
  вызовов прошли. Все четыре задания CI 42639942759 PASS: 355 Python/69 Chromium.
- Установлен API/worker schema-20261109 после backup/restore с совпадением
  29 таблиц/10 sequences. Исходная БД, DB/proxy/CA сохранены; четыре сервиса healthy.
  My Space/фото/Meduza/Live/390px/logout, HTTPS/HTTP2 проверены; news-бот работает.
  [Разбор и схема](docs/task-results/PM-023-schemas-20261109.md). 19/24 сохраняется.

## 2026-11-09 — S06 · Meduza RSS

- Новые конфигурации news-бота используют русскую Meduza RSS; английская редакция
  выбирается через `MARKETOB_RSS_URL`. Атрибуция привязана к точному URL, старая
  BBC-конфигурация поддерживается. Пять resource IDs, API и UI сохранены.
- Добавлена синтетическая publisher-shaped fixture: Unicode/HTML title, UTC-даты,
  опасные ссылки, игнорируемые статьи/изображения; проверены смена источника,
  повтор после перезапуска и сетевой/XML отказ без новых публикаций.
- 16 тестов ботов прошли; обе настоящие RSS-ленты прочитаны, по 30 записей с
  датами и ссылками. [Дизайн](docs/design/MEDUZA_RSS.md),
  [проверки и ограничения](docs/task-results/SR-meduza-20261109.md).
  Полный unit: 240 PASS/2 skip; Ruff/format/mypy116 PASS. Docker-образ собран.
  Все четыре задания CI 2cba029 PASS: 353 различных Python-теста/69 Chromium.
- RSS подключена к существующему news-боту после private env/SQLite backup.
  Проверены прежняя My Space без изменений layout, source links, Live/390px/logout,
  закрытый доступ и replay без новых ревизий. Запущен фоновый Python-бот раз в
  300 секунд; API/worker photos-20261108, DB/proxy/CA сохранены. Приложение не
  останавливалось; Docker-образ бота также проверен с реальной RSS. S06 завершена,
  issue #36 открыта для личной приёмки владельцем; счётчик 19/24.

## 2026-11-08 — S05 · фотографии товаров

- Добавлен необязательный bounded PNG в Product, Python-проверка и SDK helper
  подготовки без метаданных; schema/OpenAPI revision 1.1.1. Старые сообщения
  поддерживаются; image URL и внешние запросы не используются.
- Фото отображается в списке, карточке и каталоге My Space; alt и fallback
  сохраняют доступность. Исправлена обнаруженная на 360px обрезка CSS grid.
- Добавлены тесты файлов, реального ingest/replay/ACL и Web; сборки API/bot
  содержат новый модуль без изменения зависимостей и миграций.
- [Отчёт](docs/task-results/SR-product-photos-20261108.md),
  [контракт](docs/api/PRODUCT_IMAGES.md), [макет](docs/design/PRODUCT_PHOTOS.md).
  Все четыре задания CI b751c29 PASS: 348 Python/69 Chromium. Установлен
  `photos-20261108`; backup/restore 29 таблиц/10 sequences совпал, DB/proxy/CA
  сохранены. Прежняя My Space, фото, Live/logout, HTTPS/HTTP2 PASS.
  S05 завершена; счётчик 19/24 и отсрочки сохраняются.

## 2026-11-08 — S03/S04 · установка локального каталога

- После продолжения владельцем установлен API/worker `catalog-20261108`.
  Backup/restore совпал по 29 таблицам и 10 sequences; DB/proxy/CA сохранены.
- Первая попытка автоматически откатилась из-за задержки health proxy после
  остановки API; подтверждён прежний образ. Повторная установка с новой копией
  и ограниченным ожиданием завершилась успешно, четыре сервиса healthy.
- Прежний demo-аккаунт/My Space, каталог/поиск/Live/выход и HTTPS/HTTP2 прошли.
  Все четыре задания CI 9e2f464 также PASS. Новых миграций нет.
- S03/S04 отмечены завершёнными в плане; инструкции и [отчёт установки](docs/task-results/SR-block-catalog-20261108.md)
  обновлены. Это дополнение PM-016; глобальный счётчик остаётся 19/24.

## 2026-11-08 — S03/S04 · визуальный каталог блоков

- Показан и сохранён макет; добавлены превью опубликованных блоков, поиск/тип
  и Add to My Space. Данные источника проверяются до добавления; в каталоге нет покупок.
- Добавлены Check again без сброса layout, очистка превью при revoke/offline,
  защита от позднего ответа прежнего источника и наблюдение источника до добавления.
- 63 браузерных сценария PASS (9 новых), 15 foundation-тестов, Ruff/format/mypy112
  и JS syntax PASS. Собран Docker-кандидат; CI и локальная установка ещё выполняются.
- Обновлены инструкции и [отчёт с экранами](docs/task-results/SR-block-catalog-20261108.md).
  Изменений Bot API, PersonalPage schema и миграций нет; 19/24 сохраняется.
- Уточнена проверка позднего ответа: ожидание завершения route handlers перед
  проверкой выбранного источника. Добавлен `smoke_web --catalog-only` для девяти
  сценариев без повторения всей Web-приёмки; все девять повторно прошли локально.
- CI fe66d3d: четыре задания PASS, 310 различных Python-тестов и 63 Chromium-сценария.
  Проверены неизменные версии 31 runtime-пакета и байты 16 Web-файлов образа.
- Установка не запускалась: автоматическая проверка отклонила простой и изменение
  постоянных сервисов без отдельного разрешения владельца. Вопрос задан, 68958f1 сохранена.

## 2026-11-08 — PM-024 · короткая демонстрация My Space

- Записан реальный Web-сценарий на отдельной Docker-копии 68958f1: два канала,
  избранное, товар и новость в My Space, Card/порядок/Undo, Request purchase и Confirmed.
- Добавлены 76-секундное видео с русскими пояснениями, два снимка, результат проверок,
  инструкция самостоятельного повторения и Python/Playwright-сценарий записи.
- Пять групп UI-проверок прошли; ошибок JavaScript нет, SQL подтвердил ровно одну
  confirmed-заявку. Ruff/format/mypy112 и JS syntax прошли. Временный стенд удалён.
- Обновлены PM-024, STATUS и SR-2026-10-25; уточнён уже сделанный выбор Apache-2.0.
  Личная приёмка и полная PM-024 остаются открытыми, счётчик 19/24.
  [Видео и инструкция](docs/demos/my-space-20261108/README.md).

## 2026-11-08 — PM-023 · единый комплект исходных материалов

- Добавлены сборщик tar, отдельный проверяющий скрипт без внешних зависимостей,
  привязка к четырём image IDs и точным Git revisions.
- Рецепт фиксирует хеши четырёх исходных архивов и наборов уведомлений.
  В комплект включаются инструкция и явный перечень семи открытых направлений.
- 15 проверок целостности, автономного запуска и Git-снимков прошли; Ruff/format/mypy
  по 111 файлам прошли. Git-снимки сохраняют байты объектов при Windows autocrlf;
  каждый файл сверяется с tree. Реальный комплект проверен на Windows и в Linux
  без сети, включая уведомления и все 95 исходных версий Debian.
- На b8e5242 прошли все четыре задания [CI 42425558592](https://github.com/Villentretermert/ProjectMarket/actions/runs/42425558592): 310 различных Python-тестов, 54 сценария Chromium, Docker/HTTPS/HTTP2 и восстановление БД.
- [Комплект, квитанция и ограничения](docs/task-results/PM-023-handover-20261108.md).

## 2026-11-07 — PM-023 · проверка замены библиотеки

- Добавлены изолированная сборка изменённого psycopg-c, подтверждение загрузки
  обеих новых C-библиотек, сравнение прочих пакетов и повторение в CI.
- Подготовлены инструкция получателю, изменённые исходники и JSON-доказательства.
- Прошли 13 групп TLS/DB/pool-проверок, 11 тестов рецепта и Ruff/format/mypy
  по 109 файлам. Рабочая поставка остаётся 68958f1.
- На коммите b347869 прошли все четыре задания [CI 42397251222](https://github.com/Villentretermert/ProjectMarket/actions/runs/42397251222), 295 различных Python-тестов, 54 сценария Chromium, повторная сборка изменённого драйвера и Docker/HTTPS/HTTP2/restore.
- Полная готовность передачи и остальные материалы PM-023 остаются в работе.
  [Отчёт](docs/task-results/PM-023-replacement-20261107.md).

## 2026-11-05 — PM-023 · исходники Debian и PGDG

- Собраны 304 файла для 95 точных версий исходных пакетов из образов API, бота и БД. Подписи проверены ключами APT образа API.
- Добавлены сборщик, независимая офлайн-проверка tar, инструкция и проверка подписанных индексов в CI. Архив локально распакован штатным dpkg-source по всем 95 пакетам.
- При интеграционном прогоне исправлен тест подмены подписанного курсора. Выбранный символ теперь всегда отличается от исходного.
- На коммите b810c17 прошли 4 задания CI, 284 различных Python-теста, 54 сценария Chromium и проверка Docker с HTTPS/HTTP2 и восстановлением БД. [CI 41933635979](https://github.com/Villentretermert/ProjectMarket/actions/runs/41933635979).
- Добавлены семь тестов целостности. [Результаты](docs/task-results/PM-023-debian-sources-20261105.md).

## 2026-11-04 — PM-023 · восстановлены уведомления десяти Rust-пакетов

- Все 450 registry-записей Cargo получили ссылки на материалы соответствующей версии.
  Для десяти прежних пробелов сверены архивы, Git blobs и при необходимости файлы исходного дерева.
- В дополнении и основном наборе 546 уникальных текстов. Собран локальный архив
  из 482 проверенных исходных файлов и материалов. Команда повторной сборки опубликована.
- Прошли 70 тестов сборщиков и статические проверки по 105 файлам.
  Все четыре задания CI прошли, включая 277 Python-тестов, 54 сценария Chromium
  и повторную проверку исходников в Ubuntu. [Проверка в GitHub](https://github.com/Villentretermert/ProjectMarket/actions/runs/41749693035).
  [Отчёт](docs/task-results/PM-023-crate-gaps-20261104.md).

## 2026-11-04 — PM-023 · SBOM, Rust и libffi

- Проверены 315 registry occurrences из трёх wheel SBOM; сохранён all-target scope.
- Добавлены ELF compiler/static-symbol evidence, version-matched Rust library
  notices и libffi LICENSE из pinned release recipe. Набор расширен до 539 текстов.
- Добавлены повторяемый Python-сборщик, негативные проверки и offline CI.
  65 targeted tests, Ruff/format/mypy по 103 файлам и хеши PASS.
- [CI 41737007937](https://github.com/Villentretermert/ProjectMarket/actions/runs/41737007937) на 60d440d: все 4 задания PASS,
  272 Python / 54 Chromium, Docker/HTTPS/HTTP2/backup/restore.
  Прежние gaps и installed inventory сохранены; working release не менялся.
- [Отчёт](docs/task-results/PM-023-native-provenance-20261104.md) отделяет
  сохранённые свидетельства от недоказанного точного link map / byte rebuild.

## 2026-11-03 — PM-023 · Rust/C source notices Python-зависимостей

- Проверены 6 sdists, 450 crate archives, 5 wheel и 6 upstream notice files.
  Нативные файлы пяти wheel совпали с API image; 522 уникальных текста в sidecar.
- Добавлен повторяемый Python-сборщик и offline CI для полноты Cargo inputs,
  source associations, archive hashes и сохранения прежних пробелов.
- 35 targeted tests, Ruff/mypy по 101 файлу прошли. 10 source notice gaps,
  5 отсутствующих workspace manifests, exact build graph/toolchain и libffi
  provenance остаются открытыми. [Отчёт](docs/task-results/PM-023-embedded-licenses-20261103.md).
- [CI 41690800155](https://github.com/Villentretermert/ProjectMarket/actions/runs/41690800155) на b8a3203 прошёл все 4 задания:
  242 Python/54 Chromium, Docker/HTTPS/backup/restore и проверка notices на двух ОС.

## 2026-11-03 — PM-023 · Alpine source notices

- Добавлены уведомления для 28/32 Alpine packages из проверенных версий исходников.
  20 origins, 167 Git blobs, 152 SHA-512 inputs; 298 уникальных notice-текстов.
- Новый Python-сборщик проверяет привязку к image/package version, checksum inputs
  и byte ranges. APKBUILD и загруженный код не исполняются. CI проверяет associations.
- 20 targeted tests, Ruff/mypy по 99 файлам и 187 членов локального source-input archive PASS.
  Четыре upstream attribution gaps и полная source delivery остаются открытыми.
  [Отчёт](docs/task-results/PM-023-alpine-licenses-20261103.md).
- [CI 41687143893](https://github.com/Villentretermert/ProjectMarket/actions/runs/41687143893)
  на bf767d1: все 4 задания PASS, 227 различных Python-тестов и 54 Chromium-сценария.
  Docker/HTTPS/backup/restore и проверка notice associations на обеих ОС прошли.

## 2026-11-03 — PM-023 · Apache 2.0 и реестр сторонних уведомлений

- По двум ответам владельца выбрана Apache-2.0. Добавлены LICENSE/NOTICE,
  metadata и полные тексты в четыре Python wheel, разрешён их перенос в Docker build.
- Добавлен повторяемый сборщик notices из immutable images и matching Go builders.
  377 уникальных компонентов, 259 текстов. 32 Alpine notices и проверка встроенного
  кода/исходников остаются открытыми. jsonschema_rs дополнен текстом из locked sdist.
- 11 тестов сборщика, Ruff/mypy97files, offline lock/wheel build, проверка архивных
  хешей и требований прошли. CI проверяет notice archive и четыре wheel.
  [Отчёт](docs/task-results/PM-023-licenses-20261103.md).
  [CI41680762892](https://github.com/Villentretermert/ProjectMarket/actions/runs/41680762892) на e813e77 прошёл все4jobs,
  218 Python/54 Chromium и Docker/HTTPS/backup/restore. Рабочая поставка68958f1 сохранена.

## 2026-11-02 — PM-023 · Проверка отказа памяти и сертификатов OpenLDAP

- Проверены две ранее открытые записи в установленном образе. Для прямого DSN
  зафиксирован старт PostgreSQL, для дополнительного LDAP-профиля воспроизведены
  отказ копирования схемы и проверка имени при LDAPS-перенаправлении.
- В инструкцию добавлены настройки строгой проверки SAN и граница её действия.
  Все 22 сценария прошли. Четыре сервиса рабочего пилота healthy, HTTPS readiness 200.
  [Отчёт и машиночитаемые результаты](docs/task-results/PM-023-ldap-20261102.md).

## 2026-11-01 — PM-023: статический разбор Kerberos/OpenLDAP

- Разобраны30 новых package/advisory matches (12 CVE) после C-драйвера:
  28 not_actionable в границе закреплённого API image,2 needs_review,
  0 confirmed. Отсутствующие серверные компоненты, client/acceptor и варианты
  сборки проверены по source/package evidence и первичным advisories.
- Сохранены все исходные записи и повторы по пакетам; scanner276 и его
  настройки не изменены. Два LDAP proof gaps получили отдельные ranks/следующие шаги.
- [Отчёт](docs/task-results/PM-023-native-triage-20261101.md), JSON и GitHub issue
  обновлены. Это статическая оценка, не исправление28 CVE и не новый runtime test.
  Рабочая поставка68958f1 сохранена; PM-023 открыта,19/24, отсрочки неизменны.

## 2026-11-01 — PM-023: Linux psycopg с системными библиотеками

- API получает явные extras binary/c; native разработка сохраняет binary.
  Docker API/мигратор/maintenance выбирают C3.3.6, PGDG libpq18.6 и системный
  Debian OpenSSL3.0.22-1~deb12u2; build dependencies закреплены версиями/хешами.
- Inventory v2 проверяет dpkg ownership, loaded libraries и ldd зависимостей
  C extensions. Отдельная копия binary в C runtime считается пробелом.
- Добавлена изолированная TLS PostgreSQL проверка реального API image:
  положительные/отрицательные CA/hostname, JSONB, commit/rollback, оба пула,
  timeout, recovery и cancel_safe. Кандидат прошёл focused smoke.
- [Результат и оставшиеся границы](docs/task-results/PM-023-psycopg-c-20261101.md).
  CI41309440467 все4jobs PASS,207 Python/54 Chromium. Установлен68958f1:
  restore29таблиц/10sequences совпал, исходная БД/DB/proxy/CA сохранены,
  HTTPS/HTTP2 PASS,4services healthy; новых миграций нет, runner не запускался.
  API scanner246→276 за счёт30 Kerberos/LDAP package matches, без подавлений.
  Полная PM-023 открыта; Windows binary и недоказанный DTLS-path не закрыты.

## 2026-10-31 — PM-023: отдельные SSL-библиотеки psycopg

- Добавлен Python-инспектор загруженных libpq/libssl/libcrypto с проверкой
  принадлежности wheel, версиями и SHA-256. Системная SSL и SSL драйвера
  показаны отдельно; абсолютные пути/DSN/env не попадают в JSON.
- CI проверяет полноту inventory на Windows/Linux и внутри API image.
  Неполные данные возвращают exit2; complete не означает отсутствие CVE.
- Фактически: Linux API — libpq18.6/SSL3.5.8, Windows native —18.4/SSL3.6.4.
  14 focused tests, Ruff/mypy94files PASS; оба локальных inventory complete.
  Psycopg3.3.7 ещё unreleased; драйвер и рабочая поставка не заменялись.
- [Результат и границы](docs/task-results/PM-023-psycopg-20261031.md).
  CI41239002094 на665a00e все4jobs PASS,205 Python/54 Chromium; inventory PASS
  на Windows/Linux/API image. PM-023 открыта;19/24, отсрочки сохранены.

## 2026-10-31 — PM-023: Go-зависимости Caddy

- Обновлены chi5.4.0, go-jose/v4 4.1.7, x/net0.62.0 и их транзитивные
  зависимости; полный граф содержит девять изменений версий. Caddy2.11.7,
  Go1.26.10, base digest, APK packages и настройки HTTPS сохранены.
- Изолированный HTTPS/HTTP2, отказ без доверенного CA, healthcheck и UID10001
  PASS. 9 focused tests, Ruff check/format, mypy PASS. Trivy одной базой:
  proxy8→4 записи; четыре выбранных advisory matches отсутствуют.
- Три go-jose/v3 finding остаются; OpenPGP отсутствует в точном import graph,
  но исходная запись сканера сохранена. Эксплуатация приложения не заявлена.
  [Проверки и ограничения](docs/task-results/PM-023-dependencies-20261031.md).
- CI41215407434 все4jobs PASS,200 Python/54 Chromium; установлен proxy b202024.
  Backup/restore29таблиц/10sequences совпал; БД, остальные контейнеры и CA сохранены,
  HTTPS/HTTP2 PASS,4services healthy. Compose повторно запустил migrate: already
  current, новых миграций нет. Helper/runbook уточнены; исправлено прежнее
  утверждение30октября об отсутствии запуска мигратора. PM-023 открыта;19/24.

## 2026-10-30 — PM-023: curl/libcurl proxy

- По отдельному согласию владельца опубликован отчёт a88ef6a.
- Кандидат proxy обновляет только curl/libcurl до 8.23.0-r0; бинарник Caddy
  сохранён. Точные версии и контейнерный HTTPS/HTTP2 включены в CI; исправлено
  сохранение exit status клиента в обеих HTTP/2 проверках по review.
- Изолированный proxy/CA/HTTP2 PASS; 9 tests/Ruff/mypy PASS. Одна база Trivy
  показывает 56→8 записей, оба выбранных High устранены. Остаются 2 High,
  3 Medium и 3 Unknown в Go-компонентах. CI40998612689 — все4jobs PASS,
  200 Python/54 Chromium; установлен proxy750e506. Restore29таблиц/10sequences
  совпал, исходная БД/другие контейнеры/CA сохранены; HTTPS/HTTP2 PASS,
  4services healthy. Новые миграции не применялись.
- Уточнён psycopg: libpq18.6 и отдельная OpenSSL3.5.8; драйвер не менялся.
  [Результаты](docs/task-results/PM-023-dependencies-20261030.md).
- PM-023 открыта; 19/24. Android/облако/L2 остаются отложенными.

## 2026-10-27 — PM-023: остаточный triage и OpenSSL

- Статически разобраны137 High/Critical записей (24CVE):7 not_actionable по
  отсутствующему уязвимому компоненту,130 needs_review. Исходные findings
  не подавлены, подтверждённая эксплуатация не заявлена. Публичный реестр сохранён.
- Debian OpenSSL3.0.22-1~deb12u2 закреплён в API/DB/bot и Python build stages;
  manifests подтвердили только2 package changes, бинарник PostgreSQL сохранён.
  Сборки/33 tests/Ruff/mypy PASS,4 skips. Повторный audit убрал по2 выбранные
  записи и12 строк всех severity на образ. CI40532313119 все4jobs PASS,
  200 Python/54 Chromium. Установлен d53232e после проверенного restore:
  29таблиц/10sequences совпали, исходная БД сохранена. HTTPS/HTTP2, TLS issuer
  validation, existing My Space/Live/privacy/export PASS;4services healthy.
- Новый scanner DB добавил2 High curl/libcurl в неизменённом proxy. Найдена
  отдельная OpenSSL3.5.8 в wheel psycopg; она не обновляется apt. Это явно
  сохранённые следующие пункты, не объявленные исправленными.
- Android/облако/полный L2 отложены;19/24, G05 planned.

## 2026-10-25 — Ответы S01–S12 и продолжение зависимостей

- Сохранены все 12 ответов, D47 и запрос доработок: визуальный каталог блоков,
  фото товаров, Meduza RSS и короткое видео. Первый сценарий — My Space и ответы
  на заявки через Python-пример. Выбрана модель открытого кода без назначения лицензии.
- Владелец разрешил продолжить зависимости PM-023. Статический разбор 32 fixable
  High/Critical отделяет присутствие версии от доказанной эксплуатации.
  Proxy/gosu пересобраны Go1.26.10; x/net0.60.0/brotli1.2.1. Compose собирает
  собственный DB image; CI проверяет версии и реальный HTTP/2. Audit учитывает
  Dockerfile.db, runbooks обновлены. Сборки,9 audit tests,Ruff/mypy PASS;
  audit подтверждает отсутствие32 выбранных записей (всего79 меньше).
  CI40187348787: все4jobs PASS,200 Python/54 Chromium. Установлен dac119f после
  backup/restore со сверкой29таблиц/10sequences; исходная БД сохранена. Проверены
  HTTPS/HTTP2, существующий My Space/Live/privacy/export, права процессов и
  совпадение image IDs с audit. Все4services healthy. Независимый review без
  конкретных обходов/регрессий; остаются5 Critical/132 High основных образов.
- Счётчик 19/24, G05 planned. Android/облако/полный L2 не возобновлены.

## 2026-10-25 — Дополнительная презентация текущего статуса

- По запросу владельца сохранён обзор из 13 слайдов в PPTX и PDF, Markdown с
  источниками, схемой системы и пояснением компонентов/кода. Показаны реальные
  демонстрационные UI-снимки, 19/24 задач, CI: 200 Python/54 Chromium, установленная
  поставка 9afe3ec, восстановление БД и оставшиеся риски зависимостей.
- Источники сверены с репозиторием и GitHub #25/#28. Числа из проверок 24 октября
  не выданы за новые тесты. Подготовлены 12 отдельных вопросов после презентации.
- Проверены геометрия/структура PPTX, все 13 слайдов и PDF-страниц, локальные ссылки
  и арифметика сравнения. PDF содержит изображения слайдов, PPTX сохраняет
  редактируемые текст, таблицы и схемы. Microsoft PowerPoint не запускался.
- G05 остаётся planned, счётчик 19/24. Runtime, Android/облако и полный L2 не менялись.

## 2026-10-24 — PM-023: зависимости и обновление базовых образов

- Добавлен read-only `scripts.audit_dependencies`: allowlist manifests, полный
  охват lock/dev/platform и явных build pins, PyPI license metadata, Trivy image
  CVE/license inventory и CycloneDX. Неполная проверка возвращает exit2,
  найденные advisory — exit1; отсутствие известных advisory не означает приёмку.
- Первый полный снимок показал 0 advisory в lock/build pins, но устаревшие
  системные/vendored компоненты установленных образов. Подготовлены отдельные
  candidate с Python3.14.9, PostgreSQL18.6 и Caddy2.11.7, закреплённые digest.
  Runtime pip удалён из API/бота. CI и поставка переведены на9afe3ec/Python3.14.9.
- 9 целевых проверок инструмента, Ruff/mypy PASS. CI40128462069:200 Python/54 Chromium,
  все4jobs PASS. Backup18.4→restore18.6:29таблиц/10sequences совпали; исходная БД
  сохранена.4services healthy, HTTPS и existing demo Web/privacy/export PASS.
- В трёх основных images Critical rows28→6, общее число1098→751; остаточные
  Critical/High сохранены без подавления, требуют отдельного разбора до внешнего пилота.
  SBOM/инструкции/пояснение опубликованы. L2/Android/облако не возобновлялись;19/24.

## 2026-10-24 — PM-023: установка проверенного локального обновления

- Установлен a7deaab в marketob-pm021 после успешного CI: 191 Python tests / 54 browser scenarios.
  Backup восстановлен в отдельную БД:29 таблиц / 10 sequences совпали; исходная БД
  сохранена, migrate без изменений, API/worker/proxy/DB healthy.
- Проверены существующий demo login/My Space/Live/privacy/export/logout и HTTPS
  с доверенной CA/Secure cookie/удалением отдельного B2C fixture. Private backup
  остаётся в .local; другие приложения не менялись, L2 не возобновлялся.
- Обновлены инструкция владельцу, STATUS, README и отчёт. Полная PM-023 остаётся
  открытой, 19/24; Android/облако/нагрузочная приёмка по-прежнему отложены.

## 2026-10-24 — PM-023: личный экспорт и удаление после передачи workspace

- Сохранены ответы D46. Добавлены Web Data & privacy, явные JSON-проекции,
  guarded delete с паролем + DELETE и передача Owner → действующий Admin.
  Стирается личная настройка; workspace/боты остаются новому владельцу.
- Контракт1.1.0 (96 schemas/67 operations), ADR-0017 и инструкции обновлены;
  Bot API/wire1.0 и миграции не меняются. Smoke cleanup отзывает синтетических
  ботов и завершает сессии вместо запрещённого удаления владельца.
- 187 local tests PASS/4 Docker-only skips; schema25/targeted7 PASS;54 Edge
  scenarios PASS. CI 40078644698 на a7deaab:191 tests/54 Chromium, все 4 jobs PASS.
  Итог и ограничения в отчёте PM-023-account-privacy.
  L2/Android/облако остаются отложенными, задача не объявлена завершённой.

## 2026-10-24 — PM-023: ожидание завершения resync в браузерной проверке

- CI40076750756 прошёл Python/API/backend и Docker, но остановился в My Space
  на временном скрытии разрешённого источника. Assertion ждёт возвращения товара
  после resync; проверки отозванных данных сохранены. Runtime не менялся.

## 2026-10-24 — PM-023: разрешено исправление отзыва при полной очереди

- Ответ «Продолжай» после конкретного запроса разрешения зафиксирован как D45.
  Реализован атомарный resync-marker вместо fanout при изменении прав; обычный
  outbox для данных/результатов сохраняется. Добавлен ADR-0016 и описание 410/resync.
- Используется codex-security:fix-finding с независимым исследованием границы и
  одним review патча. L2/Android/облако не возобновляются; export/delete P1–P3 открыты.
- Исходная ошибка воспроизведена как429 на DELETE grant при20 000 pending rows.
  После исправления76 целевых тестов PASS, включая14 новых; дополнительные3 controls
  PASS. Проверены оба caps,9 путей, атомарный rollback, поздний commit, монотонный
  floor, no-op/denied и сохранность заявок/чужих событий. Тестовые ошибки initial
  idempotency key и ожидания ACK-state исправлены без изменения логики приложения.
- Реальный Edge Web/API/боты:49 scenarios PASS, включая настоящий resync_required и
  сохранение My Space. Independent review не нашёл конкретных bypasses/regressions;
  Ruff/format/mypy88 и ссылки/requirements PASS. Общий CI ещё ожидается.

## 2026-10-24 — PM-023: независимая проверка Web/API и приватности

- По команде «Делай следующие задачи» начата независимая часть PM-023; полный L2, Android и облако остаются отложенными. Счётчик 19/24, G05 не проведена.
- Статический Codex Security scan исходного f496ccd: просмотрены 56 файлов API, один Low finding зависимости отзыва доступа от ёмкости общей очереди. Исправлена no-op часть: одинаковая роль больше не создаёт уведомления. Общий revoke-path остаётся открытым; широкий патч дважды отклонён автоматической проверкой, предложение ожидает разрешения.
- Worker пакетно удаляет ненужные preferences/outbox metadata удалённых сущностей, сохраняя минимальные hints отзыва, чужие события, заявки и receipts. Web закрывает подтверждение покупки при отзыве источника. Миграции и API-контракты не менялись.
- Проверено: 29 targeted PostgreSQL/worker tests PASS, 48 Edge browser scenarios PASS, Ruff/format/mypy86 PASS. Отдельно3/3 SQL-эксперимента предложения — не приёмка неприменённого патча. Первый pytest имел6 setup errors из-за отсутствующего родительского temp-каталога; исправлена подготовка, полный целевой повтор успешен.
- Сохранены фактический снимок, результаты, прототип Data & privacy, описание реальных сроков/границ данных и список pinned зависимостей. Export и новый сценарий удаления не реализованы до ответов на3 отдельные карточки. Рабочий Docker6b3ffb5 не обновлялся.
- Commit3d82143: CI40045091707 прошёл все 4 jobs,81unit+90integration=171 Python tests и48 Chromium scenarios, Docker/HTTPS/restore PASS. Дополнительная browser assertion подтверждает отсутствие отправки заявки при отзыве. Проверка486 файлов на известные форматы токенов/закрытых ключей без совпадений. Сохранены CI evidence и отдельные ожидающие решения; hashes инвентаря нормализованы CRLF→LF для Windows/Linux.

## 2026-10-24 — PM-024: независимая инструкция передачи

- Подготовлен PILOT_HANDOFF: роли B2C/B2B/разработчика/оператора, текущий локальный URL, два Python-бота, сценарий приёмки двумя аккаунтами, backup/restore и release gates.
- Команды сверены с существующими CLI/runbooks; рабочие данные не изменялись. Это подготовка, не RC: Android, полный L2, завершение PM-023, G05 и ручная приёмка остаются открытыми. Обе issues остаются открытыми, счётчик19/24.

## 2026-10-24 — PM-022: нагрузочная приёмка отложена владельцем

- По ответу «Проверить на свободном компьютере позже» полный L2 остановлен после сохранения диагностического среза. В нём 83 234 HTTP-запроса за около13мин,4 ответа503; в момент снимка БД13 226 receipts. Это не завершённый L2 и не проверка restart/DOM.
- CPU общего компьютера достиг97–100%; задержки превысили цели. Посторонние программы не остановлены. Удалены только временный Docker project и его тестовые браузеры; рабочий пилот здоров.
- Частая проверка worker теперь загружает только стандартную библиотеку до ветки `--health`. Полный API/валидаторы импортируются только при настоящем запуске worker. Команда Compose и правила heartbeat сохранены, откат на старые образы совместим.
- Пять проверок heartbeat/import isolation PASS; Ruff/format/mypy85 PASS. Первая повторная попытка pytest упёрлась в sandbox temp, повтор с каталогом внутри проекта успешен. CI40037429124 для d4bd845:все 4 jobs PASS,167 Python-тестов/47 браузерных сценариев; requirements30/stories16/Q17 PASS. Проверка474 файлов на известные форматы токенов/закрытых ключей без совпадений.
- Образы d4bd845 собраны отдельно. Три сравнения в Docker: медиана тела health probe с импортами2001→148мс, без времени запуска Docker/процесса. Рабочий пилот остаётся на6b3ffb5 до следующей приёмки.
- PM-022 остаётся in_progress,19/24. G05 ещё не проводится, следующая PM-задача не начата; Android/облако и нагрузочная приёмка отложены.

## 2026-10-24 — PM-022: проверка двух API-процессов

- Два API-процесса прошли120с+burst:2 000/2 000 rendered,live p95=2.084с/p99=2.886с,сервер ingest443.539мс/read359.409мс,0 ошибок;5 100 точных ID после restart. Результат сохранён; запущен полный1800с, приёмка пока открыта. Дополнены Docker-инструкция и подготовленный источник G05 без создания презентации до приёмки.
- CI2008583: все 4 jobs PASS,162 Python-теста и47 браузерных сценариев. Нагрузочный измеритель требует явный Docker release, проверяет распределение HTTP между2 PID и собирает CPU/RAM/PIDs контейнеров отдельно от общего хоста; Ruff/mypy83 PASS.
- Docker-rehearsal не прошёл: live p95=5.260с; все5 100ID сохранены после restart, контейнеры собственной fixture удалены. Рабочий пилот сохранён.
- Диагностический GIL-профиль показал затраты на psycopg, HTTP/event loop и FastAPI; профиль тормозит исследуемый процесс и не является SLO-тестом. API использовал около117% одного ядра и104MiB/512MiB.
- Добавлены два API-процесса в Docker через Uvicorn factory. Суммарный бюджет подключений остаётся32primary+8auxiliary; native по умолчанию один процесс. Общие rotating-файлы для нескольких процессов запрещены, Docker stdout ограничен log driver. JSON содержит process ID для проверки распределения. Результат производительности ещё не принят.
- Native startup,76unit,метрики нескольких PID и неполное окно логов проверены. Docker API лог ограничен100MiB на контейнер; экспорт benchmark делится на10MiB файлы. Контейнерная fixture имеет те же memory/PID limits,проверяет loopback DB до загрузки.

## 2026-10-24 — PM-022: второй полный native прогон и целевой Docker-стенд

- Повтор подтвердил все33 100ID после restart и корректный burst, но скорость не прошла:live p95=3.777с,808 промежуточных revisions не показаны. Полный отчёт сохранён; задача не закрыта.
- Добавлен DockerLab: собственный временный Compose project/volume, ограниченные контейнеры и сбор JSON-логов; рабочий marketob-pm021 не затрагивается. Проверяется реальная Docker-поставка, сначала коротко, затем полный профиль при успехе. Ruff/mypy83 PASS.
- Резервная копия текущего schema11 создана и проверена отдельно от pre-upgrade; реальный disk_reserve_low на C: зафиксирован в обезличенном JSON.

## 2026-10-23 — PM-022: начата проверка эксплуатации и мощности

- Начата следующая разрешённая локальная задача: JSON-логи без содержимого запросов, отчёт метрик/alerts, ограничение очередей и истории, L2/burst на отдельном стенде.
- Принятый профиль: 100 ботов, 100 активных Web-клиентов, 1 000 сообщений/мин 30 минут; затем 3 000/мин 60 секунд. MAU не используется как concurrency.
- Работающий Docker-пилот сохраняется. Android/облако отложены. Приёмка PM-022 и G05 ещё не выполнены.
- Добавлены JSON-логи с allowlist полей и ротацией, CLI метрик/alerts, migration011 с учётом history bytes и floor очистки outbox, лимиты history/заявок/источников и backpressure. Старые квитанции не удаляются раньше срока ради новой записи.
- Диагностическая подготовка100 браузеров выявила стоимость открытия PostgreSQL-соединений на каждый запрос. Добавлены отдельные bounded pools для основных и вложенных quota/dispatch транзакций (psycopg-pool3.3.3), закрываемые вместе с API. Измерения после исправления ещё выполняются.
- После профилирования Message schema компилируется jsonschema-rs0.57.1 без изменения контракта. Повторная репетиция100 клиентов:2 000/2 000 отображены, live p95=1.988с/p99=2.144с, ingest HTTP p95=149мс. Unit75 PASS, backup/operations12 PASS, затронутые API/validator41 PASS; полный30мин L2 и CI пока не завершены.
- CI выявил Windows-only WinDLL в type-check Linux для измерителя ресурсов: заменён guard на sys.platform. Добавлен регрессионный тест восстановления worker из заполненного outbox с одновременно просроченной заявкой. API-поведение текущего L2 не меняется.

- Для L2 добавлена точная SQL-сверка ожидаемых пар bot/message ID после рестарта; результат полного прогона ещё ожидается. Подготовлен исходник G05, который отказывается создавать презентацию до принятого полного L2.

- Первый полный L2:30 000/30 000 rendered, live p95=1.986с/p99=2.094с; burst дал32 сетевых тайм-аута клиенту, но SQL подтвердил все33 100 ожидаемых ID. Прогон не принят. Исправлен повтор неизвестного исхода в измерителе (тот же ID/body), сохранение диагностики до assertions и внутренняя сверка ID. API не изменён; назначен полный повтор. Helpers включены в Ruff/mypy:82 файла PASS.

- Локальный Docker обновлён на6b3ffb5 через backup прежнего schema10 и restore в новую marketob_pm022. Прежние БД/env сохранены;7 таблиц сверены,11 migrations,HTTPS/Secure session/CLI gauges PASS. Первый полный прогон после отдельного restart подтвердил все33 100ID; удалена только его временная схема. Повторный полный L2 продолжается.

## 2026-10-23 — PM-021: локальная поставка и проверенное восстановление

- По прямому ответу владельца начата независимая Web/API/worker-поставка; Android остаётся отложенным.
- Реализованы Python backup/verify/restore, Compose local HTTPS, tags/DB switch, restart/resource limits, readiness по миграциям и отказ старого кода от более новой БД.
- Найден и использован существующий Docker внутри Ubuntu WSL; реальные build/start, TLS/Secure session, боты, backup/restore, HTTP replay и restart PASS. Исходная БД и посторонние контейнеры сохранены.
- Код c62c630: CI39948316689, 153 tests / 47 Chromium scenarios, все4 jobs PASS. Итог/снимки/runbooks в docs/task-results/PM-021.md. Завершено19/24, после G04:3/4; PM-022 → G05 после20. Android deferred.

## 2026-10-19 — PLAN-000: исходное планирование

- Зафиксированы рабочий регламент, отдельные вопросы владельцу и правила презентаций после каждых четырёх выполненных задач.
- Подготовлены 24 задачи пилота Android/Web/Docker и 4 задачи дальнейшего развития с зависимостями, приоритетами, результатами и критериями проверки.
- Описаны предложенные компоненты, сущности, API ботов, шаблоны интерфейсов и предварительные пользовательские сценарии.
- Создан демонстрационный макет; он не является работающим приложением.
- Учтены ответы Q01–Q17: название MarkeTOB, точный объём пилота, Google, self-service B2B, новости/товары/графики, заявки, обмен layout, новостной виджет, live/push, APK/Play и проектный предел 1 000 сообщений/мин.
- Выбор frontend, регион и бюджет пока открыты. Реализация PM-задач не начиналась.
- Проверки структуры плана и публикации фиксируются в `docs/PLAN_VALIDATION.md`.
- Созданы и сверены 35 GitHub Issues: 28 задач и 7 контрольных точек. Локальный реестр содержит прямые ссылки; скрипт синхронизации повторно не создаёт уже найденные задачи.
- Проверены структура зависимостей, локальные ссылки, Python/JavaScript syntax и отсутствие известных форматов секретов. Полная визуальная проверка макета ограничена доступом браузера к локальному серверу.

## 2026-10-21 — PM-001: требования локального пилота

- По указанию владельца первый запуск перенесён с облака на локальный компьютер; Docker-переносимость, Android/Web и APK/AAB сохранены. PM-021/024 и соответствующие решения обновлены.
- Добавлены 30 требований с проверяемыми сценариями, 16 пользовательских историй и карта исходных требований/ответов.
- Заданы инженерные SLO, три нагрузочных профиля, burst, начальные лимиты, retention и TTL; они явно отделены от результатов измерений и ответов владельца.
- Добавлена схема локального запуска с USB/LAN режимом, границами Google/Firebase и отдельными процессами ботов.
- Android-телефон доступен; Google/Firebase проект создаёт владелец по инструкции. Облачные регион и бюджет отложены.
- Проверки и фактический результат сохраняются в docs/task-results/PM-001.md.

## 2026-10-21 — PM-002: локальный режим и проверка Python-клиента (в работе)

- Последний ответ владельца отменяет необходимость Firebase сейчас: Google-вход и background push отложены, локальные аккаунты/сессии и live-события включены в задачи PM-006/018/019. Исторические ответы сохранены; текущие матрица, решения и описание обновлены.
- Добавлен Flet spike: каталог, новости, график/табличные значения, маршруты, сохранение избранного и явный demo-профиль. Это прототип с синтетическими данными, без готовой авторизации/backend.
- 14 тестов маршрутов и ограниченного формата локальных настроек прошли. Проверка браузера и сборок продолжается; Android/виджет пока не доказаны.
- Выявлены несовместимые зависимости динамического Flet (FastAPI/Starlette), неправильный socket-mode при view=None и ошибка Dart hook на Windows-пути SDK с пробелами. Исправлен HTTP-запуск; воспроизводимая Web-сборка проверяется отдельно.
- Инструкция Google/Firebase помечена отложенной. Подробные результаты будут в docs/task-results/PM-002.md; задача остаётся открытой.

## 2026-10-21 — PM-002: Web-приёмка и отложенный Android

- По прямому ответу владельца Android-сборка/USB отложены; SDK-лицензии не приняты. Текущий scope PM-002 изменён на Web+архитектуру, native gate явно перенесён в PM-019/020. Это не приёмка первоначального Android-критерия.
- Выбран HTML/CSS/JS Web runtime после практического сравнения с Flet. Backend/SDK/боты остаются Python. Добавлены ADR, инструкции двух spike, исходники Android-оболочки и настоящего AppWidget provider (ещё непроверенные).
- Web build из lock, npm audit, базовая доступность, 360px layout, избранное/chart persistence и reload при остановленном сервере проверены. Flet dynamic проверен; static runtime failures сохранены как ограничение.
- Скриншоты и фактические результаты находятся в docs/task-results/PM-002.md. Счётчик 2/4; дальше дизайн и контракт, затем G01.
- Исправлена публикация относительных Markdown-ссылок в GitHub issues: они теперь указывают на файлы репозитория.

## 2026-10-21 — PM-003: интерактивный дизайн (в работе)

- Создан отдельный адаптивный макет полного UX: Channels, каталог/новости/график, заявки, Studio, My Space, share/import и mockup виджета. Backend отсутствует; все операции и данные обозначены как демонстрационные.
- Добавлены условия Loading/Empty/Offline/Error/Revoked/Unavailable/Unsupported, явное время/источник, клавиатурный skip-link и touch targets.
- Сценарий импорта разделяет layout и grants: в preview Carol не получает закрытые данные Bob. Дизайн-имитация не считается серверной проверкой прав.
- Браузерная приёмка и визуальные доказательства выполняются до закрытия PM-003.

## 2026-10-21 · PM-003 завершена

Английский интерактивный UX: Channels, Studio, My Space, обмен оформлением, заявка, локальный вход и макет виджета. Проверены desktop/mobile сценарии, 12 цветовых пар, клавиатура и каталог 320 px. Исправлены повторная заявка и отображение закрытого источника. Сценарии и доказательства сохранены; API, native widget и настоящая аутентификация ещё не реализованы.

## 2026-10-21 · PM-004 начата

Уточняются схемы OpenAPI/JSON Schema и английский протокол HTTP-ботов. Реального API пока нет; сценарии надёжности проверяются на контрактной модели.

## 2026-10-21 · PM-004 завершена

Зафиксированы 44 операции и 64 схемы API 1.0, английский протокол/quickstart, 20 примеров и Python-модель ошибок/повторов/доставки. OpenAPI валиден, 25 тестов прошли. Ключи, права и данные исключены из layout; ACK отделён от результата. Это контракт, не запущенный сервер. Счётчик 4/4: далее обязательная презентация G01 и отдельные вопросы.

## 2026-10-21 · G01 представлена, ожидаются ответы

Сохранены PPTX (9 редактируемых слайдов), PDF-копия, разбор кода/сущностей/системы и следующие PM-005–008. Все слайды и страницы визуально просмотрены; PDF собран из отрисовок после ошибки штатного font export. Заданы 12 отдельных вопросов. Ответ 1 принят: сохранить текущую плотность UI. G01 остаётся открытой, PM-005 не начата.

G01: .gitattributes фиксирует PDF/PPTX/изображения как binary, чтобы Git не менял окончания строк экспортированных файлов.

## 2026-10-22 — G01: переход к PM-005

- Сохранено явное указание владельца перейти к следующей задаче; G01 закрыта согласно пункту 7 регламента. Неотвеченные вопросы сохранены отдельно от рабочих допущений.
- PM-005 начата: воспроизводимый FastAPI-каркас, конфигурация, health, локальный Compose и реальные CI-проверки. Android и облачные сервисы остаются отложенными.

## 2026-10-22 — PM-005: каркас и локальное окружение (проверка)

- Создан uv workspace: Python 3.14.7, FastAPI, настройки без обязательных секретов, CLI с loopback по умолчанию. Health разделяет живой процесс и готовность PostgreSQL, ошибки не раскрывают DSN.
- PM-004 перенесён в packages/contracts без изменения схем/протокола; обновлены ссылки. Для клиента, SDK и ботов зафиксированы отдельные границы; HTTP-пробник работает отдельным процессом.
- Добавлены закреплённые Dockerfile/Compose, случайный локальный пароль без перезаписи .env, volume PostgreSQL, изоляция runtime от исходных секретов и dev-пакетов. Docker локально отсутствует; контейнерный smoke выполняется в CI.
- Добавлены реальные GitHub Actions для Windows/Linux: lint, format, strict typing, unit/contract tests, запуск чистого процесса; отдельная сборка Compose и проверка отказа/восстановления БД.
- Локально: 39 passed, 1 optional PostgreSQL test skipped; lint и typing проходят. Итоговые CI/startup-доказательства будут записаны в результат PM-005 после выполнения.

- Первый Linux CI подтвердил Docker/PostgreSQL, но обнаружил отсутствие корня репозитория в pytest console-entrypoint при импорте scripts.dev_env. Явный pytest pythonpath исправляет одинаковый запуск через CLI/модуль; команда CI локально повторена: 39 passed.

## 2026-10-22 — PM-005: приёмка

- 39 unit/contract tests прошли локально и в CI на Windows/Linux; lint, format и strict typing PASS. Чистый git archive без .env/venv устанавливается по lockfile и запускает HTTP.
- Linux Docker CI собрал минимальный непривилегированный образ, подтвердил PostgreSQL readiness, отказ/восстановление БД и restart API. Локальная установка Docker не выполнялась. Отчёт, выдержки и ссылка CI сохранены в результате задачи.
- Обновлены STATUS/ROADMAP/README, инструкция запуска, GitHub task и счётчик: 5/24, 1/4 до G02. AGENTS отсылает к актуальному счётчику вместо устаревшего нуля.
- По новому указанию владельца далее выполняются PM-006–008 по очереди; затем G02.

## 2026-10-22 — PM-006: локальная identity (в работе)

- Начаты миграции PostgreSQL для пользователей, сессий, личных B2B организаций, членства и grants; локальная регистрация, вход и отзыв сессии. Запланированы реальные проверки двух аккаунтов, CSRF/origin, rate limit и разграничения прав.

- Реализованы Argon2id, 24-часовые opaque sessions, origin/CSRF, общий безопасный Error envelope, ограниченный JSON transport, PostgreSQL rate windows, личный B2B workspace и owner membership, exact username lookup, grants и подписанные курсоры. Удаление аккаунта реализовано как явно описанная деактивация.
- Миграции SQL транзакционные, с checksum/advisory lock; Compose запускает отдельный migrate service. Контракт 1.0.1 расширен аддитивно до 67 схем/48 плановых операций; runtime не объявляет будущие маршруты готовыми.
- Подготовлена отдельная PostgreSQL 18.6 в .local без системной службы. Кириллица в пути initdb обходится коротким Windows-путём. 58 тестов и настоящий HTTP identity smoke локально прошли; CI-проверка обновлённого контейнера продолжается.

## 2026-10-22 · PM-006 принято / PM-007 начало

PM-006: все четыре CI jobs PASS на `94a2cf3`, локально 58 tests и HTTP smoke PASS; issue закрывается с доказательствами. PM-007: начаты registry, bootstrap/operational credentials и серверные права. Зависимость PM-006 проверена; новый пользовательский UI пока не подключён.

## 2026-10-22 · PM-007 registry и ключи

Реализованы registry, одноразовый bootstrap, scoped operational keys, rotation/revoke, last_seen, signed inventory и квоты. Контракт 1.0.2 добавляет два read endpoints без изменения существующих ответов. 64 локальных теста PASS, включая двойной обмен на PostgreSQL; HTTP smoke расширен для Docker. CI приёмка впереди.

## 2026-10-22 · PM-008 приём и хранение

Добавлены черновик канала, schema-validated text/data/event/delete, idempotency/versions/tombstones, атомарные receipt/history/outbox и token buckets. Retention worker включён в Compose. 9 новых PostgreSQL сценариев PASS; 100 реальных HTTP сообщений за 3.384s, p95 222.53ms; restart/replay/revoke PASS. Устаревший тест отсутствия messages обновлён. Длительная нагрузка и UI пока не проверяются; CI приёмка впереди.

## 2026-10-22 · PM-007 принято

Все четыре CI jobs PASS на `ab48d25`; issue закрывается с результатами lifecycle/изолированных ключей/конкурентного обмена. Следующая PM-008 реализуется на проверенной зависимости.

## 2026-10-22 · PM-008 проверка запуска maintenance

Первый CI: Python Windows/Linux и PostgreSQL PASS, Docker остановился на Compose --wait без healthcheck нового maintenance-сервиса. Добавлен heartbeat последнего успешного прохода и отдельная --health проверка (130 секунд). Failed database pass не обновляет heartbeat. Docker прогон повторяется; функциональные 73 tests локально PASS.

## 2026-10-22 · PM-008 состав Docker-образа

После успешного healthcheck и HTTP identity/bot smoke проверка минимального образа обнаружила лишнюю reference model. Dockerfile теперь явно копирует только runtime API и два файла schema package; .dockerignore дополнительно исключает остальные contract sources. В CI у каждого packaging assert собственная причина.

## 2026-10-22 · PM-008 принято / G02

Финальный `6f62ac5`: все четыре CI jobs PASS, 47 unit/contract + 26 PostgreSQL tests, Docker HTTP burst/restart/revoke/retention. Локально 73 tests PASS и проверка heartbeat PASS. PM-008 закрывается. G02: 10 проверенных слайдов PPTX, PDF-копия для чтения, системный дизайн, пояснения к коду и 12 отдельных вопросов. Ответы ожидаются; PM-009 не начата. STATUS/ROADMAP/README и checkpoint-счётчик обновлены: 8/24, 4/4 после G01.

## 2026-10-22 · G02 / PM-009 — ответы и начало следующего блока

Сохранены 12 ответов владельца, закрыта G02, разрешены PM-009–012. Командные роли включены в PM-014 с обязательной проверкой PM-023. Уточнены RSS, каталог, Selected users, Request purchase/quantity=1 и напоминания ключей. History worker изменён с 7 на 30 дней; тест границ 29/31 день подготовлен, результат проверки будет в PM-009. Android/облако остаются отложенными.

## 2026-10-22 · PM-009 — версии, публикация и чтение каналов

Добавлены migration 004, immutable channel_versions, отдельная draft visibility, publish/preview/rollback, owner inventories и consumer snapshot. ETag проверяется после прав, запросы no-store; удалённые/несовместимые и неиспользуемые источники исключены. Контракт 1.0.3, руководство CHANNELS.md, ADR-0007 и HTTP smoke в Docker CI. Первый прогон: 78 PASS/2 FAIL (ожидание кода отключённого канала и описание поля схемы), оба исправлены. Итоговые результаты будут в PM-009.

## 2026-10-22 · PM-009 — приёмка

81 локальный тест, HTTP lifecycle, Ruff/format/mypy/совместимость пакетов PASS. Commit e38dc57: CI 39825150008, все 4 jobs PASS, включая контейнерный HTTP и восстановление БД. Сохранены доказательства, PM-009 принята, счётчик 9/24 (1/4 после G02). Далее PM-010.

## 2026-10-22 · PM-010 — начало заявок

Начата реализация атомарных action/event/outbox, отдельных GET/ACK/result, durable idempotency и обработки отзыва/таймаутов. G02: только Request purchase, quantity=1, без оплаты/корзины. Дизайн доставки сохраняет события до ACK и незавершённые заявки до результата.

## 2026-10-22 · PM-010 — delivery и конкурентный отзыв

Добавлены migration 005, actions.py/request_state.py, durable события/квитанции результатов, async long poll без удержания соединений, timeout/retention worker, hooks для grant/visibility/account/bot/channel revocation. Проверен порядок organization→bot→channel→request с учётом FK. Добавлены API guide/ADR, PostgreSQL tests и двухфазный HTTP restart smoke; CI auth quota 100 только для синтетического общего IP, normal default 10 сохранён. Первые 8 action tests PASS; полный набор проверяется.

## 2026-10-22 · PM-010 — проверка grant/deactivation

После полного локального набора 94 PASS и CI c49a6c4 (39828023837, success) при чтении кода найден потенциально обратный порядок блокировок grant и деактивации пользователя с pending-заявкой. Grant теперь проверяет target user до channel. Добавлен race test; связанные actions/identity/channels 32 PASS, Ruff/format/mypy PASS. Следующий CI проверит финальную правку.

## 2026-10-22 · PM-010 — приёмка

Финальный commit c9396c5: CI 39828592091 completed/success, 48 integration + 47 unit/contract, все 4 jobs PASS. Контейнерный HTTP/DB outage/restart сохраняет pending/ACKed заявки и дедупликацию результатов. Доказательства сохранены, PM-010 принята: 10/24, 2/4 после G02. Далее PM-011 SDK и два бота.

## 2026-10-22 · PM-011 — SDK и пилотные боты

Начаты отдельный Python HTTP SDK и два процесса ботов без доступа к БД платформы. План: журнал SQLite для повторов/ACK/result, синтетический каталог повседневных товаров, настраиваемый RSS (NASA проверен HTTP 200, 10 записей) и offline fixture, отдельный Dockerfile/profile.

## 2026-10-22 — PM-011: SDK и два независимых бота

- Добавлен typed HTTP SDK с bounded JSON/schema validation, retries 429/503/transport с прежним body, запретом redirects и безопасными ошибками. Bootstrap exchange не повторяется автоматически.
- Каталог повседневных товаров и RSS/Atom бот используют собственные SQLite journals; inbox до ACK, demo ledger до result, recovery без повторного эффекта. RSS имеет offline fixture, безопасный XML parser и график окна публикаций.
- Добавлены отдельный bot Dockerfile/Compose profile, owner provisioning через HTTP, process/container smoke и Telegram adapter. DB credentials не передаются ботам; API Docker build учитывает новые workspace packages.
- Локально 117 тестов PASS (102.18s), в том числе 22 SDK/journal/XML; реальные два процесса PASS: 4 товара, 5 новостей+график, key isolation, private access, confirmed/failed и restart. Ruff/mypy/traceability PASS. Один предупреждающий Pydantic alias warning в конкурентном тесте; функциональных отказов нет. Контейнерная проверка ожидает CI.

- PM-011 CI выявил Linux-only mypy ошибку обращения к Windows CREATE_NO_WINDOW; заменено переносимым getattr. Локально mypy --platform linux и Windows, Ruff PASS.

- PM-011 принята: code 49110ee, CI 39833237430, все 4 jobs PASS; 117 tests и оба Python/Docker smoke PASS. Счётчик 11/24, после G02 3/4.

## 2026-10-22 — PM-012: интеграционный стенд (в работе)

- Начата воспроизводимая проверка API/maintenance/bot process crash и открытого потока 1000 сообщений/мин с отдельной тестовой схемой PostgreSQL. Полный L2 30 минут/100 UI clients и live latency остаются PM-018/022; здесь baseline API и сохранность.

- Устранены устаревшие формулировки Google-входа в планах PM-013/015: текущий пилот использует согласованный локальный вход. CHECKPOINTS приведён к принятым ответам G02; scope будущих задач не расширен.

- PM-012 baseline PASS: 3000/3000 за180.139с, 100 bot identities, 10 read sessions, 1549/1549 чтений, p95 ingest295.02мс/read253.76мс. После API restart все3000 receipt/outbox и100 latest revisions сохранены. CI выявил неверное ожидание503 на искусственный SQL trigger error; контрактно верный ответ500/internal_error, ожидание исправлено.

- PM-012 принята: b3c00f4/CI39835253441,4 jobs PASS,117 tests, fault lab и local/CI paced load PASS. Завершено12/24, после G02 4/4. Начата G03, дальнейшие PM-задачи ждут обсуждения.

## 2026-10-22 — G03: презентация результатов

- Подготовлены 10 слайдов PPTX, PDF для просмотра, Markdown с разбором кода/сущностей и системная схема. Показаны готовые PM-009–012 и отложенные UI/Android/live/backup/L2 проверки.
- Проверены все слайды и PDF-страницы, исправлены подписи стрелок. PPTX содержит 5 редактируемых таблиц и 2 схемы; PDF растровый. Нативный PowerPoint не открывался.
- Подготовлены 13 отдельных вопросов по ролям, поведению Web и следующему блоку. G03 остаётся открытой до ответов либо явного разрешения продолжить.

- G03 показана владельцу; 13 вопросов отправлены отдельными карточками. Ответов пока нет, следующие задачи не начаты.

## 2026-10-22 · G03 / PM-013–016

Сохранены все 13 ответов, закрыта G03, начата PM-013. Уточнены роли, начальный экран/виды блоков, подтверждение заявки, ручное избранное, autosave/Undo и общие новости. Счётчик остаётся 12/24: новые задачи ещё не приняты.

## 2026-10-22 · PM-013 · Working Web

Web /app/ включён в Python API/wheel/Docker: local login, каналы, news/product/chart, подтверждение Request purchase, реальные статусы и восстановление того же запроса после потери ответа. Безопасный текст/HTTPS, CSP, loading/empty/error/offline, адаптивность и keyboard. BBC World вместо NASA по G03, list/article по умолчанию. 118 Python/PG tests PASS; 14 браузерных сценариев Edge PASS, 360/1440px, SQL проверка отсутствия дубля. CI Linux/Docker/Chromium ещё ожидается. Studio/My Space пока явно отмечены до следующих задач.

## 2026-10-22 · PM-013 accepted / PM-014 started

CI 39846617703 на 79a3f979: Ubuntu/Windows, PostgreSQL/Chromium и Docker PASS. 118 distinct Python/PG tests, 14 browser scenarios. Скриншоты пересняты после загрузки sidebar; повторный Edge PASS. PM-013 закрыта, счётчик 13/24, после G03 1/4. Начата PM-014 по разрешению полного блока.

## 2026-10-22 · PM-014 · Studio implementation

Добавлена миграция 006 и серверная матрица Owner/Admin/Editor: workspace membership, точный username, защита единственного владельца, изоляция workspace/cursors, немедленный отзыв после commit. Editor публикует/откатывает оформление; audience и grants ограничены Owner/Admin. Контракт 1.0.4 добавляет workspace/member/audience API без изменения wire 1.0. Studio подключает bots/keys/pages/team, preview/publication/rollback и expiry reminders. Проверки и приёмка выполняются; PM-014 ещё открыта.

## 2026-10-22 · PM-014 · Local validation

125 Python/PG/contract tests PASS (184.76s), 24 Edge UI scenarios PASS. Проверены конкурирующий отзыв, обе стадии заявки, новая сессия, audience draft vs published и все три роли. Исправлены переход после выдачи credential, доступные имена select и вертикальное размещение expiry banner. При 429 UI показывает Retry-After; обычные read quotas сохранены. Документация и реальные экраны сохранены; CI ещё ожидается.

## 2026-10-22 · PM-015 implementation

Начата разрешённая PM-015: избранное с синхронизацией аккаунта, ручным порядком и маркерами прочитанных ревизий. Макет и политика скрытия недоступных данных показаны до реализации. Максимум 100 каналов; конкурентная перестановка проверяет версию списка. PM-014 пока ожидает финальный браузерный job CI.
## 2026-10-22 · PM-014/015 CI setup

CI 39851029904: три jobs PASS; integration прошёл PostgreSQL/backend checks, но timeout во время загрузки apt fonts с azure.archive.ubuntu.com до браузерного прогона. Playwright теперь скачивает Chromium без повторной apt-установки имеющихся на hosted Ubuntu библиотек. Браузерные проверки сохранены полностью; следующий CI проверит runtime. Локально PM-015: 29 Edge сценариев PASS.
## 2026-10-22 · PM-015 local validation

Избранное реализовано в PostgreSQL и Web; контракт 1.0.5, 84 schemas / 61 operations. 130 Python/contract/PG tests PASS (200,67с), 29 Edge scenarios PASS; Ruff/mypy Windows/Linux PASS. Три фактических экрана проверены. Сначала тест выявил неподключённые валидаторы новых запросов; исправлено. Описания полей схем дополнены и весь набор повторно пройден. Приёмка ожидает CI.

## 2026-10-22 · PM-014 accepted

CI 39853394634 на b4c26cb прошёл все 4 jobs: 125 distinct tests, 24 Chromium scenarios, backend fault/load и Docker. PM-014 закрыта; 14/24, после G03 2/4. PM-015 code 70d31e0 подготовлен к CI после 130 локальных tests и 29 Edge scenarios.

## 2026-10-22 · PM-016 started

На основе завершённой реализации PM-015 (130 локальных tests/29 Edge PASS; CI в финальной проверке) начат My Space. Макет показан заранее и сохранён в docs/design/MY_SPACE.md: ссылки на опубликованные блоки, автосохранение/Undo, конфликт версий, 20 страниц/50 блоков/20 Undo шагов как инженерные ограничения пилота.

## 2026-10-22 · PM-015 accepted

CI 39854053654 на aa9e792: все 4 jobs PASS, 130 distinct tests, 29 Chromium scenarios и Docker/backend. PM-015 закрыта; 15/24, после G03 3/4. PM-016 выполняется по разрешению всего блока.

## 2026-10-22 · PM-016: личные страницы и проверка источников

Добавлены миграция 008, CRUD/snapshot My Space, отдельный layout, compatible views, autosave/Undo и восстановление после потерянного ответа. Текущие права проверяются для каждого блока; исходные B2B страницы не меняются. Контракт 1.0.6, 86 схем/62 specified operations. 36 Edge scenarios PASS; финальная серверная/CI проверка продолжается. Визуально исправлены текст новости при compact density и мобильные оси графика. Обмен, idle updates, Android и облако пока не реализованы/отложены.

## 2026-10-22 · PM-016 accepted / G04

PM-016 принята на f2dcde7: CI 39858054474 все 4 jobs PASS, 137 distinct tests, 36 Chromium scenarios; Edge и 137 локальных tests PASS. Завершён блок PM-013–016, счётчик 16/24. G04 содержит PPTX/PDF, фактические экраны, матрицу ролей, разбор компонентов/сущностей и готовности, следующие задачи и 13 отдельных вопросов. Ответы ожидаются; PM-017 не начинается. Android/облако остаются отложены.

## 2026-10-23 · G04 / PM-017 start

Принято указание «Продолжай»; G04 закрыта с явным перечнем рабочих допущений, PM-017 начата. PM-018 разрешена следующей; Android/облако сохраняют отсрочку. Счётчик остаётся 16/24 до приёмки.

## 2026-10-23 · PM-017 implementation

Добавлены migration009, Share/Import API/UI, сохранение назначения ссылки при входе, preview с проверкой прав, независимые копии, version guard, replay, сроки и отзыв. Контракт1.0.7 (87схем/63operations). Пять новых PG tests PASS; полная регрессия/визуальная проверка продолжаются. Ссылка локального сервера не предоставляет другу сетевой доступ автоматически.
# 2026-10-23 · PM-017 final verification

Import fixes the code and preview while an uncertain request is retried, preserving
one idempotent intent. Linux CI exposed a My Space title-edit race: a late source
picker repaint could overwrite text before blur. Repaints now preserve the focused
title. Final browser and CI verification follows; the initial Linux browser run failed.


## 2026-10-23 · PM-017 accepted / PM-018

PM-017 принята: 142 tests, 41 browser scenarios; [final CI](https://github.com/Villentretermert/ProjectMarket/actions/runs/39924166312) all four PASS. Счётчик17/24, послеG04 1/4. PM-018 начата: предварительный макет, polling2s, delivery order after commit, session cursors/preferences; runtime проверяется далее.
# 2026-10-23 · PM-018 implementation

Migration010/updates.py add post-commit delivery ordering, rolling session cursor,
bounded scans, current authorization, own preferences and actor-only request hints.
Grant/team restoration emits refresh hints. Contract1.0.8:87schemas/64operations.
Web polls every2s, resyncs after failure/expiry, clears inaccessible sources and
preserves title/layout/Undo. Events controls wait for saved preferences before
allowing edits. Automatic request status uses GET. Added real PG/browser scenarios
and ten-browser L1 measurement; final acceptance evidence follows.

## 2026-10-23 · PM-018 verification refinements

Fixed Events loading controls and aligned checkbox labels; Live uses a calm green
status. Added browser replay-dedup/offline timing and an optional focused live suite,
plus persisted-cursor/concurrent dispatcher coverage for personal-page interests.
PM-023 explicitly tracks outbox/preferences cleanup and cursor floor after retention.

## 2026-10-23 · PM-018 browser synchronization

The Events regression test now waits for the persisted checked state before
unchecking. Playwright may skip uncheck on the initial disabled/empty control;
production controls already remain disabled until preferences load. Initial Linux
run exposed this test race; the final run verifies the actual change to events[].
## 2026-10-23 · PM-018 repeated authorization invalidation

Edge exposed a fast revoke/restore/revoke race: an independent picker snapshot could
restore DOM content while a repeated revoke hint was deduplicated. Every denial now
clears affected content even for repeated hints; dedup only suppresses redundant
network refresh/notifications. Picker failures paint the cleared state immediately,
before changing request generations. Focused and full browser checks are repeated.

## 2026-10-23 · PM-018 sidebar revocation

Access denial now also replaces the matching sidebar title immediately, before
snapshot refresh. Browser acceptance waits for both cleared content and sidebar
metadata before capturing the revoked state.


## 2026-10-23 · PM-018 accepted

[Final CI](https://github.com/Villentretermert/ProjectMarket/actions/runs/39929710247) on5c20d9f: all4 jobs PASS,147 tests / 47 Chromium scenarios. Edge47 PASS. L1 10bots/10clients/100msg/min/900s:1500/1500 rendered, p95 2467ms/p99 2625ms, no HTTP/page errors. Reconnect2371ms, offline840ms. Reports/screens/API/ADR saved, counters18/24 and G04 2/4. Android/background/cloud remain deferred; no G05 until four completions.
