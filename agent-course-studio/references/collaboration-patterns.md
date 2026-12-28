# 多角色协作模式

本页只约束 Skill 内部角色如何交互。它不提供课程大纲，也不授权把外部课程内容写进讲义。

## 从开源多角色系统吸收的交互机制

以下机制来自 2026-12-28 核对过的开源仓库文档，只迁移协作方式：

| 来源 | 当日可核对机制 | 本 Skill 用法 |
| --- | --- | --- |
| [DaRL-GenAI/instructional_agents](https://github.com/DaRL-GenAI/instructional_agents) 的 [WORKFLOW_DOCUMENTATION.md](https://raw.githubusercontent.com/DaRL-GenAI/instructional_agents/main/docs/WORKFLOW_DOCUMENTATION.md) | Foundation 阶段按任务顺序推进；常见交接是一方起草、另一方审阅、再汇总成文；Copilot 模式在阶段前后允许用户反馈，并可重跑当前阶段 | 角色按阶段交接；审阅意见必须可见；用户可在暂停点要求重跑当前阶段 |
| [crewAIInc/course-generator](https://github.com/crewAIInc/course-generator) | Flow 负责校验、路由、重试和状态；Crew 内角色分工执行；审查失败进入修订回路，通过或达到重试上限后才收尾 | PM 先做开跑校验；质量门失败退回责任角色；达到返工上限后升级给用户 |

后续若改协作规则，必须重新打开上述文档核对，不得凭印象改写机制。

## 交接契约

每次角色交接必须带齐：

- `from` / `to`
- 本步输入文件
- 本步主张
- 证据路径或运行记录
- 明确请求：审阅、实跑、试学、返工、升级
- 状态：`open | accepted | rejected | escalated`

下游角色只根据交接契约和自己被授权阅读的文件工作。

## 起草-审阅-汇总

适用于目标、地图、讲义、验收：

1. 责任作者起草
2. 对口审阅角色只提问题、证据和修改请求，不直接改写成“已通过”
3. PM 汇总决定，写入 `decisions.md`
4. 作者按决定修订
5. 原审阅角色复核

作者不得跳过审阅直接进入下一阶段。

## 审查回路

技术审校或 Pilot Learner 失败时：

1. 记录失败命令、输出、卡点
2. PM 把任务退回责任角色
3. 只修失败项
4. 重跑技术审校和 Pilot Learner
5. 同一问题两轮仍失败，升级给用户并暂停

## 信息隔离

- Pilot Learner 只读学员可见文件
- 技术审校可读待跑代码和讲义命令，不替作者补写未交付步骤
- SME 审技术主张时必须核对文档或本地运行
- 任何角色都不得读取“预期结论”后再倒填试学或测试结果

## 用户可见性

每个交接都要同时出现在：

- 当前对话的角色发言
- `studio/runs/<run-id>/transcript.md`

禁止用“团队已对齐”代替具体交接记录。
