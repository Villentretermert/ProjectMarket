# Восстановленные manifests и графы Linux

3 декабря 2026 · PM-023 / [#40](https://github.com/Villentretermert/ProjectMarket/issues/40).

Пять manifests jsonschema восстановлены из официального `python-v0.57.1`,
commit `5f2f3f341f20a9460caef88f017d10ce2dc91227`. Сохранены полный архив
upstream и прежний sdist, 859 побайтовых совпадений, три отличающихся и 14
отсутствующих по тому же пути файлов. Два отличия Cargo.toml затрагивают
только README. Версии всех пяти восстановленных пакетов совпадают с исходным
Cargo.lock. [Набор и проверка](../../third_party/workspace-schema-20261109/README.md).

## Фактическая проверка Linux

После добавления отсутствующих каталогов из release archive Cargo разрешил
все три проекта на Linux **без изменения исходных lock-файлов**. Прежнее
удаление 58 записей jsonschema и Windows host больше не нужны.

| Проект | Rust/Cargo | Уникальные name/version в выборке | Результат |
|---|---|---:|---|
| jsonschema-rs 0.57.1 | 1.98.1 | 179 | PASS |
| pydantic-core 2.50.1 | 1.99.0 | 86 | PASS |
| rpds-py 2026.9.1 | 1.99.0 | 18 | PASS |

Выборка: `--target x86_64-unknown-linux-gnu --edges normal,build`, стандартные
features из manifests, `--offline --locked`. Это граф разрешения исходников,
а не список доказанно связанных машинных функций или итоговых компонентов wheel.
Cargo прямо [ограничивает соответствие tree фактической сборке](https://doc.rust-lang.org/cargo/commands/cargo-tree.html#feature-unification).
Дополнительные producer flags, PGO и link-time elimination здесь не воспроизведены.

450 crate archives проверены по прежним SHA-256. Два набора rustc/Cargo/std
связаны с закреплёнными channel manifests и проверены до выполнения.
Свежий Docker volume, отсутствие сети, readonly root, drop ALL capabilities,
2 CPU/3 GiB/256 процессов. Runtime image закреплён, рабочие БД/тома не подключены.
Контейнер и созданный volume удалены. Полный повтор рецептом дал те же результаты.
[Отчёт и деревья](../task-results/assets/PM-023/native-workspace-20261203/result.json).

## Повторение

Для текущего рабочего checkout подготовлены проверенные caches:
`.local/pm023/embedded-notices/sources/` и
`.local/pm023/native-provenance/sources/`, два сохранённых Rust channel manifests.
Нужны Windows/WSL Ubuntu, Docker и установленный immutable API image.

```powershell
.venv-dev/Scripts/python.exe -m scripts.workspace_sources
.venv-dev/Scripts/python.exe -m scripts.native_graph --output .local/native-graph-new
```

Рецепт принимает только новый каталог под `.local`. Недостающий Cargo архив
скачивается по закреплённому channel manifest и сверяется по SHA-256.
Разрешение графа выполняется уже без сети. В результате остаются проверенные
`linux-inputs.tar` и текстовые деревья; package build scripts не запускаются.

## Что остаётся открытым

Недостающие workspace manifests и возможность разрешить Linux source graph
теперь проверены. Точный граф producer build/link и повтор готовых нативных wheel
не установлены. Получение upstream attestations/флагов/профилей или новая
собственная сборка с отдельной приёмкой остаются разными способами дальнейшей
работы. Старые binary evidence и четыре Alpine attribution gaps сохранены.
Полный автономный bootstrap компиляторов не является результатом этой проверки.
