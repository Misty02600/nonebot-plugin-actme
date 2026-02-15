# [TASK004] - Matcher 依赖注入

**Status:** Completed
**Added:** 2026-02-15
**Updated:** 2026-02-15

## Original Request
@[e:\Dev\Projects\MigutBot\nonebot-plugin-actme\src\nonebot_plugin_actme\handler.py:L59] 这里应该依赖注入matcher。类似的地方也做修改

## Thought Process
用户指出代码中直接使用了全局定义的 Matcher 对象（如 `mute.send`）发送消息，这不符合 NoneBot 最佳实践。
应该通过 Handler 函数参数注入 `matcher: Matcher` 实例，并将其传递给辅助函数使用。
这样可以确保使用的是当前上下文的 Matcher 实例。

## Implementation Plan
1. 修改 `_ban_user` 接受 `matcher: Matcher` 参数
2. 修改 `handle_mute` 注入 `matcher` 并传给 `_ban_user`
3. 修改 `handle_zan` 注入 `matcher` 并替换 `zan.send/finish`
4. 修改 `handle_zan_other` 注入 `matcher` 并替换 `zan_other.send/finish`
5. 检查 `poke` 相关函数（发现已经实现了注入，无需修改）

## Progress Tracking

**Overall Status:** Completed - 100%

### Subtasks
| ID  | Description         | Status   | Updated    | Notes                            |
| --- | ------------------- | -------- | ---------- | -------------------------------- |
| 4.1 | 重构禁言模块 (mute) | Complete | 2026-02-15 | `_ban_user`, `handle_mute`       |
| 4.2 | 重构点赞模块 (zan)  | Complete | 2026-02-15 | `handle_zan`, `handle_zan_other` |
| 4.3 | 验证代码一致性      | Complete | 2026-02-15 | ruff check passed                |

## Progress Log
### 2026-02-15
- 将 `handler.py` 中所有的全局 Matcher 调用（如 `mute.send`, `zan.finish`）替换为注入的 `matcher` 实例调用
- 统一了所有 Handler 和辅助函数的签名风格
- 通过 ruff 检查
