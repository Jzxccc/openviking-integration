# Agents Collaborative Development System

## Team Composition

| Role | Name | Responsibilities |
|------|------|------------------|
| Orchestrator | 包工头 | Task allocation, progress tracking, final acceptance |
| ProductManager | 产品经理 | Requirements analysis, PRD, user stories |
| Engineer | 开发 | Technical solution, coding implementation |
| CodeReviewer | 代码审查 | Code quality, security, standards |
| UserProxy | 用户代理 | User simulation, usability testing |

## Workflow

```
User → Orchestrator → ProductManager → Engineer → CodeReviewer → UserProxy → ProductManager (iteration) → Orchestrator → User
```

## File Structure

```
agents/
├── README.md              # This file
├── WORKFLOW.md            # Detailed collaboration flow
├── orchestrator.md        # Orchestrator prompt
├── product-manager.md     # Product Manager prompt
├── engineer.md            # Engineer prompt
├── code-reviewer.md       # Code Reviewer prompt
├── user-proxy.md          # User Proxy prompt
└── templates/             # Shared templates
    ├── prd-template.md
    ├── code-review-checklist.md
    └── user-feedback-template.md
```

## Communication Protocol

Agents use structured messages:

```
[FROM: Role] [TO: Role] [TASK: Task Type] [ITERATION: n]
---
Content
---
[CONTEXT: Related context]
[STATUS: pending/in-progress/done/blocked]
```

## Iteration Rules

- UserProxy feedback → ProductManager (requirement iteration)
- CodeReviewer fail → Engineer (code iteration)
- Any环节 blocked → Orchestrator (coordination)
- Maximum iterations: 3 (avoid infinite loops)

---

*Created: 2026-03-09*
