---
name: character-sheet-generator
version: 1.0.0
description: "专业人物角色设定板（Character Sheet / 三视图）生成技能。当用户需要生成角色三视图、人物设定图、角色参考板、原画设定稿，或提到'角色板'、'三视图'、'人物设定'、'character sheet'、'人设图'、'turnaround'时使用。支持国风古风、现代写实、动漫二次元、科幻赛博等多种风格，可生成包含正面/侧面/背面三视图、面部特写、配色色板、局部细节、身高比例对照的专业角色设定图。"
metadata:
  category: image-generation
  tags: ["character-design", "ai-art", "character-sheet", "turnaround", "三视图", "人设"]
  compatible_models: ["jimeng", "midjourney", "dall-e", "stable-diffusion", "seedream"]
author: "AI Character Design Studio"
---

# 人物角色设定板生成器

> 一个专业的AI图像生成提示词工程技能，用于生成标准化的人物角色设定板（Character Design Sheet / Turnaround）。

## 技能概述

本技能帮助用户生成专业级的人物角色设定板，包含：

- **主视觉区**：正面 + 侧面 + 背面 三个核心视角（半身像）
- **补充信息区**：面部特写 + 配色色板（附色值标注）
- **局部细节区**：配饰、纹样、关键道具的放大展示
- **全身比例照**：带身高标尺的全身立绘，含黄金比例参考

## 快速使用

### 基础调用格式

当用户需要生成角色设定板时，按以下流程操作：

1. **收集角色参数**（如用户未提供完整信息，主动询问缺失项）：
   - 性别 / 年龄外观
   - 面部特征（脸型、眉眼、表情、气质）
   - 发型发色
   - 服饰风格与配色
   - 身高体型
   - 艺术风格（写实/动漫/古风/科幻等）
   - 关键配饰与身份标识

2. **选择对应风格模板**（从 `templates/` 目录选择）：
   - `templates/base.md` - 基础通用模板
   - `templates/ancient_chinese.md` - 国风古风汉服（推荐）
   - `templates/realistic.md` - 真人写实
   - `templates/anime.md` - 动漫二次元
   - `templates/modern.md` - 现代都市
   - `templates/sci-fi.md` - 科幻赛博
   - `templates/fantasy.md` - 西式奇幻

3. **填充模板变量**，生成最终提示词

4. **调用图像生成工具**（如 byted-seedream-image-generate 或其他AI绘图工具）生成图片

### 最简调用示例

```
用户：帮我生成一个20岁古风女子的角色板，穿粉色汉服，黑长发，身高165cm
→ 使用 ancient_chinese 模板，填充参数，生成提示词，输出图片
```

## 模板变量说明

所有模板支持以下变量，使用 `{{变量名}}` 标记：

| 变量名 | 说明 | 示例值 |
|--------|------|--------|
| `{{gender}}` | 性别 | 女性/男性 |
| `{{age}}` | 外观年龄 | 20岁 |
| `{{face_shape}}` | 脸型 | 瓜子脸/鹅蛋脸/方圆脸 |
| `{{expression}}` | 表情神态 | 微笑/冷傲/温柔/轻蔑 |
| `{{eyebrow_type}}` | 眉型 | 柳叶眉/剑眉/远山眉 |
| `{{eye_type}}` | 眼型 | 杏仁眼/丹凤眼/桃花眼 |
| `{{eye_temperament}}` | 眼神气质 | 眼神温柔/眼神傲慢/目光坚毅 |
| `{{hair_style}}` | 发型 | 黑长发束起/高马尾/双马尾/发髻 |
| `{{hair_accessories}}` | 发饰 | 佩戴汉服头饰/发簪/步摇 |
| `{{height}}` | 身高 | 170cm/165cm/180cm |
| `{{temperament}}` | 整体气质 | 气质霸道清冷/温婉贤淑/英气逼人 |
| `{{outfit_description}}` | 服饰描述 | 粉底黑纹长襦裙配精美花饰刺绣 |
| `{{outfit_colors}}` | 主要配色 | 粉色+黑色+金色 |
| `{{key_accessories}}` | 关键配饰 | 玉坠发簪、珍珠耳坠、腰封流苏 |
| `{{style_keywords}}` | 风格关键词 | 超写实国风，8K高清纹理 |
| `{{background}}` | 背景 | 纯白色背景 |
| `{{quality_tags}}` | 质量标签 | 最高品质，细节丰富，masterpiece |

## 角色板标准布局规范

生成的角色设定板必须严格遵循以下布局（参考行业标准）：

```
┌─────────────────────────────────────────────────────────────┐
│  [主视区]     [侧视区]      [背视区]                        │
│  正面半身     侧面半身      背面半身    ← 上方：三视图半身    │
├────────────────┬────────────────────────────────────────────┤
│ [面部特写]     │                                            │
│  脸部大特写    │              [全身比例照]                    │
├────────────────┤           全身立绘 + 身高标尺                │
│  [配色色板]    │         （右侧标注cm刻度线）                 │
│ 主要颜色+色值  │                                            │
├────────────────┤                                            │
│ [局部细节区]   │                                            │
│ 发饰/耳饰/纹样 │                                            │
│ 等配饰放大展示  │                                            │
└────────────────┴────────────────────────────────────────────┘
```

### 各区详细要求

