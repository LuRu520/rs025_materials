# rs025 复现材料包

本压缩包对应论文附录 E 的全部材料，并按“可直接随稿提交”的方式组织。包内包含 221 条匿名任务级配置、应用级 train/validation/test 划分、五类任务摘要、评测脚本、任务构造脚本、System-2 提示词、引导式重规划伪代码和部分可运行源码。

## 提交内容

- `data/task_split_index.jsonl`：221 条匿名任务级配置，5 个领域，应用级隔离划分。
- `evaluate.py`：计算 SR、SE、IR、ERR、动力学残差和反事实归因准确率。
- `build_tasks.py`：从授权的原始任务 JSONL 生成应用级隔离索引。
- `system2_prompt.json`：System-2 输入字段、错误类型、`C_t`、`I_new` 结构和 JSON 输出模板。
- `guided_replanning_pseudocode.txt`：附录 C 对应的残差触发、回溯、剪枝和约束重规划流程。
- `src/`：轨迹校验、归因校验、指标计算和引导式重规划的参考实现。
- `config.yaml`：与论文表 B2 和正文实验设置一致的版本化配置。
- `examples/`：可直接运行的示例轨迹和示例指标输出。
- `docs/`：第二轮高亮修改稿及回复信。
- `checksums.sha256`：压缩包内文件校验值。

## 运行方式

```powershell
python evaluate.py --input examples/trajectories.example.jsonl --output examples/metrics.example.json
python -m unittest discover -s tests -v
```

实际复现实验使用 `data/task_split_index.jsonl` 和授权的轨迹文件；示例轨迹只用于验证接口，不替代论文中的执行日志。完整模型权重和第三方应用运行环境不随包分发，配置文件已经给出模型版本、冻结/更新范围、阈值、记忆容量和规划参数。

## 数据与匿名化

任务配置中只保留公开任务目标、领域、应用别名、哈希 ID、任务模板、扰动类型和划分信息；不包含账号、个人信息、密钥或截图。截图和第三方应用资源不进入压缩包，评测脚本对结构化轨迹工作。应用级划分保证同一 `app_id_hash` 不跨 train/validation/test 出现。

## 论文附录对应

- 附录 A：`system2_prompt.json`、`src/attribution.py`。
- 附录 B：`config.yaml`、`data/README.md`。
- 附录 C：`guided_replanning_pseudocode.txt`、`src/guided_replanning.py`。
- 附录 D：`data/task_split_index_summary.csv`、任务级索引。
- 附录 E：本 README、提交说明、清单和校验值。

## 公开方式

本版本不依赖外部仓库链接，直接作为随稿补充材料提交。接收后可在同一版本标签下公开完整训练/更新源码和取得授权的可公开数据；本包已经包含可直接公开的任务配置和参考实现。
