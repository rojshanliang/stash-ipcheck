# Stash IPCheck 连通性面板

将 [IPCheck.ing / MyIP](https://github.com/jason5ng32/MyIP) 的网站检测清单制作成 Stash「第三方服务」面板，支持 macOS 和 iOS。每个站点显示图标、HTTP 检测结果和本次请求耗时。

- **常用站点**：Google、GitHub、Claude、Gemini、Telegram、微信等 24 项。
- **分类站点**：AI、社交、流媒体、开发者、云服务和多个国家地区等 29 组；各组之间存在重叠，可按需启用。
- **节点测试**：在策略组或节点列表中长按节点，打开「代理信息 → 第三方服务」，可以测试该节点。

## 安装

在安装了 Stash 的设备上打开以下链接，按提示安装并启用覆写；也可以复制「原始文件」链接，在 Stash 的「覆写 → 安装」中使用。iOS/tvOS 需要 Stash 3.2.5 或更新版本，覆写使用了内嵌脚本 `payload`。macOS 和 iOS 已实机验证。

| 面板 | 一键安装 | 原始文件 |
| --- | --- | --- |
| 常用站点（24 项） | [安装](https://link.stash.ws/install-override/raw.githubusercontent.com/rojshanliang/stash-ipcheck/main/panels/defaults.stoverride) | [defaults.stoverride](https://raw.githubusercontent.com/rojshanliang/stash-ipcheck/main/panels/defaults.stoverride) |
| 伊朗（10 项） | [安装](https://link.stash.ws/install-override/raw.githubusercontent.com/rojshanliang/stash-ipcheck/main/panels/iran.stoverride) | [iran.stoverride](https://raw.githubusercontent.com/rojshanliang/stash-ipcheck/main/panels/iran.stoverride) |
| 俄罗斯（11 项） | [安装](https://link.stash.ws/install-override/raw.githubusercontent.com/rojshanliang/stash-ipcheck/main/panels/russia.stoverride) | [russia.stoverride](https://raw.githubusercontent.com/rojshanliang/stash-ipcheck/main/panels/russia.stoverride) |
| 中国（19 项） | [安装](https://link.stash.ws/install-override/raw.githubusercontent.com/rojshanliang/stash-ipcheck/main/panels/china.stoverride) | [china.stoverride](https://raw.githubusercontent.com/rojshanliang/stash-ipcheck/main/panels/china.stoverride) |
| 巴西（12 项） | [安装](https://link.stash.ws/install-override/raw.githubusercontent.com/rojshanliang/stash-ipcheck/main/panels/brazil.stoverride) | [brazil.stoverride](https://raw.githubusercontent.com/rojshanliang/stash-ipcheck/main/panels/brazil.stoverride) |
| 印度（18 项） | [安装](https://link.stash.ws/install-override/raw.githubusercontent.com/rojshanliang/stash-ipcheck/main/panels/india.stoverride) | [india.stoverride](https://raw.githubusercontent.com/rojshanliang/stash-ipcheck/main/panels/india.stoverride) |
| 尼日利亚（10 项） | [安装](https://link.stash.ws/install-override/raw.githubusercontent.com/rojshanliang/stash-ipcheck/main/panels/nigeria.stoverride) | [nigeria.stoverride](https://raw.githubusercontent.com/rojshanliang/stash-ipcheck/main/panels/nigeria.stoverride) |
| 德国（12 项） | [安装](https://link.stash.ws/install-override/raw.githubusercontent.com/rojshanliang/stash-ipcheck/main/panels/germany.stoverride) | [germany.stoverride](https://raw.githubusercontent.com/rojshanliang/stash-ipcheck/main/panels/germany.stoverride) |
| 阿尔巴尼亚（15 项） | [安装](https://link.stash.ws/install-override/raw.githubusercontent.com/rojshanliang/stash-ipcheck/main/panels/albania.stoverride) | [albania.stoverride](https://raw.githubusercontent.com/rojshanliang/stash-ipcheck/main/panels/albania.stoverride) |
| 科索沃（15 项） | [安装](https://link.stash.ws/install-override/raw.githubusercontent.com/rojshanliang/stash-ipcheck/main/panels/kosovo.stoverride) | [kosovo.stoverride](https://raw.githubusercontent.com/rojshanliang/stash-ipcheck/main/panels/kosovo.stoverride) |
| 泰国（16 项） | [安装](https://link.stash.ws/install-override/raw.githubusercontent.com/rojshanliang/stash-ipcheck/main/panels/thailand.stoverride) | [thailand.stoverride](https://raw.githubusercontent.com/rojshanliang/stash-ipcheck/main/panels/thailand.stoverride) |
| 墨西哥（15 项） | [安装](https://link.stash.ws/install-override/raw.githubusercontent.com/rojshanliang/stash-ipcheck/main/panels/mexico.stoverride) | [mexico.stoverride](https://raw.githubusercontent.com/rojshanliang/stash-ipcheck/main/panels/mexico.stoverride) |
| 希腊（12 项） | [安装](https://link.stash.ws/install-override/raw.githubusercontent.com/rojshanliang/stash-ipcheck/main/panels/greece.stoverride) | [greece.stoverride](https://raw.githubusercontent.com/rojshanliang/stash-ipcheck/main/panels/greece.stoverride) |
| 印度尼西亚（14 项） | [安装](https://link.stash.ws/install-override/raw.githubusercontent.com/rojshanliang/stash-ipcheck/main/panels/indonesia.stoverride) | [indonesia.stoverride](https://raw.githubusercontent.com/rojshanliang/stash-ipcheck/main/panels/indonesia.stoverride) |
| 法国（16 项） | [安装](https://link.stash.ws/install-override/raw.githubusercontent.com/rojshanliang/stash-ipcheck/main/panels/france.stoverride) | [france.stoverride](https://raw.githubusercontent.com/rojshanliang/stash-ipcheck/main/panels/france.stoverride) |
| AI（15 项） | [安装](https://link.stash.ws/install-override/raw.githubusercontent.com/rojshanliang/stash-ipcheck/main/panels/ai.stoverride) | [ai.stoverride](https://raw.githubusercontent.com/rojshanliang/stash-ipcheck/main/panels/ai.stoverride) |
| 社交（12 项） | [安装](https://link.stash.ws/install-override/raw.githubusercontent.com/rojshanliang/stash-ipcheck/main/panels/social.stoverride) | [social.stoverride](https://raw.githubusercontent.com/rojshanliang/stash-ipcheck/main/panels/social.stoverride) |
| 效率工具（12 项） | [安装](https://link.stash.ws/install-override/raw.githubusercontent.com/rojshanliang/stash-ipcheck/main/panels/productivity.stoverride) | [productivity.stoverride](https://raw.githubusercontent.com/rojshanliang/stash-ipcheck/main/panels/productivity.stoverride) |
| 教育（12 项） | [安装](https://link.stash.ws/install-override/raw.githubusercontent.com/rojshanliang/stash-ipcheck/main/panels/education.stoverride) | [education.stoverride](https://raw.githubusercontent.com/rojshanliang/stash-ipcheck/main/panels/education.stoverride) |
| 视频流媒体（13 项） | [安装](https://link.stash.ws/install-override/raw.githubusercontent.com/rojshanliang/stash-ipcheck/main/panels/streaming.stoverride) | [streaming.stoverride](https://raw.githubusercontent.com/rojshanliang/stash-ipcheck/main/panels/streaming.stoverride) |
| 音乐（12 项） | [安装](https://link.stash.ws/install-override/raw.githubusercontent.com/rojshanliang/stash-ipcheck/main/panels/music.stoverride) | [music.stoverride](https://raw.githubusercontent.com/rojshanliang/stash-ipcheck/main/panels/music.stoverride) |
| 体育（12 项） | [安装](https://link.stash.ws/install-override/raw.githubusercontent.com/rojshanliang/stash-ipcheck/main/panels/sports.stoverride) | [sports.stoverride](https://raw.githubusercontent.com/rojshanliang/stash-ipcheck/main/panels/sports.stoverride) |
| 旅行（10 项） | [安装](https://link.stash.ws/install-override/raw.githubusercontent.com/rojshanliang/stash-ipcheck/main/panels/travel.stoverride) | [travel.stoverride](https://raw.githubusercontent.com/rojshanliang/stash-ipcheck/main/panels/travel.stoverride) |
| 游戏（13 项） | [安装](https://link.stash.ws/install-override/raw.githubusercontent.com/rojshanliang/stash-ipcheck/main/panels/gaming.stoverride) | [gaming.stoverride](https://raw.githubusercontent.com/rojshanliang/stash-ipcheck/main/panels/gaming.stoverride) |
| 开发者（13 项） | [安装](https://link.stash.ws/install-override/raw.githubusercontent.com/rojshanliang/stash-ipcheck/main/panels/developer.stoverride) | [developer.stoverride](https://raw.githubusercontent.com/rojshanliang/stash-ipcheck/main/panels/developer.stoverride) |
| 云服务（13 项） | [安装](https://link.stash.ws/install-override/raw.githubusercontent.com/rojshanliang/stash-ipcheck/main/panels/cloud.stoverride) | [cloud.stoverride](https://raw.githubusercontent.com/rojshanliang/stash-ipcheck/main/panels/cloud.stoverride) |
| 金融（10 项） | [安装](https://link.stash.ws/install-override/raw.githubusercontent.com/rojshanliang/stash-ipcheck/main/panels/finance.stoverride) | [finance.stoverride](https://raw.githubusercontent.com/rojshanliang/stash-ipcheck/main/panels/finance.stoverride) |
| 加密货币（12 项） | [安装](https://link.stash.ws/install-override/raw.githubusercontent.com/rojshanliang/stash-ipcheck/main/panels/crypto.stoverride) | [crypto.stoverride](https://raw.githubusercontent.com/rojshanliang/stash-ipcheck/main/panels/crypto.stoverride) |
| 电商（13 项） | [安装](https://link.stash.ws/install-override/raw.githubusercontent.com/rojshanliang/stash-ipcheck/main/panels/ecommerce.stoverride) | [ecommerce.stoverride](https://raw.githubusercontent.com/rojshanliang/stash-ipcheck/main/panels/ecommerce.stoverride) |
| 新闻（11 项） | [安装](https://link.stash.ws/install-override/raw.githubusercontent.com/rojshanliang/stash-ipcheck/main/panels/news.stoverride) | [news.stoverride](https://raw.githubusercontent.com/rojshanliang/stash-ipcheck/main/panels/news.stoverride) |

若已经启用其他检测面板，可能出现同一服务的多张卡片；各分类也有交集，建议只选择需要的组。iCloud 同步覆写文件后，可能需要在另一台设备上单独启用。

## 如何理解结果

每张卡片请求 IPCheck 清单中的网站图标地址。HTTP 2xx 显示「可访问」和耗时；非 2xx 显示具体状态码；请求失败或超时显示「连接失败或超时」。时间包含连接过程，不等同于 ICMP Ping 或带宽测试。

这些结果只反映**指定图标地址**的 HTTP 响应：返回 403、404 不代表整个网站不可用；图标可访问也不能保证登录、AI 功能或流媒体地区解锁。各网站可能更改检测地址或限制自动请求。请求走 Stash 当前规则或所选节点。

品牌图标从 `https://ipcheck.ing/favicons/` 加载，无法访问该站点时图标可能不显示；检测请求不依赖这些图标资源。加载图标时该站点会收到常规的网络请求信息，例如出口 IP。

## 维护

`data/catalog.json` 是 IPCheck 清单快照，`scripts/generate.py` 生成所有覆写文件。修改清单或生成逻辑后运行：

```sh
python3 scripts/generate.py
node scripts/check.cjs
```

测试覆盖每个面板的配置、HTTP 成功、非 2xx 和连接失败分支，不代替在 Stash 中的实机测试。

## 来源与许可

站点和分类清单来自 [jason5ng32/MyIP](https://github.com/jason5ng32/MyIP)，快照为提交 [`bca3c66`](https://github.com/jason5ng32/MyIP/tree/bca3c66)。本项目按 [GNU AGPL-3.0](LICENSE) 发布；各品牌名称及图标归其相应权利人所有。此项目与 IPCheck.ing、Stash 或各服务提供商没有官方关联。
