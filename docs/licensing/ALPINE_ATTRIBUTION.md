# Атрибуция Alpine: проверенный охват

30 ноября 2026 · PM-023-ALPATTR · [GitHub #28](https://github.com/Villentretermert/ProjectMarket/issues/28).
Это инженерная проверка источников, не заключение о готовности всей поставки.

## Что установлено

| Пакет | Точный источник | Результат |
|---|---|---|
| alpine-baselayout 3.7.2-r0 | aports `15b3b78187b3808104f98f765e9632e0b09281a7` | GPL-2.0-only объявлена в рецепте; отдельного подтверждённого авторского уведомления для пакета не найдено |
| alpine-baselayout-data 3.7.2-r0 | Тот же рецепт; два входа netbase 6.4 | Найдено уведомление только для `/etc/protocols` и `/etc/services` |
| alpine-keys 2.6-r0 | aports `b9f23becced4d7b3ccc0fa0f28530243ccd314a0` | MIT объявлена; ключи публичные; полное уведомление пакета не установлено |
| alpine-release 3.23.7-r0 | alpine-base, aports `13bdc4d2587d70f0c94daf578deaafe046796112` | MIT объявлена; рецепт генерирует release data; полное уведомление пакета не установлено |

Имена сопровождающих не подставлены вместо правообладателей. Общий MIT template
не превратился в package notice. Четыре пробела на уровне целого пакета сохранены;
теперь для одного пакета есть подтверждённая часть сведений и точная граница её действия.

В [рецепте baselayout](https://github.com/alpinelinux/aports/blob/15b3b78187b3808104f98f765e9632e0b09281a7/main/alpine-baselayout/APKBUILD)
обе таблицы берутся из netbase 6.4 и перемещаются в подпакет `-data`.
Скачанный ранее [исходный архив Debian](https://deb.debian.org/debian/pool/main/n/netbase/netbase_6.4.tar.xz)
содержит эти же байты и `debian/copyright` с авторством и GPL-2.
Оба файла также побайтово совпали с содержимым установленного immutable proxy image.
Остальные файлы Alpine не получают это авторство автоматически.

Для [alpine-keys](https://github.com/alpinelinux/aports/blob/b9f23becced4d7b3ccc0fa0f28530243ccd314a0/main/alpine-keys/APKBUILD)
и [alpine-release](https://github.com/alpinelinux/aports/blob/13bdc4d2587d70f0c94daf578deaafe046796112/main/alpine-base/APKBUILD)
сохранены точные рецепты, каталоги и входные данные. Проверены также root/main
файлы каждого из трёх aports revisions: отдельного LICENSE/COPYING в этих
перечнях нет, в README/CODINGSTYLE не найден общий текст лицензирования.
Это ограниченный обзор названных файлов, не доказательство отсутствия любых
возможных уведомлений в истории или других проектах Alpine.

## Материалы и проверка

[Дополнение](../../third_party/alpine-attribution-schema-20261109/README.md)
содержит 83 файла доказательств, `review.json`, два текста уведомлений/условий,
рецепты, исходники и разрешённые наблюдения immutable image. Python-проверка:

```text
python -m scripts.alpine_attribution
python -m scripts.alpine_attribution --fetch-check
python -m scripts.alpine_attribution --probe --wsl Ubuntu
```

```mermaid
flowchart LR
    A[Proxy image ID] --> B[4 package identities]
    B --> C[3 exact aports revisions]
    C --> D[39 inputs + 9 tree listings + 27 ancestor files]
    D --> E[netbase 6.4: two identical source files]
    A --> F[Same two installed files]
    E --> G[Scoped copyright + GPL-2 terms]
    F --> G
    B --> H[4 package attribution gaps remain]
```

Исторические inventories и архивы не изменены. Передавать новый sidecar следует
дополнительно к прежним исходникам/уведомлениям. Снимки GitHub API не являются
подписанной аттестацией; hashes доказывают целостность сохранённого набора.
Debian source hash привязан к ранее проверенному manifest; подписи Debian
в этой подзадаче заново не проверялись.

## Следующие условия закрытия

Для закрытия package-level gaps нужно дополнительное upstream-подтверждение
области авторства/условий для оставшихся файлов либо иное проверенное решение
по составу будущей поставки. Обращения сопровождающим не отправлялись.
Повторный поиск тех же деклараций или переименование maintainer в copyright
не закрывают этот пункт. Независимые native/build и приёмочные проверки можно
продолжать по текущему плану, сохраняя четыре открытых вопроса в реестре.
