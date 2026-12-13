# Homework 1

ФИО: Чечулин Артем

Группа: 402

## Выполненные задачи

- Reverse Complement
- Neighbors
- Frequent Words with Mismatches and Reverse Complements

## Git commands

- `git status` — посмотреть состояние файлов
- `git diff` — посмотреть изменения
- `git add FILE` — подготовить файл к коммиту
- `git commit -m "MESSAGE"` — создать коммит
- `git push` — отправить коммиты на GitHub
- `git log --oneline` — посмотреть историю
- `git branch NAME` — создать ветку
- `git switch NAME` — перейти в другую ветку
- `git switch -c NAME` — создать ветку и перейти в неё
- `git merge BRANCH` — выполнить слияние
- `git revert -m 1 HASH` — отменить merge-коммит
- `git revert HASH` — отменить обычный коммит
- `git log --oneline --graph --all` — показать историю и ветвление
- `git branch -d NAME` — удалить локальную ветку
- `git push origin --delete NAME` — удалить удалённую ветку

## Branching and revert

- Состояние после первого слияния

Опишите, какие изменения из двух веток оказались в HW1.

Ветка HW1 до слияния содержала HW1/README.md с разделом Git commands
(коммит Add Git command reference) и файл HW1/reverse_complement.py
(коммит Add reverse complement function).

Ветка testing ответвилась от HW1 и содержала HW1/neighbors.py
с функциями hamming_distance и neighbors
(коммит Add neighborhood functions).

После git merge --no-ff testing, выполненного в ветке HW1,
в HW1 оказались изменения из обеих веток:
1) из HW1 — дополненный README.md с разделом Git commands;
2) из testing — новый файл HW1/neighbors.py.

- Состояние после отмены слияния

Опишите, какие изменения были отменены командой git revert.

Команда git revert -m 1 HASH отменила изменения, внесённые первым
мердж-коммитом относительно первого родителя (ветки HW1).
Файл HW1/neighbors.py исчез из HW1, но остался в testing.
Сам мердж-коммит остался в истории — ревёрт не удаляет прошлое,
а добавляет новый коммит с обратными изменениями.

## Результат повторного слияния

1. Какой результат ты ожидал?

Например, можно было ожидать, что при повторном слиянии neighbors.py вернётся в HW1, поскольку он есть в ветке testing.

2. Что произошло на самом деле?

Git добавил frequent_kmers.py, но не восстановил neighbors.py.

3. Почему файл не восстановился?

Потому что первоначальный мердж-коммит с добавлением neighbors.py остался в истории гита. Команда git revert отменила его изменения в рабочем состоянии ветки, но не удалила коммит из истории. При повторном слиянии гит счёл первоначальное изменение уже включенным, внедренным.

4. Какой командой ты восстановил файл?

```git
git revert HASH_REVERT
```

Эта команда отменила коммит, который ранее отменил первое слияние.
