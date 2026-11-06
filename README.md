# Домашнее задание №1

**Датасет:** Multi-label Classification of enzyme substrates

**Ссылка на скачивание:** https://drive.google.com/file/d/1DOeTDP_pXucQPUl2GR0uTaNKJzYvOjC6/view?usp=sharing

**Первоисточник:** https://www.kaggle.com/datasets/gopalns/ec-mixed-class

Команда для скачивания через Python:

```bash
pip install kagglehub
```

```python
import kagglehub
path = kagglehub.dataset_download("gopalns/ec-mixed-class")
print("Path to dataset files:", path)
```

**Описание:** Табличные данные (CSV). Содержит 1039 строк (молекул) и 1226 столбцов (признаков). Задача: классификация с несколькими метками (multi-label).

**Структура:** 1226 признаков представляют собой молекулярные дескрипторы и фингерпринты (химические и структурные свойства молекул). Разделитель в CSV - запятая, кодировка UTF-8.

**Особенности:** Имеется сильный дисбаланс меток (редчайшая метка встречается в датасете 1 раз, самая частая - 248 раз), а также пропуски в данных. Это делает датасет "грязным" и интересным для предобработки. В датасете 6 целевых столбцов (меток), которые нужно предсказать.
