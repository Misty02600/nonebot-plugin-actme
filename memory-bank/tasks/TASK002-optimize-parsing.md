# [TASK002] - 优化参数解析

**Status:** Completed
**Added:** 2026-02-15
**Updated:** 2026-02-15

## Original Request
当前处理at对象的方式太落后了，参考一下@[e:\Dev\Projects\MigutBot\nonebot-plugin-jmdownloader] 和 nonebot 的 message 对象，抛弃 cq 码。只用支持 at，不用纯文本 qq 号。

## Thought Process
原有的 `str(event.get_message())` + 正则匹配 QQ 号的方式不够健壮，且使用了过时的 CQ 码拼接字符串。
参考 jmdownloader，应该直接通过遍历 `MessageSegment` 来精准提取 AT 目标。
用户明确要求仅支持 AT，不支持纯文本 QQ 号，这简化了逻辑并提高了使用规范性。

## Implementation Plan
1. 研究 jmdownloader 的 AT 提取方式
2. 查找 handler.py 中所有旧式 CQ 码使用处
3. 实现 `_extract_target_user_id` 辅助函数（仅支持 AT）
4. 重构 `handle_zan_other` 和 `handle_poke_other`
5. 替换所有 `Message(f"[CQ:at...]")` 为 `MessageSegment.at()`
6. 更新 error message 和 README

## Progress Tracking

**Overall Status:** Completed - 100%

### Subtasks
| ID  | Description            | Status   | Updated    | Notes                        |
| --- | ---------------------- | -------- | ---------- | ---------------------------- |
| 2.1 | 分析 jmdownloader 模式 | Complete | 2026-02-15 | 确认使用 MessageSegment 遍历 |
| 2.2 | 创建辅助函数           | Complete | 2026-02-15 | `_extract_target_user_id`    |
| 2.3 | 重构提取逻辑           | Complete | 2026-02-15 | 移除正则提取 QQ 号           |
| 2.4 | 替换响应中的 CQ 码     | Complete | 2026-02-15 | 使用 MessageSegment.at()     |
| 2.5 | 更新文档和提示         | Complete | 2026-02-15 | README 和错误提示同步更新    |

## Progress Log
### 2026-02-15
- 实现了 `_extract_target_user_id`，仅从 `seg.type == "at"` 中提取 `seg.data["qq"]`
- 移除了所有 `re` 模块对于 QQ 号的匹配逻辑（保留 `on_regex` 触发器）
- 移除了 `handler.py` 中未使用的 `re` 导入
- 统一了错误提示为 "请@目标用户"
- 所有的 `Message` 构造改为 `MessageSegment` 运算
- 更新 README 移除了 "QQ号" 相关描述
- 测试通过，代码检查通过
