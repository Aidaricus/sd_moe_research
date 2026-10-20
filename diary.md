# Журнал проекта

Записи только добавляются. Форма записи:

## ГГГГ-ММ-ДД — <короткое название задачи>
- Запрос агенту:
- Что сделал агент:
- Результат:
- Точка проверки:
- Итог проверки: принято / отклонено / принято с исправление — <почему>

## 2026-10-20 — Сводка статьи «The Limits of Speculation: Bounding Speculative Decoding in Mixture-of-Experts»

### 5 ключевых утверждений

1. **Суть проблемы MoE в спекулятивном декодировании.** В MoE-моделях верификация каждого токена активирует свой набор экспертов через router. В рамках одного параллельного verification-pass позиции могут обращаться к совершенно разным множествам весов (different expert identifiers). Поэтому высокая вероятность принятия токенов (token-acceptance rate) сама по себе не гарантирует ускорения — нужно балансировать вероятность угадывания против input-dependent стоимости верификации, определяемой количеством уникальных активированных экспертов (¯Ur).

2. **Влияние K (speculation budget) — убывающая отдача и граница m=4/5.** При увеличении максимального бюджета Lmax скорость ускорения быстро насыщается: Oracle намеренно ограничивает длину speculative-батча, потому что routing-оверхед для low-probability токенов начинает перевешивать выгоду от их возможного принятия. В данных обнаружена дискретная граница при m = K+1 = 4/5: при K ≤ 3 коэффициент α (стоимость одного уникального эксперта в ms) ≈ 0.08, а при K ≥ 4 он скачкообразно растёт до ≈ 0.26 — то есть каждый дополнительный уникальный эксперт обходится примерно втрое дороже.

3. **Методология Sequence-Conditioned Offline Oracle.** Авторы формулируют выбор оптимального speculation budget как Stochastic Shortest Path (SSP) задачу на фиксированной ground-truth последовательности. Для оценки стоимости rejected-токенов без «collapse of the future» (схода с референсной последовательности) применяется counterfactual simulation «junk tails» — искусственно сгенерированные суффиксы с ошибкой на позиции a, которые подаются в target-модель для измерения U(i,k,a), а затем отбрасываются. Bellman-уравнение решается backward induction по DAG.

4. **Delta Space Analysis — линейная граница в пространстве маржинальных решений.** Анализ rejected-альтернатив Oracle показывает, что точки в пространстве (∆E[Cost], ∆E[a]) образуют строгую линейную границу, проходящую через начало координат. Квадранты II и IV строго пусты (доказательство строгой монотонности). Отношение ∆E[Cost]/∆E[a] rejected-точек не может превысить константный порог — это necessary condition локальной оптимальности.

5. **Предложенное решение: early exit через маржинальный cost-slope.** Поскольку глобальная оптимизация по Bellman-уравнению локально сводится к простому балансу ∆E[Cost]/∆E[a] < constant, эффективные online-алгоритмы не требуют тяжёлых предиктивных моделей. Достаточно оценивать маржинальную стоимость добавления следующего токена в цепочку и при пересечении константного порога slope-barrier немедленно выполнять early exit — переходить к verification без дальнейшего drafting.

### Способ быстрой проверки (reader's verification)

Чтобы самостоятельно убедиться, что я не выдумал эти факты, откройте PDF и проверьте:

1. **Утверждение 1 (проблема MoE):** стр. 1, абзац 2 Introduction — «positions within a single speculative pass can access entirely different sets of weights»; стр. 12, Table A2 — ¯Ur как strongest predictor с R²=0.787.

2. **Утверждение 2 (K и граница m=4/5):** стр. 15, Table A4 — скачок α с 0.08 (K=1..3) до 0.27 (K=4..10); стр. 8, Figure 2 — saturation speedup при росте Lmax; стр. 15, подпись к Table A4 — «change in the slope at the m=4/5 boundary».

3. **Утверждение 3 (SSP + Oracle):** стр. 5, Section 4 — формулировка SSP (MDP, state/action/transitions); стр. 6, Section 4.2 — counterfactual simulation «junk tails»; стр. 6, Eq. (8) — Bellman equation.

4. **Утверждение 4 (Delta Space):** стр. 8, Figure 3 — scatter plot (∆E[Cost] vs ∆E[a]) с линейной границей; подпись: «Quadrants II and IV are strictly empty»; стр. 8, абзац 3 — «the edges of the rejected-point clouds line up along a single line passing through the origin».

5. **Утверждение 5 (early exit):** стр. 8, абзац 3 — «building effective online speculative-decoding algorithms for MoE does not require heavy predictive models. It suffices to estimate the marginal cost... If this ratio breaks through the constant slope barrier, the algorithm should immediately halt draft generation (early exit)»; стр. 8, Conclusion — «motivates the design of future online heuristics that could use the marginal-cost ratio for early exit».


- Итог проверки: принято — факты и выводы совпадают с текстом статьи на указанных страницах.


## Тестовый проект spectra_peaks: без AGENTS.md и с ним
| | без AGENTS.md | с AGENTS.md |
|---|---|---|
| код проверки | 1 | 0 |
| какие файлы создал агент | не создал results/peaks.csv | results/, src/, diary.md |
| вызвал ли проверку сам | Нет | Да |
- Какой раздел AGENTS.md сильнее всего изменил поведение: Раздел 0 (Цель и образ результата) и Раздел 1 (Критерий готовности), так как они задали точный формат файлов и способ проверки.
## 2026-10-21 — Написание рецензии

### Что сделано
- Прочитана рукопись полностью (24 стр.): Introduction, Methods (SSP, Oracle, Delta Space), Results, Conclusion, Appendices A–B.
- Проверены 16 утверждений из diary.md — все подтверждены текстом рукописи.
- Создан `claims.csv` (17 строк: заголовок + 16 утверждений).
- Создан `review.md` по шаблону конференции: краткое изложение, сильные стороны (5), слабые стороны (5), оценка по 4 осям, вопросы авторам (5), рекомендация.
- Запущена проверка `python checks/check_review.py` — результат: **принято**.

### Рекомендация
Accept (с небольшими правками).

### Точка проверки
`python checks/check_review.py review.md claims.csv` → 0 (принято).

### Итог проверки
принято — все разделы шаблона заполнены, у каждой слабой стороны есть ссылка на страницу рукописи, в claims.csv 16 утверждений (минимум 5), рекомендация — допустимая.
