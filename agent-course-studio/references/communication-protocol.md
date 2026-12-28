# 可见沟通协议

用户要看到角色之间的真实沟通。记录必须能复核，禁止事后补写从未发生的讨论。

## 记录文件

每轮运行使用：

```text
studio/runs/<run-id>/
  brief.md
  transcript.md
  analyze.md
  course-map-draft.md
  sources.md
  tech-review.md
  pilot-log.md
  decisions.md
  gate-report.md
```

未进入的阶段可以不建对应文件，但 `brief.md`、`transcript.md`、`decisions.md` 必须存在。

## transcript 条目格式

```markdown
## [timestamp] ROLE -> ROLE_OR_ALL
- 输入：
- 主张：
- 证据：
- 请求：
- 状态：open | accepted | rejected | escalated
```

## 对话展示

每个角色完成一步后，在对话中给出该角色的短记录，格式与 transcript 一致。禁止只给“团队已讨论并一致同意”这类无法复核的句子。

## 独立执行

优先为每个角色启动独立执行单元，并只提供该角色需要的输入。

- SME 不接收“请直接写通过”
- Pilot Learner 不接收作者的隐藏实现说明
- 技术审校接收待跑目录和讲义命令

角色交接必须遵守 [collaboration-patterns.md](collaboration-patterns.md) 的起草-审阅-汇总、审查回路和信息隔离。

若当前环境不能启动独立执行单元，PM 仍按角色顺序切换，并在 transcript 首条写明：`execution_mode: sequential-single-agent`。

## 禁止事项

- 伪造其他角色的发言
- 删除已记录的异议
- 把未运行的命令写成已通过
- 在用户未要求时隐藏失败记录
