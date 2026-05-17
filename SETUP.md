# 🚀 SETUP — пошаговый план

Полный гайд: от файлов в VS Code до живого веб-приложения в интернете. Никаких пропущенных шагов.

---

## Часть 1. Создай новую папку и перенеси файлы

### Шаг 1.1 — Сделай новую папку в `GitHub New`

В VS Code открой окно с папкой `GitHub New` (если оно закрыто — `File → Open Folder` и выбери её).

В Explorer (`Cmd + Shift + E`):
1. Кликни правой кнопкой по пустому месту → **New Folder**.
2. Назови: `valuation-check`.

### Шаг 1.2 — Скачай все файлы и перенеси

Файлы я уже подготовил — ссылки в конце документа. Структура должна получиться такой:

```
GitHub New/
├── (старые файлы первого проекта)
└── valuation-check/
    ├── README.md
    ├── SETUP.md (этот файл)
    ├── app.py
    ├── requirements.txt
    ├── LICENSE
    ├── .gitignore
    └── data/
        └── comparables.csv
```

> 💡 `.gitignore` снова может не получиться скачать (помнишь, файлы с точкой блокируются). Если так — создай руками в VS Code через **New File** → имя `.gitignore` → скопируй содержимое.

### Шаг 1.3 — Открой эту папку как отдельный проект

`File → Open Folder...` → выбери `valuation-check` → **Open**.
Сейчас у тебя в VS Code будет три окна параллельно: Sayoh, первый проект (eu-ai-funding-analysis), и теперь этот. Переключаешься через `` Cmd + ` ``.

---

## Часть 2. Установка зависимостей

### Шаг 2.1 — Открой терминал

`Cmd + J` в VS Code. Проверь что путь заканчивается на `/valuation-check`.

### Шаг 2.2 — Создай виртуальное окружение

```bash
python3 -m venv .venv
```

### Шаг 2.3 — Активируй

```bash
source .venv/bin/activate
```

В начале строки появится `(.venv)`.

### Шаг 2.4 — Установи зависимости

```bash
pip install -r requirements.txt
```

Streamlit, pandas, plotly — установятся за 1-2 минуты.

---

## Часть 3. Запусти приложение локально

В терминале (с активированным `(.venv)`):

```bash
streamlit run app.py
```

Что произойдёт:
1. В терминале появится: `You can now view your Streamlit app in your browser. Local URL: http://localhost:8501`
2. **Браузер откроется автоматически** на этой ссылке.
3. Ты увидишь живое веб-приложение: заголовок "🎯 ValuationCheck", сайдбар с инпутами слева, результаты справа.

### Поиграй с приложением

В сайдбаре слева:
- Поменяй **Funding stage** на Series A
- **AI subdomain** на `Foundation Models`
- **HQ country** на France
- **ARR** на 2.0
- **Growth rate** на 200

В правой части увидишь как обновляются метрики, график позиционирования и таблица comparables в реальном времени. Это магия Streamlit — каждый раз когда ты меняешь инпут, весь Python-скрипт перезапускается, но интерфейс обновляется плавно.

> 🛑 **Чтобы остановить приложение** — в терминале нажми `Ctrl + C`.

---

## Часть 4. Загрузка на GitHub

### Шаг 4.1 — Создай новый репозиторий

Открой https://github.com/new и заполни:
- **Repository name:** `valuation-check`
- **Description:** `🎯 AI-powered valuation calculator for European AI startups. Benchmarked against 51 real funding rounds.`
- **Public** ✅
- **Не ставь** галочки на "Add README", "Add .gitignore", "Add license" — у нас всё уже есть.
- **Create repository**.

### Шаг 4.2 — Запушь через Source Control в VS Code

В VS Code (с открытой папкой `valuation-check`):

1. Открой Source Control (`Cmd + Shift + G`).
2. Нажми **Initialize Repository**.
3. Все файлы появятся со статусом **U** (untracked).
4. В поле **Message** введи: `Initial commit: ValuationCheck app`.
5. Нажми **✓ Commit** → Yes (stage all).
6. После коммита нажми **Publish Branch** (или **Publish to GitHub**).
7. VS Code спросит — выбери **Publish to GitHub public repository**.
8. Назови: `valuation-check`.

Через 10-20 секунд репо появится на GitHub. Внизу появится плашка "Successfully published... Open on GitHub?" — нажми **Open**.

### Шаг 4.3 — Заполни About

