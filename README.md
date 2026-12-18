# astrbot_plugin_admin_only_ai

一个 AstrBot 插件：**只允许管理员发起 AI（LLM）对话**，其他功能保持开放。

> 仓库：<https://github.com/qichen-sbgh/astrbot_plugin_admin_only_ai>

## 功能

- 在每次 LLM 请求前检查发送者身份：
  - `admins_id` 中的管理员：正常进行 AI 对话；
  - 普通成员：拦截该 LLM 请求，AI 不会回复；
- 只拦截 AI/LLM 请求，不影响普通指令、插件命令、事件监听等其他功能；
- WebChat（通过已登录的 AstrBot 控制台访问）默认放行；
- 可选：拦截时给普通成员回复一条提示（默认关闭，避免在群里刷屏）。

## 安装

在 AstrBot WebUI 的插件市场中通过仓库地址安装：

```text
https://github.com/qichen-sbgh/astrbot_plugin_admin_only_ai
```

或者手动部署：把本仓库放到 AstrBot 的 `data/plugins/astrbot_plugin_admin_only_ai` 目录，然后重启 AstrBot。

## 配置

在 WebUI 的插件配置中：

| 配置项 | 类型 | 默认值 | 说明 |
|---|---|---|---|
| `notify_on_block` | bool | `false` | 拦截非管理员 AI 请求时是否回复提示 |
| `notify_message` | string | `仅管理员可以使用 AI 对话。` | 提示文本 |

管理员身份来自 AstrBot 的 `admins_id`，在 WebUI 的「配置文件 → 访问控制 → 管理员 → 管理员 ID」中设置，也可以用 `/sid` 获取用户 ID。

## 实现方式

插件使用 AstrBot 的 `@filter.on_llm_request()` 钩子。AstrBot 在调用模型前会触发该钩子；若非管理员，插件调用 `event.stop_event()` 中止本次请求，因此不会产生 AI 回复。其他插件处理器在这之前仍会正常执行，非 AI 功能不受影响。

## 注意事项

- 该插件限制的是通过 AstrBot 请求钩子发起的 AI 对话；若有其他插件绕过钩子直接调用模型 provider，本插件无法拦截。
- 需要 AstrBot 4.x（在 AstrBot v4.30.5 上测试通过）。
- 普通成员触发 AI 时默认静默忽略；如需提示，请开启 `notify_on_block`。

## License

MIT
