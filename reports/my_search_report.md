# Поиск по своей библиотеке: speculative decoding mixture of experts

[источник] OpenAlex, запрос: https://api.openalex.org/works?search=speculative+decoding+mixture+of+experts&per_page=50&filter=has_abstract%3Atrue&select=id%2Cdoi%2Cdisplay_name%2Cpublication_year%2Ccited_by_count%2Cabstract_inverted_index, дата: 2026-10-21, работ: 20

## speculative decoding latency model for MoE architectures

| место | BM25 | вектор |
|---|---|---|
| 1 | An Interpretable Latency Model for Speculative Decoding in L (W7161244528) | MoE-Spec: Expert Budgeting for Efficient Speculative Decodin (W7130572650) |
| 2 | Speculative Decoding with Big Little Decoder (W7133236027) | SpecMoE: A Fast and Efficient Mixture-of-Experts Inference v (W7154312709) |
| 3 | Utility-Driven Speculative Decoding for Mixture-of-Experts (W4415164632) | Accelerating Mixture-of-Experts Inference by Hiding Offloadi (W4415105204) |

[написано]: Подходит работа W7161244528 с аналитической моделью времени верификации. BM25 точно отобрал совпадение терминов "latency model", тогда как векторный поиск вывел MoE-Spec (W7130572650) с акцентом на распределение бюджета экспертов при инференсе.

## EAGLE draft head training and hidden states speculation

| место | BM25 | вектор |
|---|---|---|
| 1 | MoE-Spec: Expert Budgeting for Efficient Speculative Decodin (W7130572650) | MoE-Spec: Expert Budgeting for Efficient Speculative Decodin (W7130572650) |
| 2 | The Limits of Speculation: Bounding Speculative Decoding in  (W7214002098) | The Limits of Speculation: Bounding Speculative Decoding in  (W7214002098) |
| 3 | Jakiro: Boosting Speculative Decoding with Decoupled Multi-H (W4407358710) | AcceptMoE: Commitment-Weighted Self-Sizing Verifier Expert S (W7172539509) |

[написано]: Подходит работа Jakiro (W4407358710) о многоголовой спекуляции. Обе модели сошлись на первых двух местах (MoE-Spec и Limits of Speculation), но на 3-м месте BM25 нашёл конкретную архитектуру драфт-голов, а векторный поиск сфокусировался на механизме верификации экспертов AcceptMoE.

## optimal tree draft budget and stochastic shortest path oracle

| место | BM25 | вектор |
|---|---|---|
| 1 | The Limits of Speculation: Bounding Speculative Decoding in  (W7214002098) | The Limits of Speculation: Bounding Speculative Decoding in  (W7214002098) |
| 2 | AcceptMoE: Commitment-Weighted Self-Sizing Verifier Expert S (W7172539509) | Less Experts, Faster Decoding: Cost-Aware Speculative Decodi (W7168412722) |
| 3 | MoE-SpeQ: Speculative Quantized Decoding with Proactive Expe (W7106172866) | MoE-Spec: Expert Budgeting for Efficient Speculative Decodin (W7130572650) |

[написано]: Подходит статья W7214002098 о теоретических границах ускорения. Топ-1 совпал у обоих методов; далее BM25 среагировал на специализированные квантованные схемы (MoE-SpeQ), а векторный поиск поднял работу с учётом функции затрат (Less Experts, Faster Decoding).

## memory bandwidth and expert parallelism bottleneck in sparse models

| место | BM25 | вектор |
|---|---|---|
| 1 | MoE-Spec: Expert Budgeting for Efficient Speculative Decodin (W7130572650) | MoE-Spec: Expert Budgeting for Efficient Speculative Decodin (W7130572650) |
| 2 | EdgeXpert: An Edge Device for Memory-Efficient LLM Inference (W7201832070) | Accelerate Speculative Decoding with Sparse Computation in V (W7117568697) |
| 3 | Accelerating Mixture-of-Experts Inference by Hiding Offloadi (W4415105204) | MoE-SpeQ: Speculative Quantized Decoding with Proactive Expe (W7106172866) |

[написано]: Подходят работы по скрытию накладных расходов памяти W4415105204 и W7117568697. BM25 отобрал статьи с явным упоминанием Edge-устройств и разгрузки памяти, а векторный поиск нашёл оптимизацию разреженных вычислений при верификации.

## acceptance rate and verification speedup bounds for speculative tokens

| место | BM25 | вектор |
|---|---|---|
| 1 | An Interpretable Latency Model for Speculative Decoding in L (W7161244528) | Making Every Verified Token Count: Adaptive Verification for (W7160143286) |
| 2 | Less Experts, Faster Decoding: Cost-Aware Speculative Decodi (W7168412722) | AcceptMoE: Commitment-Weighted Self-Sizing Verifier Expert S (W7172539509) |
| 3 | Accelerate Speculative Decoding with Sparse Computation in V (W7117568697) | Less Experts, Faster Decoding: Cost-Aware Speculative Decodi (W7168412722) |

[написано]: Подходит статья W7160143286 по адаптивной верификации токенов. Векторный поиск на 1-м месте выделил семантику эффективной приемки токенов ("Every Verified Token Count"), в то время как BM25 отдал приоритет общей модели задержки W7161244528.