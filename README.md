# goit-algo-hw-07

Домашнє завдання до теми **“Дерева та балансування”**.

У цьому репозиторії реалізовано алгоритми для **BST/AVL**:

- пошук **найбільшого** значення в дереві;
- пошук **найменшого** значення в дереві;
- обчислення **суми всіх значень** у дереві.

Також додано **опціональне** завдання: рекурсивна система коментарів.

---

## 📌 Структура репозиторію

```text
goit-algo-hw-07/
├── task_1.py        # Max value in BST/AVL
├── task_2.py        # Min value in BST/AVL
├── task_3.py        # Sum of values in BST/AVL
├── task_4.py        # (optional) Comment tree with recursive display
├── README.md
└── .gitignore
```

---

## ✅ Task 1 — Пошук найбільшого значення у BST/AVL

**Ідея:** у BST/AVL найбільший елемент — це **правий крайній** вузол.

### ▶️ Запуск (Windows)

```powershell
py .\task_1.py
```

### ✅ Результат запуску

- `Max value: 30`

---

## ✅ Task 2 — Пошук найменшого значення у BST/AVL

**Ідея:** у BST/AVL найменший елемент — це **лівий крайній** вузол.

### ▶️ Запуск (Windows)

```powershell
py .\task_2.py
```

### ✅ Результат запуску

- `Min value: 3`

---

## ✅ Task 3 — Сума всіх значень у BST/AVL

**Ідея (рекурсія):**
`sum(node) = node.key + sum(left) + sum(right)`

### ▶️ Запуск (Windows)

```powershell
py .\task_3.py
```

### ✅ Результат запуску

- `Sum of values: 90`

---

## ⭐ (Optional) Task 4 — Система коментарів (ієрархія + рекурсивний display)

Реалізовано клас `Comment`, який підтримує:

- додавання відповідей `add_reply`
- “видалення” коментаря `remove_reply` (ставить `is_deleted=True` і змінює текст на стандартний)
- рекурсивний вивід `display` з відступами для відображення ієрархії

### ▶️ Запуск (Windows)

```powershell
py .\task_4.py
```

---

## 🧾 Вимоги

- Python 3.x
- Будь-яке IDE (VS Code рекомендовано)
