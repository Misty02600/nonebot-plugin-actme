# Active Context

## 当前状态
项目已完成初始重构，从模板状态转换为正式插件结构。

## 最近完成的工作（2026-02-15）
### 项目重构
- 将 `__main__.py` 中的所有逻辑迁移到 `handler.py`（参考 nonebot-plugin-auto-emojimix 的项目结构）
- 重写 `__init__.py`：正确的插件元数据（name/description/homepage）
- 重写 `config.py`：添加 `get_plugin_config` + `Field(description=...)`
- 修复 bug：原代码中 `poke_other` 变量名重复（赞他人和戳他人都用了同一个名字），重命名为 `zan_other`
- 删除未使用的依赖导入（`tarina`, `group_dict`, `ONE_OR_MORE` 等）
- 使用 `# region` 块注释优化代码结构
- 优化参数解析（**仅支持 AT**，不再支持纯文本 QQ 号）
- 统一 ID 类型（**所有 user_id/group_id 使用 str** 传输，调用 API 时转回 int）
- 优化代码结构：使用 **Matcher 依赖注入**，避免直接调用全局 Matcher 对象
- 功能增强：**戳一戳概率配置化**（poke_refuse_prob, poke_super_prob, poke_more_prob）

### 元数据更新
- `pyproject.toml`：name → `nonebot-plugin-actme`，author → Misty02600，URLs 更新，添加 `nonebot-adapter-onebot` 依赖
- 删除 `readme_template.md` 和 `initialize.yml`（初始化工作流已不需要）

### 文档更新
- 全新 `README.md`：完整的安装/配置/使用说明，跟参考项目格式一致

### 测试更新
- `conftest.py`：简化，总是设置 `ENVIRONMENT=test`
- `fake.py`：采用直接实例化模式，不再用 `pydantic.create_model`
- `plugin_test.py`：测试元数据、handler 加载、配置加载

## 下一步
- 添加 `units/` 目录做更细粒度的单元测试
- 考虑是否需要添加更多配置项（如戳一戳概率配置化）
- 发布到 PyPI
