# Как загрузить решение на GitHub

Локальный git-репозиторий уже инициализирован: первый коммит сделан, артефакты
(`.venv/`, `data/index/`, `__pycache__/` и т.п.) игнорируются по `.gitignore`.

Осталось залить репозиторий на GitHub. Ниже три варианта — выберите удобный.

---

## Вариант A. Через сайт GitHub (без CLI)

1. Откройте https://github.com/new
2. Заполните:
   - **Repository name:** `rag-tutorial-homework` (или любое имя)
   - **Description:** `RAG Tutorial — homework на корпусе из 1100 кулинарных рецептов`
   - **Visibility:** Public (требуется для проверки)
   - **НЕ** ставьте галочки «Add README», «Add .gitignore», «Choose a license» — у нас уже всё есть локально.
3. Нажмите **Create repository**.
4. На странице нового репозитория скопируйте блок «…or push an existing repository from the command line». Там будет 3 команды примерно такого вида:

```bash
cd "/Users/AmavviValid/Downloads/управление корпоративными данными/rag-tutorial-master/homework_solution"

git remote add origin https://github.com/<your-username>/rag-tutorial-homework.git
git branch -M main
git push -u origin main
```

5. Откройте Terminal на Mac, скопируйте и выполните эти команды.
6. При запросе логина/пароля GitHub попросит **Personal Access Token** (не пароль от аккаунта):
   - https://github.com/settings/tokens → Generate new token (classic) → scope `repo` → Generate.
   - Скопируйте токен и вставьте в качестве «пароля» при `git push`.

---

## Вариант B. Через GitHub CLI (`gh`)

Если у вас установлен `gh` (`brew install gh`):

```bash
cd "/Users/AmavviValid/Downloads/управление корпоративными данными/rag-tutorial-master/homework_solution"

gh auth login                                   # один раз, авторизация через браузер
gh repo create rag-tutorial-homework --public --source=. --remote=origin --push
```

Готово — репозиторий создан и код загружен одной командой.

---

## Вариант C. Через GitHub Desktop

1. Откройте GitHub Desktop → File → Add Local Repository.
2. Выберите папку `homework_solution`.
3. Publish repository → имя `rag-tutorial-homework`, снимите галочку «Keep this code private».
4. Publish.

---

## После загрузки

1. Откройте репозиторий на GitHub, убедитесь, что видны папки `app/`, `scripts/`,
   `data/raw/`, `doc/`, `homework/`, `tests/`, файлы `README.md`, `pyproject.toml`.
2. Проверьте, что **нет** папок `.venv/`, `data/index/`, `data/processed/` (их и не должно быть).
3. Откройте `homework/SUBMISSION.md` и впишите ссылку на ваш репозиторий в поле `Repo URL`.

```bash
# После того как впишете ссылку:
git add homework/SUBMISSION.md
git commit -m "Submission: add repo URL"
git push
```

---

## Затем — Pull Request

Согласно `homework/README.md`, сдача задания — через PR в исходный репозиторий
[`MaratNotes/rag-tutorial`](https://github.com/MaratNotes/rag-tutorial):

1. Сделайте fork исходного репозитория (кнопка **Fork** в правом верхнем углу).
2. У себя в fork-репозитории создайте файл `homework/SUBMISSION.md` со ссылкой
   на ваш `rag-tutorial-homework`.
3. Откройте Pull Request из вашего fork в `MaratNotes/rag-tutorial`.

В PR в описании укажите: «Решение по теме «Кулинарный корпус», репозиторий: <ссылка>».
