# 质量门禁和交付记录

按 lifecycle.md 在编码前完成适用需求、设计及计划门禁；按任务规模选适用检查；发布必须复核全部适用项。静态评审只列未运行，不擅自进入开发。工具自测不能当产品通过。

| 门禁 | 最低要求 |
|---|---|
| 需求/范围 | 需求和计划基线已确认；重要需求可追踪；实际变更与需求对应，无未授权副作用 |
| 设计/变更 | 适用的设计评审和重大变更有真实批准记录；受影响验收、兼容与风险已更新 |
| 架构/代码评审 | 依赖方向、接口、边界、错误、资源释放；关键模块独立复核状态有证据；无未经批准的高风险问题 |
| 构建 | 目标标准与版本实际编译；新增相关告警处理；Debug/Release 按项目 |
| 静态检查 | clang-format、clang-tidy、编译器告警；记录版本和编译数据库，不盲目 auto-fix |
| 注释 | Doxygen 缺失及错误检查、源码评审；生产和全集各 ≥20%；旧债务如实记录 |
| 测试 | 正常、异常、边界、回归；实际入口、用户工作流、输出断言；不能只看不崩溃 |
| 内存/资源 | C/C++ 发布必须有适用泄漏检测及内存错误检查，资源/线程生命周期验证（参见 memory-leaks.md） |
| Qt UI | 适用时核对批准的工业风或项目视觉规范；真实界面运行、布局/DPI/可读性、控件状态和关键交互证据；参见 qt-industrial-ui.md |
| 平台/交付 | 源码及编译配置可追溯，目标机和部署依赖有效；不能用别的平台替代 |

## 可执行检查

根据实际路径调整，不含第三方或生成代码。
    python3 /path/to/skill/scripts/cpp_quality.py comments --root . --production src include --extra tests examples --exclude 'src/generated/**'
    python3 /path/to/skill/scripts/cpp_quality.py format --root . --production src include --extra tests examples
    python3 /path/to/skill/scripts/capture_check.py --label unit-test --cwd . --log evidence/unit-test.log --timeout 600 -- ctest --test-dir build --output-on-failure

源码目录必须存在且非空；格式检查只比较输出不改代码。确认实际格式器版本及配置。若与既有配置冲突，不覆盖。日志文件使用新路径；审查命令范围，不在参数包含秘密。正常退出仅为命令状态，检查真实用例数、跳过和断言。工具缺失不是 PASS。

最终记录：检查名称、实际环境/源码或构建标识、命令与日志、PASS/FAIL/NOT RUN/BLOCKED/N/A、覆盖范围及剩余风险。N/A 说明不适用依据；阻塞强制发布门禁时报告解除条件，不声称验收完成。

发布记录复用 assets/templates/release-checklist.md；未关闭需求、重大风险、测试阻塞和例外说明来源及责任，不能把延期、用户授权例外或工具不可用当作实际 PASS。
