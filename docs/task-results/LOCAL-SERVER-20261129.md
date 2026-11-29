# Локальный сервер MarkeTOB · 29 ноября 2026

Прямой запрос владельца. [GitHub #39](https://github.com/Villentretermert/ProjectMarket/issues/39).
Операционная задача поверх PM-021, счётчик приёмки остаётся 19/24.

## Результат

Приложение доступно: [MarkeTOB](http://127.0.0.1:19000/app/).
Страница входа открыта владельцу в браузере. Можно войти в существующий локальный
аккаунт или выбрать Create account. Новые аккаунты не получают автоматически
доступ к закрытым демонстрационным каналам; его выдаёт владелец через Studio.

Четыре контейнера `marketob-pm021` уже работали: PostgreSQL, API/Web,
maintenance и Caddy. Все healthy; их пересоздание, миграции и замена образов
не потребовались. Существующие volumes, БД, CA и личные страницы сохранены.
API/maintenance остаются на проверенной поставке `schema-20261109`.

Два остановленных Python-бота запущены в фоне с прежними конфигурациями,
ключами и SQLite-журналами из `.local/pm021/preview-bots2/`:

- Каталог: 4 товара, опрос событий каждые 2,5 секунды; успешные циклы без ошибок.
- Новости: Meduza RSS, обновление каждые 300 секунд; получено 30 записей,
  опубликованы 5 новостных блоков и график дат.

## Проверки

- HTTP `/health/live`, `/health/ready`, `/app/`: 200; database=ok.
- Те же три маршрута на `https://localhost:8443`: 200, цепочка TLS проверена
  прежним CA без изменения хранилища доверия Windows.
- Четыре контейнера healthy, `restart: unless-stopped`; опубликованные порты
  привязаны к `127.0.0.1`, порт PostgreSQL на хост не публикуется.
- Edge: вход в существующий демонстрационный аккаунт, My Space, Hand soap,
  источник Meduza, Live и выход PASS; JavaScript page errors отсутствуют.
- Layout до и после браузерной проверки совпал. Новые заявки проверка не создаёт.
- У обоих ботов есть успешный цикл и пустой stderr. Проверена пара launcher/child
  у каждого Windows venv-процесса; это не два независимых издателя.

[Машинный результат](assets/LOCAL-SERVER-20261129/runtime.json).
Приватные журналы запуска, PID-файл и снимок экрана находятся в
`.local/local-server-20261129/` и не публикуются.

## Повторный запуск и остановка

Команды выполняются из корня ProjectMarket. Основной Docker-стенд:

```powershell
wsl -d Ubuntu -- docker compose --project-name marketob-pm021 --env-file .local/pm021/docker.env -f compose.yaml -f deploy/compose.local.yaml up --detach --no-build --wait --wait-timeout 120
```

На этом компьютере для фонового запуска обоих ботов сохранён локальный helper:

```powershell
& .local/local-server-20261129/start-bots.ps1
```

Он не запускает второй экземпляр уже работающего бота. Журналы и PID находятся
рядом с helper. После перезагрузки Windows боты требуют повторного запуска;
автозапуск через планировщик не настраивался. Docker восстанавливает контейнеры
при старте своего daemon, если они не были явно остановлены.

Для ручного запуска каждого бота в отдельном терминале вместо helper:

```powershell
.venv-dev/Scripts/python.exe -m marketob_bots.catalog --env-file .local/pm021/preview-bots2/catalog.env
.venv-dev/Scripts/python.exe -m marketob_bots.news --env-file .local/pm021/preview-bots2/news.env
```

Не запускайте их одновременно с уже работающими фоновыми экземплярами.
Перед остановкой Docker остановите этих ботов. Для текущего фонового запуска:

```powershell
Get-CimInstance Win32_Process -Filter "Name = 'python.exe'" |
  Where-Object { $_.CommandLine -match 'marketob_bots\.(catalog|news)' -and $_.CommandLine -match '\.local/pm021/preview-bots2/(catalog|news)\.env' } |
  ForEach-Object { Stop-Process -Id $_.ProcessId -ErrorAction SilentlyContinue }
wsl -d Ubuntu -- docker compose --project-name marketob-pm021 --env-file .local/pm021/docker.env -f compose.yaml -f deploy/compose.local.yaml stop
```

Volumes не удаляются. Доступ с телефона/LAN, облако, Android и полная нагрузочная
приёмка не входят в этот запуск. Полный набор тестов приложения повторно не
выполнялся: код продукта и версии образов не менялись.
