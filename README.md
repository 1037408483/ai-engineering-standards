# AI 工程开发规范 · AI Engineering Standards

**v1.1** · **MIT** · 面向 AI 辅助软件开发的可复用 Agent Skill，重点支持 C++11 / Qt Widgets 工程，亦可将通用工程规则用于其他技术栈。

很多 AI 开发任务失败并非因为代码不会写，而是需求、边界、接口和验收没有先明确。这里将需求评审、设计、实现、测试与交付贯穿整个开发生命周期，并按风险选择完整或轻量流程，降低反复返工的成本。

## 核心内容

| 主题 | 规范 |
|---|---|
| 生命周期 | 需求评审 → 设计评审 → 开发计划 → 编码 → 代码评审 → 验证 → 交付 |
| 需求与变更 | 重要需求编号、可验收指标、追踪矩阵、批准范围、变更影响及回退 |
| C++ | C++11 为新工程默认值；Allman 宽松布局、Google 风格命名、Doxygen 契约、有效注释 |
| Qt | UI 与业务解耦，Model/View、线程及对象生命周期，专业工业风、统一视觉和实际 UI 验收 |
| 质量 | 构建、静态检查、功能/异常/回归、内存泄漏及内存错误检测、目标平台证据 |
| 交付 | 版本、配置、测试日志、产物、已知风险及部署回退对应 |

本规范不是对所有工程强制同一技术栈，也不是某项软件成熟度认证。新项目和重大变更采用完整评审；普通局部修改采用轻量流程。以项目约束、现有接口和用户已批准的要求为准。

## 使用方式

### 在 Codex 或支持 Agent Skill 的工具中使用

如果你的工具提供从 GitHub 安装 Skill 的入口，选取本仓库中的 `ai-engineering-standards/` 目录（其中包含 `SKILL.md`）。对于 Codex，可直接请求：

> 请安装 GitHub 仓库 1037408483/ai-engineering-standards 中的 ai-engineering-standards Skill。

也可通过本地 Git 下载：

    git clone https://github.com/1037408483/ai-engineering-standards.git

将完整的 `ai-engineering-standards/` 子目录复制到你的 Agent Skill 目录，保留 references、assets、scripts 等相对路径。Codex CLI 的用户 Skill 路径通常为 `$CODEX_HOME/skills`（未设置时通常为 `~/.codex/skills`），具体遵循你的工具环境。若已存在同名 Skill，请比较版本并备份，而非直接覆盖。

安装后，在开发任务中指定：

> 使用 $ai-engineering-standards。先阅读本工程、确认需求与边界，输出评审和开发计划；未确认重大需求前不得正式编码。

也可以直接阅读 [SKILL.md](ai-engineering-standards/SKILL.md) 和参考文档，在其他开发工具中适配使用。

### 工程模板与检查工具

- [需求评审](ai-engineering-standards/assets/templates/requirements-review.md)
- [设计评审与开发计划](ai-engineering-standards/assets/templates/design-review.md)
- [需求追踪矩阵](ai-engineering-standards/assets/templates/traceability.md)
- [变更记录](ai-engineering-standards/assets/templates/change-request.md)
- [交付与质量门禁](ai-engineering-standards/assets/templates/release-checklist.md)
- [Qt UI 设计与验收](ai-engineering-standards/assets/templates/qt-ui-review.md)

[工程配置模板](ai-engineering-standards/assets/) 包含 AGENTS.md、clang-format、clang-tidy 和 Doxyfile；使用前对照项目已有约定与实际工具版本，不盲目覆盖。

两个 Python 辅助工具提供只读注释率/格式检查和执行结果日志记录。查看参数：

    python3 ai-engineering-standards/scripts/cpp_quality.py --help
    python3 ai-engineering-standards/scripts/capture_check.py --help

运行内置自测：

    python3 ai-engineering-standards/scripts/test_cpp_quality.py
    python3 ai-engineering-standards/scripts/test_capture_check.py

自测仅验证辅助工具，不能替代产品测试。内存泄漏和 UI 验收必须使用与项目相符的真实检测工具、测试数据和环境；不能将未执行、静态分析或其他平台结果写成通过。

## 版本

- **v1.1**：七阶段评审与风险分级、需求变更控制、工业风 Qt UI、六套工程模板。
- **v1.0**：工程、C++11、Qt、Doxygen、代码质量与内存泄漏测试基础规范。

## 反馈与贡献

欢迎在 [Issues](https://github.com/1037408483/ai-engineering-standards/issues) 提出规范建议、报告矛盾或分享实际工程验证；也欢迎提交 Pull Request。请参阅 [贡献说明](CONTRIBUTING.md)。请勿提交客户源码、私有协议、密钥、私人信息或其他无权公开的材料。

## License

[MIT License](LICENSE).
