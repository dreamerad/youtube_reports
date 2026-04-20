# YouTube Stats Report Generator

CLI приложение для анализа метрик YouTube видео.

### 1. Клонирование проекта
```bash
git clone git@github.com:dreamerad/youtube_reports.git
cd youtube_reports
```

### 2. Создание виртуального окружения
```bash
python3 -m venv venv
source venv/bin/activate
```


### 3. Установка зависимостей
```bash
pip install -e .
```


## Запуск

```bash
python3 -m youtube_stats.main --files stats1.csv stats2.csv --report clickbait
```

## Помощь

```bash
python3 -m youtube_stats.main --help
```
## Тесты

```bash
pytest tests/ -v
pytest tests/ --cov=youtube_stats
```

Модули:
- `cli.py` - парсинг аргументов
- `data_reader.py` - чтение CSV
- `reports/` - логика отчетов
- `formatter.py` - вывод в консоль