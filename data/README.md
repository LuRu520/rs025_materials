# 数据材料说明

`task_split_index.jsonl` 是 221 条匿名任务级配置。每条记录包含任务目标、领域、应用哈希、模板、划分、轨迹 ID、随机种子、扰动类型和目标状态。应用级划分规则为：同一 `app_id_hash` 不跨 train/validation/test 出现。

包内不放置第三方应用截图、账号、个人信息或未授权素材。任务配置可以直接用于任务选择、划分核验和评测接口；GUI 执行所需的应用环境由复现实验平台提供。

`task_split_index_summary.csv` 是五类任务摘要，`task_split_index.schema.json` 给出字段约束。`data/trajectory_schema.json` 给出评测轨迹字段。
