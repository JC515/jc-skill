# 常用外部 Skill 索引

> 整理自 WorkBuddy 生态中好用的外部 Skill，分门别类，方便查阅与安装。
> 安装方式：`npx clawhub install <slug>`（ClawHub）或 `npx skills add <owner/repo@skill>`（Skills.sh）

---

## 📝 文本处理

### humanizer — 文本去 AI 味

| 项目 | 内容 |
|------|------|
| **来源** | ClawHub |
| **安装** | `npx clawhub install humanizer` |
| **能力** | 识别并消除 AI 生成文本的痕迹，基于 Wikipedia "Signs of AI writing" 指南，覆盖 24 种模式（内容、语言语法、风格、沟通四大类） |
| **场景** | 改写文章/报告/邮件使其更自然；消除 AI 味；润色译文 |
| **核心特色** | 不只是替换词，而是注入真人的语气和个性（opinion、rhythm、first-person、specificity） |

---

## 📊 演示文稿

### ppt-master — 多格式转 PPT

| 项目 | 内容 |
|------|------|
| **来源** | ClawHub |
| **安装** | `npx clawhub install ppt-master` |
| **能力** | PDF/DOCX/URL/Markdown 等源文档 → 高品质 SVG 页面 → 导出 PPTX |
| **场景** | 做 PPT/演示文稿；从已有文档生成演示；美化现有 PPTX |
| **核心特色** | 多角色协作（Strategist/Executor）、实时预览、模板系统、SVG 质量检查、演讲备注、动画/配音支持 |

**工作流概览：**

```
Source Document → Create Project → [Template] → Strategist → Image Generator → Executor → Quality Check → Post-processing → Export
```

---

## 🔍 Skill 搜索

### skill-finder — 跨生态搜索安装 Skill

| 项目 | 内容 |
|------|------|
| **来源** | ClawHub |
| **安装** | `npx clawhub install skill-finder` |
| **能力** | 在 ClawHub 和 Skills.sh 两大生态中搜索、评估、推荐、安装外部 Skill |
| **场景** | "有没有一个 skill 能做 X"；需要扩展 WorkBuddy 能力但不确定选哪个 |
| **核心特色** | 双源搜索 + 质量评估 + 偏好记忆 + 安全边界 |

**搜索命令速查：**

```bash
# ClawHub
npx clawhub search "query"
npx clawhub inspect <slug>
npx clawhub install <slug>

# Skills.sh
npx skills find [query]
npx skills add <owner/repo@skill>
```

---

## 📦 相关生态 Skill

安装 `skill-finder` 后可进一步探索的生态内 Skill：

| Skill | 安装命令 | 说明 |
|-------|---------|------|
| **skill-manager** | `npx clawhub install skill-manager` | 管理已安装 Skill，建议更新 |
| **skill-builder** | `npx clawhub install skill-builder` | 从零创建新 Skill |
| **skill-update** | `npx clawhub install skill-update` | 更新现有 Skill |

---

> 维护者：JC515
> 最后更新：2026-07-02
