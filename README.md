# stop-slop-ru

Навык для русскоязычной редактуры и письма. Он убирает воду, канцелярит, шаблонную композицию и безличный тон, но сохраняет факты, регистр и авторский ход мысли.

`stop-slop-ru` не определяет авторство, не обходит детекторы и не добавляет подробности, которых нет в исходнике. Когда фактов не хватает, он ставит `[уточнить: ...]`.

## Что внутри

- четыре режима: полная редактура, написание с нуля, аудит и точечная редактура;
- шесть жанров: отчет руководству, пост в соцсети, деловое письмо, статья/лонгрид, новость и email-рассылка;
- обязательные референсы для маркеров и структуры, дополнительные примеры и исследовательская основа;
- `eval/cases.md` с baseline и регрессионными кейсами;
- стандартные Python-тесты для состава пакета и контракта скилла.

## Прямая установка

Сначала выберите каталог для своей среды. В каждом случае нужен весь каталог `stop-slop-ru`, а не один `SKILL.md`.

| Среда | Пользовательский каталог | Каталог проекта | Нативный способ |
|---|---|---|---|
| Codex | `~/.agents/skills/stop-slop-ru` | `.agents/skills/stop-slop-ru` | `$skill-installer install <Git URL>` |
| Claude Code | `~/.claude/skills/stop-slop-ru` | `.claude/skills/stop-slop-ru` | Клонировать полный каталог |
| Gemini CLI | `~/.gemini/skills/stop-slop-ru` или `~/.agents/skills/stop-slop-ru` | `.gemini/skills/stop-slop-ru` или `.agents/skills/stop-slop-ru` | `gemini skills install <Git URL>` |
| Cursor | `~/.cursor/skills/stop-slop-ru` или `~/.agents/skills/stop-slop-ru` | `.cursor/skills/stop-slop-ru` или `.agents/skills/stop-slop-ru` | Клонировать полный каталог |
| OpenCode | `~/.config/opencode/skills/stop-slop-ru` или `~/.agents/skills/stop-slop-ru` | `.opencode/skills/stop-slop-ru` или `.agents/skills/stop-slop-ru` | Клонировать полный каталог |

Например, общий пользовательский путь для Codex, Gemini CLI, Cursor и OpenCode:

```bash
mkdir -p ~/.agents/skills
git clone https://github.com/serg-shcherbak/stop-slop-ru.git ~/.agents/skills/stop-slop-ru
```

Для Claude Code используйте его нативный каталог:

```bash
mkdir -p ~/.claude/skills
git clone https://github.com/serg-shcherbak/stop-slop-ru.git ~/.claude/skills/stop-slop-ru
```

Перед клонированием убедитесь, что целевой каталог не занят другой версией навыка. После установки перезапустите агента, если навык не появился автоматически. В Gemini CLI можно выполнить `/skills reload`.

Официальные правила каталогов и нативных установщиков: [Codex](https://developers.openai.com/codex/skills), [Claude Code](https://code.claude.com/docs/en/skills), [Gemini CLI](https://geminicli.com/docs/cli/using-agent-skills/), [Cursor](https://cursor.com/docs/skills), [OpenCode](https://dev.opencode.ai/docs/skills). Пути проверены 10 июля 2026 года.

## Один клон и симлинки

Этот вариант удобен на macOS и Linux, если навык нужен нескольким агентам. Храните один полный клон в нейтральном каталоге и ссылайтесь на каталог навыка целиком. Не делайте симлинк на отдельный `SKILL.md`: тогда сломаются относительные ссылки на `references/`.

```bash
mkdir -p ~/.local/share/agent-skills
git clone https://github.com/serg-shcherbak/stop-slop-ru.git ~/.local/share/agent-skills/stop-slop-ru

mkdir -p ~/.agents/skills ~/.claude/skills
ln -s ~/.local/share/agent-skills/stop-slop-ru ~/.agents/skills/stop-slop-ru
ln -s ~/.local/share/agent-skills/stop-slop-ru ~/.claude/skills/stop-slop-ru
```

Первый симлинк подходит для Codex, Gemini CLI, Cursor и OpenCode; второй — для Claude Code. Перед `ln -s` проверьте, что по целевому пути нет существующего файла или каталога.

Проверьте установку:

```bash
test -f ~/.agents/skills/stop-slop-ru/SKILL.md
test -f ~/.agents/skills/stop-slop-ru/references/phrases.md
ls -ld ~/.agents/skills/stop-slop-ru ~/.claude/skills/stop-slop-ru
```

Обновление затрагивает один клон:

```bash
git -C ~/.local/share/agent-skills/stop-slop-ru pull --ff-only
```

Чтобы удалить только симлинк, используйте `unlink ~/.agents/skills/stop-slop-ru` или соответствующий путь Claude Code. Сам исходный клон останется на месте. Для прямой установки удалите каталог навыка в выбранной среде.

## Установка агентом по ссылке

Можно отдать агенту этот текст вместе с Git-ссылкой:

```text
Установи навык stop-slop-ru из https://github.com/serg-shcherbak/stop-slop-ru.git.

Сначала изучи README, SKILL.md и состав репозитория. Затем выбери поддерживаемый именно твоей средой пользовательский или проектный каталог навыков по актуальной документации. Установи полный каталог stop-slop-ru, а не отдельный SKILL.md; не запускай из репозитория ничего, что не нужно для установки. После этого проверь наличие SKILL.md и references/phrases.md, перезагрузи список навыков или перезапусти среду при необходимости и сообщи: выбранный путь, способ установки и результат проверки.
```

Для Codex допустимо попросить `$skill-installer` установить навык по той же ссылке. Для Gemini CLI есть нативные `gemini skills install` и `gemini skills link`. В остальных средах агент должен сначала выбрать собственный документированный путь, а не угадывать его.

## Использование

В Codex вызовите навык через `$stop-slop-ru`; в других средах используйте их синтаксис вызова навыков.

Полная редактура — режим по умолчанию, если переписывание явно разрешено:

```text
$stop-slop-ru

Отредактируй текст. Сохрани факты и спокойный деловой тон:
...
```

Другие режимы лучше назвать прямо:

```text
$stop-slop-ru

Проведи аудит: не переписывай текст, перечисли проблемы с цитатой, влиянием и приоритетом.
```

```text
$stop-slop-ru

Сделай точечную редактуру: убери канцелярит, не меняй остальное.
```

```text
$stop-slop-ru

Напиши email-рассылку по этим фактам. Нужны тема, прехедер и один главный CTA:
...
```

## Состав

```text
stop-slop-ru/
├── agents/
│   └── openai.yaml
├── eval/
│   └── cases.md
├── references/
│   ├── examples.md
│   ├── phrases.md
│   ├── research.md
│   └── structures.md
├── tests/
│   ├── test_distribution.py
│   └── test_skill_contract.py
├── LICENSE
├── README.md
└── SKILL.md
```

Основные инструкции находятся в `SKILL.md`. Референсы — часть пакета: не удаляйте их при копировании или переносе навыка.

## Лицензия

MIT.
