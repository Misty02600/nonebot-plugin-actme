# Tech Context

## 技术栈
- **语言**: Python >= 3.11
- **框架**: NoneBot2 (>= 2.4.2)
- **适配器**: nonebot-adapter-onebot (>= 2.4.6, OneBot V11)
- **构建系统**: uv_build
- **包管理器**: uv

## 开发工具链
| 工具             | 用途                | 配置位置                           |
| ---------------- | ------------------- | ---------------------------------- |
| Ruff             | Lint + Format       | `pyproject.toml [tool.ruff]`       |
| BasedPyright     | 类型检查            | `pyproject.toml [tool.pyright]`    |
| pytest + nonebug | 测试                | `pyproject.toml [tool.pytest]`     |
| commitizen       | 提交规范 + 版本管理 | `pyproject.toml [tool.commitizen]` |
| git-cliff        | 变更日志            | `cliff.toml`                       |
| prek             | 预提交钩子          | `.pre-commit-config.yaml`          |
| just             | 任务编排            | `justfile`                         |

## 项目结构
```
src/nonebot_plugin_actme/
├── __init__.py    # 插件元数据 + 导入 handler
├── config.py      # 配置定义 + get_plugin_config
└── handler.py     # 命令处理器（禁言/点赞/戳）
tests/
├── conftest.py    # 测试夹具（NoneBot 初始化）
├── fake.py        # 虚拟事件工厂
└── plugin_test.py # 插件集成测试
```

## 关键依赖
- `nonebot2` - 机器人框架
- `nonebot-adapter-onebot` - OneBot V11 协议适配

## 开发命令
```bash
uv sync --all-groups   # 安装依赖
just test              # 运行测试
just lint              # 代码检查
just check             # 类型检查
just bump              # 版本升级
```

## 技术约束
- 仅支持 OneBot V11 适配器
- 禁言功能需要 bot 有群管理员权限
- 点赞功能受 QQ 每日上限限制