**1. 主视觉区（上方，横向三等分）**
- 正面半身（胸部以上）：清晰展示正脸、前襟、肩部装饰
- 侧面半身（胸部以上）：展示侧脸轮廓、发型侧面、侧面服饰线条
- 背面半身（胸部以上）：展示后脑勺发型、后背设计、背面装饰
- 三个视角人物大小一致，水平对齐

**2. 补充信息区（左侧）**
- 面部特写：脸部近距离特写，清晰展示五官妆容细节
- 配色色板：3-8个主要颜色色块，每个色块标注色值（如#F5D0C5浅粉、#1A1A1A玄黑）
- 按服饰层次顺序排列：主色→辅色→点缀色→金属色

**3. 局部细节区（左下角）**
- 小模块网格排列，每格展示一个关键部件
- 包含但不限于：发饰特写、耳饰/项链、腰封/腰带、鞋履、服饰纹样特写、手持道具
- 每个细节图背景独立，与主体风格一致

**4. 全身比例照（右侧，占据右侧大部分区域）**
- 人物全身立绘，标准站姿（双手自然交叠于身前或两侧）
- 人物右侧有垂直标尺，以10cm为刻度线，标注关键高度点
- 可加入黄金比例参考物（如标准头高测量线）
- 底部标注总身高（如"170cm"）

**5. 整体规范**
- 背景为纯白色（#FFFFFF），无多余杂物
- 各区之间有细分割线或适当留白
- 各区可用小号字体标注中文/英文标签（如"主视区 Front View"）
- 所有视角保持人物形象一致性（同一人物、同一套服饰）

## 风格预设库

### 国风写实风格（默认推荐）
关键词：超写实国风，真人写实风格，质感光照，自然光线，质感十足，8K高清纹理，布料褶皱自然，艺术写实风格，电影级光影

### 动漫二次元风格
关键词：anime style，cel-shading，动画赛璐璐风格，精致日系画风，清晰线稿，平涂上色，明亮色彩，二次元人设

### 现代写实风格
关键词：现代都市，摄影级写实质感，时尚大片风格，商业摄影灯光，高清皮肤纹理，真实布料质感，杂志风

### 科幻赛博风格
关键词：cyberpunk，赛博朋克，未来科技感，霓虹光效，金属质感，全息元素，机械义体，高科技面料

### 西式奇幻风格
关键词：fantasy art，魔幻风格，中世纪奇幻，精灵/骑士/法师风格，魔法光效，厚重油画质感，史诗感

## 提示词组合公式

标准提示词结构（按重要性排序）：

```
[布局指令] + [人物基础设定] + [面部与发型] + [服饰细节] + [气质表情] + [配饰道具] + [风格与质量] + [技术参数]
```

### 布局指令（必须放在最前）

```
Character design sheet, turnaround model sheet, white background, 
top section: three-view bust portraits (front view + side view + back view), 
left section: facial close-up + color palette with hex codes + detail callouts of accessories, 
right section: full body standing portrait with height measurement scale in centimeters,
professional character reference board, multiple views of the same character, consistent character design,
```

### 中文布局指令（用于中文模型）

```
人物角色设定板，三视图设定稿，纯白色背景，
上方：正面半身+侧面半身+背面半身三个视角水平排列，
左侧：面部大特写+配色色板附色值标注+发饰耳饰等局部细节放大图，
右侧：全身立绘配身高厘米刻度标尺，
专业原画设定稿，同一人物多角度展示，形象高度一致，
```

## 工作流

当用户请求生成角色板时，执行以下步骤：

1. **参数提取**：从用户描述中提取角色参数，填充模板变量
2. **补全询问**：对关键缺失信息（性别、风格、服饰）进行简短询问，非关键项使用合理默认值
3. **模板选择**：根据服饰/时代/风格自动选择最合适的模板，不确定时使用 `base.md`
4. **提示词生成**：将参数填入模板，生成完整的中英文双语提示词
5. **质量增强**：自动追加质量标签（masterpiece, best quality, 8K, ultra-detailed等）
6. **输出结果**：输出最终提示词，并调用图像生成工具生成图片；如无图像生成工具，直接输出提示词供用户使用
7. **迭代优化**：如用户对结果不满意，根据反馈调整参数重新生成

## 提示词优化技巧

1. **一致性控制**：在提示词中多次强调"same character"、"same outfit"、"consistent design"
2. **避免背景干扰**：明确"pure white background"、"no shadows on background"
3. **细节强化**：对关键特征重复描述（如"black long hair"在发型区和整体区各提一次）
4. **负面提示词**：建议搭配负面提示词使用：`different characters, multiple people, mutated hands, ugly, deformed, blurry, watermark, text, signature`
5. **尺寸建议**：推荐生成尺寸为竖版 3:4 或 2:3（如 1024x1536、864x1152），竖版更适合角色板布局

## 负面提示词模板

```
(worst quality, low quality:1.4), deformed, mutated, ugly, disfigured, blurry, 
multiple characters, different outfits, inconsistent design, extra limbs, 
bad anatomy, watermark, signature, text, logo, cropped, out of frame,
complex background, gradient background, shadows on background,
```

## 示例

参见 `examples/` 目录下的完整示例：
- `examples/example_ancient.md` - 国风汉服女子完整示例（即用户提供的参考案例）
- `examples/example_modern.md` - 现代都市男子示例
- `examples/example_anime.md` - 动漫少女示例

## 版本历史

- v1.0.0 - 初始版本，包含基础布局和5种风格预设
