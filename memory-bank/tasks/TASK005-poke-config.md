# [TASK005] - 戳一戳概率配置化

**Status:** Completed
**Added:** 2026-02-15
**Updated:** 2026-02-15

## Original Request
将 `handler.py` 中的 `_REFUSE_POKE_PROB`, `_SUPER_POKE_PROB`, `_MORE_POKE_PROB` 常量加入 config，实现可配置化。

## Thought Process
用户希望调整戳一戳的概率参数，无需修改代码。
需要在 `config.py` 中添加对应的配置项，并在 `handler.py` 中读取这些配置。

## Implementation Plan
1. 修改 `config.py`，添加 `poke_refuse_prob`, `poke_super_prob`, `poke_more_prob` 字段
2. 修改 `handler.py`，移除常量定义，改为使用 `plugin_config` 中的值
3. 更新 `README.md` 文档，说明新配置项

## Progress Tracking

**Overall Status:** Completed - 100%

### Subtasks
| ID  | Description       | Status   | Updated    | Notes               |
| --- | ----------------- | -------- | ---------- | ------------------- |
| 5.1 | 更新 Config 类    | Complete | 2026-02-15 | 添加三个 float 字段 |
| 5.2 | 更新 Handler 逻辑 | Complete | 2026-02-15 | 替换硬编码常量      |
| 5.3 | 更新文档          | Complete | 2026-02-15 | README 表格和示例   |

## Progress Log
### 2026-02-15
- `config.py`: 添加了 `poke_refuse_prob` (0.3), `poke_super_prob` (0.1), `poke_more_prob` (0.2)
- `handler.py`: 移除了 `_REFUSE_POKE_PROB` 等常量，逻辑中引用 `plugin_config.*`
- `README.md`: 使用表格列出了新配置项，并补充了 `.env` 示例
