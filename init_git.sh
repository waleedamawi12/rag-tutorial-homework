#!/usr/bin/env bash
# Инициализация локального git-репозитория и первый коммит.
# Запускать ОДИН РАЗ в папке homework_solution на вашем Mac.
#
# Использование:
#   chmod +x init_git.sh
#   ./init_git.sh

set -e

cd "$(dirname "$0")"

# Если предыдущая попытка оставила .git со «сломанным» index.lock — удалим лок.
if [ -f .git/index.lock ]; then
  echo "→ Удаляю stale .git/index.lock"
  rm -f .git/index.lock
fi

# Удаляем pycache и pytest cache на всякий случай (они в .gitignore, но мало ли).
find . -type d \( -name "__pycache__" -o -name ".pytest_cache" -o -name "pytest-cache-files-*" \) \
    -not -path "./.git/*" -exec rm -rf {} + 2>/dev/null || true

# Имя и email — если ещё не настроены глобально, заполняем для этого репозитория.
if [ -z "$(git config user.name 2>/dev/null)" ]; then
  git config user.name "waleed"
  git config user.email "waleed.amawi.12@gmail.com"
fi

if [ ! -d .git ]; then
  echo "→ git init"
  git init -b main
else
  echo "→ .git/ уже существует, продолжаю"
fi

echo "→ git add ."
git add .

if git diff --cached --quiet; then
  echo "Нет изменений для коммита — возможно, репозиторий уже инициализирован."
else
  echo "→ git commit"
  git commit -m "Initial commit: RAG Tutorial homework solution

- Кулинарный корпус из 1100 рецептов (scripts/prepare_datasets.py, seed=42)
- TF-IDF индекс + cosine retrieval, demo-ответ с источниками
- Streamlit UI: фильтр MIN_SCORE, подсветка совпавших слов
- 5 документов планирования (doc/) + 11 итераций реализации (homework/)
- 18 тестов pytest"
fi

echo
echo "=== Готово ==="
git log --oneline -1
echo
echo "Дальнейшие шаги — см. GITHUB_SETUP.md"
