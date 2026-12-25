# Project engineering rules

Use the installed ai-engineering-standards skill (v1.1 or later) on requirements, design, implementation, review, tests and delivery. If unavailable, do not claim its checks ran; obtain the agreed rules or follow project-specific equivalents. User-approved constraints and existing API compatibility take precedence.

## Project-specific settings
- Language / standard: [set explicitly; C++11 by default for new C++ projects]
- Compiler / Qt / target OS and architecture: [fill in; no silent upgrades]
- Build/test commands, fixtures and safe output paths: [fill in]
- Production / extra self-developed source roots and exclusions: [fill in]
- Required memory-leak detector and actual target environment: [fill in]
- Requirements/design baseline, approved scope and approval/traceability records: [fill in]
- UI visual specification, target screen/DPI and interaction checks (if applicable): [fill in]
- Acceptance criteria and permitted exceptions: [fill in]

Keep UI and business separate; use approved style and meaningful Doxygen. Run applicable quality gates with actual evidence. Do not alter scope, hide failing tests, fake verification or treat the skill as authorization for unrelated actions.

Use full review and explicit approval before major implementation; streamline low-risk local fixes and retain regression verification. Do not write product code during review-only work. For Qt UI, apply the agreed industrial visual design or project design system; preserve UI/business separation and verify actual UI behavior and visual states.
