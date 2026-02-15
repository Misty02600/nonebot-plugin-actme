"""插件集成测试"""

import pytest
from nonebug import App


@pytest.mark.asyncio
async def test_plugin_metadata(app: App):
    """测试插件元数据加载是否正常"""
    from nonebot import require

    assert require("nonebot_plugin_actme")

    from nonebot_plugin_actme import __plugin_meta__

    assert __plugin_meta__.name == "actme"
    assert __plugin_meta__.description == "唔唔？你想被xx嘛~？禁言/点赞/戳一戳互动插件"
    assert __plugin_meta__.type == "application"
    assert __plugin_meta__.supported_adapters is not None
    assert "~onebot.v11" in __plugin_meta__.supported_adapters


@pytest.mark.asyncio
async def test_handler_loaded(app: App):
    """测试命令处理器加载是否正常"""
    from nonebot import require

    require("nonebot_plugin_actme")

    from nonebot_plugin_actme.handlers import ban, poke, poke_other, zan, zan_other

    assert ban is not None
    assert zan is not None
    assert zan_other is not None
    assert poke is not None
    assert poke_other is not None


@pytest.mark.asyncio
async def test_config_loaded(app: App):
    """测试配置加载是否正常"""
    from nonebot import require

    require("nonebot_plugin_actme")

    from nonebot_plugin_actme.config import plugin_config

    assert plugin_config is not None
    assert plugin_config.mute_times == [1, 5, 10, 30]
