# [TASK003] - ID 类型统一

**Status:** Completed
**Added:** 2026-02-15
**Updated:** 2026-02-15

## Original Request
所有 ID 类型使用 `str`。

## Thought Process
用户希望内部逻辑统一使用字符串类型的 ID（user_id, group_id），这有助于与其他系统或非整数 ID 的平台兼容，也是一种常见的动态语言实践。
由于 `nonebot-adapter-onebot` 的 API 和事件对象通常使用 `int`，我们需要在接收到 ID 时转换为 `str`，在调用 API 时转换回 `int`。

## Implementation Plan
1. 修改 `_extract_target_user_id` 返回 `str | None`
2. 修改所有辅助函数签名（`_ban_user`, `_send_likes`, `_poke_user`）接受 `str` ID
3. 在 Handler 中提取事件 ID 时立即转换为 `str`
4. 在调用 Bot API（如 `get_group_member_info`, `set_group_ban`, `send_like`）前显式转换回 `int`

## Progress Tracking

**Overall Status:** Completed - 100%

### Subtasks
| ID  | Description               | Status   | Updated    | Notes                            |
| --- | ------------------------- | -------- | ---------- | -------------------------------- |
| 3.1 | 更新提取函数返回类型      | Complete | 2026-02-15 | `str                             | None` |
| 3.2 | 更新业务逻辑函数签名      | Complete | 2026-02-15 | 全部使用 `str`                   |
| 3.3 | 添加 API 调用前的类型转换 | Complete | 2026-02-15 | `int(user_id)` / `int(group_id)` |
| 3.4 | 验证代码一致性            | Complete | 2026-02-15 | ruff check passed                |

## Progress Log
### 2026-02-15
- 完成了所有 ID 类型的字符串化改造
- 确保了所有 Bot API 调用都接收到了正确的 `int` 类型参数
- 保持了内部逻辑的一致性，避免了混用 `int` 和 `str` 带来的潜在问题
