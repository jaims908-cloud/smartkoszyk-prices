name: Update SmartKoszyk Prices

on:
  schedule:
    # Запуск каждый день в 06:00 UTC
    - cron: "0 6 * * *"
  workflow_dispatch: # Кнопка для ручного запуска в любое время

permissions:
  contents: write

jobs:
  update-prices:
    runs-on: ubuntu-latest
    steps:
      - name: Checkout repository
        uses: actions/checkout@v4

      - name: Set up Python
        uses: actions/setup-python@v5
        with:
          python-version: "3.11"

      - name: Install dependencies
        run: pip install requests beautifulsoup4

      - name: Run price updater
        run: python update_prices.py

      - name: Commit and push if changed
        run: |
          git config --local user.email "github-actions[bot]@users.noreply.github.com"
          git config --local user.name "github-actions[bot]"
          git add prices.json
          git diff --staged --quiet || git commit -m "chore: auto-update prices.json"
          git push

