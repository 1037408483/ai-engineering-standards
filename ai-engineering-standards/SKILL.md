---
name: ai-engineering-standards
description: Apply the user's reusable AI software engineering lifecycle and quality standard to requirements, architecture, implementation, review, testing and release. Includes risk-based approval gates, traceability, Allman/Google naming, C++11, Doxygen, Qt industrial UI design and memory leak detection. Apply generic rules to other languages; do not impose C++ or Qt on unrelated projects.
---

# AI 工程开发规范 v1.1

- **必须**：尊重用户当前任务、仓库 AGENTS.md、技术栈、现有 API/ABI 和批准的验收标准。先读工程结构、接口、未提交修改、构建与测试方式，确认基线。仅要求评审或报告时不编码；要求等待确认时等待。未知业务合同不臆造。
- **默认**：新 C++ 项目 C++11、4 空格 Allman、Google 命名、Doxygen；明确采用其他标准的项目遵从其版本。Qt 版本、编译器、平台和指标由项目决定；非 C++/Qt 工程应用通用纪律。
- **建议**：小步修改和验证，避免无关重构。已有代码默认只约束新增/修改范围，历史债务独立规划，不全仓格式化。项目批准的例外注明依据和影响。

## 阶段门禁与任务分级

先按 [需求和开发流程](references/lifecycle.md) 定级。新项目、重大功能、跨模块/接口/数据/权限变更、架构重构等必须完整评审；范围明确的低风险修复/小改动走轻量流程，仍须明确验收与回归。不能以任务规模小为由跳过用户明确要求的批准或必要测试。

1. **需求评审**：需求、非目标、约束、接口契约、异常场景、可验收指标、未知项和基线明确。正式开发不得以待确认的关键需求或假设代替事实。
2. **架构与设计评审**：按 [通用工程纪律](references/engineering.md) 核对模块、依赖、接口、数据和线程边界。Qt UI 按 [工业界面设计](references/qt-industrial-ui.md) 审核视觉与交互方案。
3. **开发计划**：定义实现任务、需求编号与验证方法、依赖、风险和回退。完整流程须有用户针对确定范围的明确批准（可以合并需求、设计、计划评审）；批准前只做允许的调查、评审、方案或授权的隔离验证。不自动进入编码；用户已经明确批准同一完整基线时不重复询问。
4. **编码实现**：C++ 工作读 [编码和可靠性](references/cpp-style.md) 与 [Doxygen 规则](references/doxygen.md)；Qt 项目同时读 [Qt 专项](references/qt-development.md)。其他语言遵循其项目规范。缺陷先复核证据、尽可能隔离复现、添加回归、最小相关修复；未能复现须注明证据和验证边界。需求变化重新评审受影响范围。
5. **代码评审**：核对变更、需求追踪、架构、契约、异常、安全和资源生命周期；关键模块尽可能经过独立审查，不能虚称自审即独立评审。
6. **测试验证**：按 [质量门禁](references/quality-gates.md) 实际构建、执行测试；C/C++ 产品发布必须包含 [内存泄漏与内存错误检测](references/memory-leaks.md)，Qt UI 要实际运行评审。不能用功能通过替代其他门禁。
7. **交付验收**：核对受测版本、配置、产物一致。记录实际环境、命令、结果、未验证风险、部署和回退。禁止虚报、删测试、降低阈值或关闭门禁来获得通过。

## 资源

- [需求评审模板](assets/templates/requirements-review.md)、[设计评审与开发计划模板](assets/templates/design-review.md)、[需求追踪矩阵](assets/templates/traceability.md)、[变更记录模板](assets/templates/change-request.md)、[发布检查清单](assets/templates/release-checklist.md)、[Qt 界面设计与验收模板](assets/templates/qt-ui-review.md)。按任务规模复制/裁剪到项目约定的文档位置；已有等价文档优先复用，不生成重复真源或空模板。
- 新工程经项目允许采用 assets/.clang-format、assets/.clang-tidy、assets/Doxyfile；已有工程比较配置，不盲目覆盖。适配实际工具版本、路径和编译数据库。assets/AGENTS.md 是项目引用模板，补齐项目专属约束后使用。
- scripts/cpp_quality.py：指定自研生产及其他源码根，只读统计注释率、检查格式。有效纯注释率生产及全集分别 ≥20%；排除空行、装饰行、第三方、生成代码；混合行算代码。词法估算不代表语义质量或 Doxygen 覆盖证明。
- scripts/capture_check.py：对明确授权、已审查的命令保存日志和退出状态。正常退出不自动证明运行了有效测试或硬件真实验收。
- scripts/test_cpp_quality.py 与 scripts/test_capture_check.py：修改工具后执行自测；自测不算产品通过。

## 验收底线

UI 与业务层解耦，关键业务可脱离界面独立验证。Qt 界面默认专业工业软件风格，视觉一致、清晰易读、状态与操作反馈真实；用户批准的产品视觉要求优先。自研头/源文件、类、结构体和函数前置说明覆盖 100%；公开契约完整，重要字段语义清晰；不得重复文档、填充无意义注释、虚构行为。未解决的高风险缺陷、泄漏、资源生命周期问题禁止静默放行；历史债务的例外需明确批准。模拟、静态、跨编译、工具缺失、异平台、未执行结果不能算目标平台实测通过。
