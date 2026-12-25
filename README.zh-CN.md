# 中文互联网与 ICT 报告问答数据集

[![Docs](https://github.com/dongtingshuo/chinese-internet-and-ict-reports-qa-dataset/actions/workflows/docs.yml/badge.svg?branch=main)](https://github.com/dongtingshuo/chinese-internet-and-ict-reports-qa-dataset/actions/workflows/docs.yml)

[![CD HF Dataset](https://img.shields.io/github/actions/workflow/status/dongtingshuo/chinese-internet-and-ict-reports-qa-dataset/publish-hf-dataset.yml?branch=main&event=push&label=CD%20HF%20Dataset)](https://github.com/dongtingshuo/chinese-internet-and-ict-reports-qa-dataset/actions/workflows/publish-hf-dataset.yml)

[![Dataset validation](https://github.com/dongtingshuo/chinese-internet-and-ict-reports-qa-dataset/actions/workflows/validate-dataset.yml/badge.svg?branch=main)](https://github.com/dongtingshuo/chinese-internet-and-ict-reports-qa-dataset/actions/workflows/validate-dataset.yml)
[![Dataset](https://img.shields.io/badge/Hugging%20Face-Dataset-FFD21E?logo=huggingface&logoColor=black)](https://huggingface.co/datasets/TingshuoDong/chinese-internet-and-ict-reports-qa-dataset)
[![Dataset version](https://img.shields.io/badge/version-v2.2.0-315b4a)](release_metadata.json)
[![Gold records](https://img.shields.io/badge/gold%20records-2,355-315b4a)](GOLD_SELECTION_REPORT.json)
[![License record-level](https://img.shields.io/badge/License-record--level-8a6d3b)](LICENSES.md)

![Language](https://img.shields.io/badge/Language-Chinese-334155?style=flat)
![Task](https://img.shields.io/badge/Task-Source--grounded%20QA-334155?style=flat)
[![Format](https://img.shields.io/badge/Format-JSONL-334155?style=flat)](schema.json)
[![Source reports](https://img.shields.io/badge/Source%20reports-61-334155?style=flat)](sources.json)
[![Publishers](https://img.shields.io/badge/Publishers-10-334155?style=flat)](sources.json)
[![Splits](https://img.shields.io/badge/Splits-Train%20%2F%20Dev%20%2F%20Test-334155?style=flat)](SPLIT_POLICY.md)
[![Integrity](https://img.shields.io/badge/Integrity-SHA--256-334155?style=flat)](SHA256SUMS)

**版本：** v2.2.0 · **语言：** 中文 · **Gold 子集：** 2,355 条

本版把旧数据中通过门槛的记录与 80 条通过复核的新 ID 替代题合并为一个数据集。正式数据文件只收录满足本版 Gold 子集门槛的记录；未通过的替代题不进入活动数据文件。

## 数据内容

- 共 2,355 条来源可核验问答：TRAIN 1,573、DEV 372、TEST 410。
- 使用 61 份登记报告来源，覆盖 20 个报告家族和 10 家发布机构。
- 记录包含问题、答案、必要事实、证据组、物理 PDF 页码、来源哈希、任务分类、切分来源和逐条权利信息。
- Hugging Face Viewer 只有一个 gold 配置；records.jsonl 是规范的活动记录文件。
- 数据包不分发来源 PDF、图片、图表、表格或长段原文。

## Gold 子集与复核

本版的 Gold 仅指通过筛选的 2,355 条，不代表历史档案或所有候选记录均为 Gold。其中 2,275 条来自 v2.1.0 中符合条件的记录，另有 80 条通过门槛的 v2.2.0 新 ID 替代题。旧题 `IICR-V12-0030` 的问题范围存在多个合理答案，故从本版移除；另有 140 条拟议替代题未通过发布门槛，不纳入本版。

两名审核者 D、T 对 v2.1.0 基线的 2,508 条记录分别独立重建答案、必要事实和证据。数据集所有者确认审核过程对旧答案和标注保持盲态，未使用 AI 或他人协助。第三名审核者 S 对指定案例先独立重建、再进行裁决；该独立阶段及无协助情况由所有者确认。审核者方法声明未在返回工作簿中签署，因此这些信息明确标为所有者确认。基线 2,508 条中有 2,506 条取得盲式 AI 复核信用；另两条不进入本版。三条历史流程偏差尝试不计信用，相关问题均使用干净的问题包和来源单独重跑。

完整发布门槛摘要见 audit/v2_2/RELEASE_AUDIT.md。Gold 是根据公开门槛筛选出的子集，不是外部认证，也不保证标注零错误。历史切分在标注后分配，不是盲测集；既有系统接触情况未审计。本项目不包含 RAG 基线或模型性能结论。

## 许可与署名

记录采用混合的逐条许可；license: other 表示不存在覆盖全数据集的单一许可。再分发时应保留每条记录的 publication_rights，并遵守对应来源的署名和改编要求。详见 sources.json、LICENSES.md、LICENSE_STATUS.md 与 ATTRIBUTION.md。CAICT QA 记录的再利用授权由数据集所有者确认；这不代表 CAICT 报告采用开放许可，也不表示可以再分发报告 PDF。

## Viewer 字段

Viewer 提供 query_id、question、answer_candidate、answerability、split、task_family、task_subtype、review_status、recommended_for_evaluation 和 record_json。必要事实、证据、复核来源和权利信息位于 record_json。使用或再分发时请遵守逐条许可。
