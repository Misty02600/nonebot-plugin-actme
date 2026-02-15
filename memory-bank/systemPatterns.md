# System Patterns

## 架构模式

### 插件标准结构（与 nonebot-plugin-auto-emojimix 一致）
```
__init__.py  →  元数据 + 导入 handler（触发加载）
config.py    →  Config 类 + get_plugin_config 单例
handler.py   →  on_regex / on_message + handle 函数
```

### 设计模式
1. **模块导入触发加载**: `__init__.py` 中 `from . import handler as handler`，确保 handler 中的 matcher 注册被执行
2. **配置单例**: `config.py` 底部 `plugin_config = get_plugin_config(Config)` 创建全局配置实例
3. **私有辅助函数**: handler 中的业务逻辑抽取为 `_` 前缀的私有函数（如 `_ban_user`, `_send_likes`, `_poke_user`）
4. **依赖注入**: Handler 使用 injected `matcher: Matcher` 实例，传递给 helper 函数使用，避免直接使用全局 Matcher
5. **正则分发**: 使用 `on_regex` 匹配中文指令
6. **参数解析**: 优先从 `MessageSegment` 中提取参数（如 `@user`），摒弃不稳定的纯文本解析

### 命令处理模式
- **禁言**: 权限预检查（bot 权限 + 目标权限）→ 随机选时 → 执行 → 反馈
- **点赞**: 发送等待提示 → 循环点赞（5 轮 × 10 = 50）→ 删除提示 → 反馈
- **戳一戳**: 随机分支（拒绝 30% / 超级 10% / 普通 60%）→ 各自执行逻辑

### 测试模式
- `conftest.py`: session 级 NoneBot 初始化，通过 `load_from_toml` 加载插件
- `fake.py`: 事件工厂函数，使用默认值 + `**field` 覆盖
- `plugin_test.py`: 集成测试，验证元数据/处理器/配置加载

## 关键技术决策
- 使用 `on_regex` 而非 `on_command`：支持中文指令和灵活的模式匹配
- 每功能一个 matcher：禁言、点赞、点赞他人、戳、戳他人各自独立
- 配置使用 `pydantic.Field(description=...)` 描述配置项