На странице репо справа кликни ⚙️ рядом с **About**:
- **Description:** `AI-powered valuation calculator for European AI startups. Live demo + open source.`
- **Website:** оставь пустым (заполним после деплоя в Части 5)
- **Topics:**
  - `streamlit`
  - `valuation`
  - `venture-capital`
  - `ai-startups`
  - `fintech`
  - `python`
  - `european-startups`
  - `data-analysis`
- **Save changes**.

---

## Часть 5. ДЕПЛОЙ на Streamlit Community Cloud (бесплатно!)

Это самая крутая часть. У тебя будет **живая ссылка** типа `https://valuation-check.streamlit.app` которую можно вставить в CV, заявку на хакатон, LinkedIn-пост, и пр.

### Шаг 5.1 — Зайди на Streamlit Cloud

Открой https://streamlit.io/cloud и нажми **Sign up** (или **Sign in** если уже есть аккаунт).

Войди **через GitHub** — это самый простой вариант. Кликни **Continue with GitHub** → разреши доступ.

### Шаг 5.2 — Создай новое приложение

После входа ты попадёшь в свой dashboard. Нажми синюю кнопку **Create app** (или **New app**).

Streamlit спросит "Do you have an existing app?" — выбери **Yes, deploy from a public repo**.

### Шаг 5.3 — Заполни форму деплоя

- **Repository:** `vlad-is-dev/valuation-check` (введи или выбери из выпадающего списка)
- **Branch:** `main`
- **Main file path:** `app.py`
- **App URL (subdomain):** придумай красивое имя, например `valuation-check` или `eu-ai-valuation` → итоговая ссылка будет `https://valuation-check.streamlit.app`

Нажми **Deploy**.

### Шаг 5.4 — Подожди 1-3 минуты

Streamlit покажет лог сборки. Он скачает твои файлы из GitHub, установит requirements.txt, запустит `streamlit run app.py` на их серверах. Через 1-3 минуты ты увидишь свое приложение **в браузере по живой ссылке**.

Если что-то не так — лог покажет ошибку. Скопируй и кинь мне.

### Шаг 5.5 — Обнови README с правильной ссылкой

Ссылка готова! Теперь обнови README:

1. В VS Code открой `README.md`.
2. Найди строку:
   ```
   <a href="https://valuation-check.streamlit.app">
   ```
3. Если твой реальный URL отличается — замени.
4. `Cmd + S` → закоммить (`Update live demo URL`) → push.

### Шаг 5.6 — Добавь ссылку в About на GitHub

На странице репо справа кликни ⚙️ рядом с **About**:
- **Website:** `https://valuation-check.streamlit.app` (твой реальный URL)
- Save changes.

Теперь рядом с описанием репо будет ссылка на живое приложение. **Это огромная разница** — рекрутёр/жюри кликают и сразу видят рабочий продукт, без необходимости что-то скачивать или запускать.

---

## Часть 6. Закрепить на профиле

1. https://github.com/vlad-is-dev → **Customize your pins** → поставь галочку на `valuation-check` → Save.

Теперь у тебя на профиле два закреплённых проекта: аналитика (eu-ai-funding-analysis) и **продукт построенный на этой аналитике** (valuation-check). Это история уровня джуниор-аналитика VC-фонда: *"я провёл research, нашёл инсайт, и упаковал его в инструмент для пользователей"*.

---

## ❗ Troubleshooting

| Проблема | Решение |
|---|---|
| `streamlit: command not found` | Активируй venv (`source .venv/bin/activate`) |
| Браузер не открылся | Открой вручную `http://localhost:8501` |
| Цифры в калькуляторе странные | Проверь что выбран корректный stage и subdomain |
| На Streamlit Cloud ошибка ModuleNotFoundError | Проверь `requirements.txt` — все библиотеки там? |
| Я хочу остановить деплоенное приложение | Streamlit Cloud → твой dashboard → ⚙️ Settings → Delete app |
| Я хочу обновить деплой | Каждый `git push` в main автоматически передеплоит приложение. Подожди 1-2 минуты после пуша. |

---

После полного прохождения у тебя:
1. ✅ Веб-приложение, работающее локально
2. ✅ Репо на GitHub
3. ✅ Живая публичная ссылка через Streamlit Cloud
4. ✅ Закреплено на профиле

**Это уже два полноценных проекта в твоём GitHub.** Скинь ссылку на живое приложение когда задеплоишь — посмотрим, всё ли красиво.
