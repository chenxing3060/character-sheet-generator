# 示例：国风汉服女子（参考案例）

基于用户提供的参考图片和提示词生成的完整示例。

## 输入参数

```yaml
gender: 女性
age: 20岁
face_shape: 瓜子脸
expression: 微笑型
eyebrow_type: 柳叶眉
eye_type: 杏仁眼
eye_temperament: 眼神傲慢轻蔑
hair_style: 黑长发束起
hair_accessories: 佩戴汉服头饰（粉花金簪步摇）
height: 170cm
temperament: 气质霸道迂腐，威压感强烈
outfit_description: 粉底黑纹长襦裙配精美花饰刺绣，宽袖流仙裙，丝绸面料，黑色腰封配粉玉流苏
outfit_colors: 粉色+黑色+金色（#F5D0C5浅粉、#1A1A1A玄黑、#D4AF37金色）
key_accessories: 玉簪花发饰、珍珠耳坠、粉玉腰佩流苏、刺绣牡丹纹样
style_keywords: 【真人写实】超写实国风，写实风格，质感光照，自然光线，质感十足，8K高清纹理，布料褶皱自然，艺术写实风格，营造出震撼的视觉效果
```

## 生成的完整中文提示词

```
人物角色设定板，三视图设定稿，纯白色背景，
上方：正面半身+侧面半身+背面半身三个视角水平排列，
左侧：面部大特写+配色色板附色值标注+发饰耳饰等局部细节放大图，
右侧：全身立绘配身高170cm厘米刻度标尺，
专业原画设定稿，同一人物多角度展示，形象高度一致，

【真人写实】超写实国风，现代风格，写实风格，质感光照，自然光线，质感十足，8K高清纹理，
布料褶皱自然，艺术写实风格，营造出震撼的视觉效果，电影级光影，

女性，外表20岁，黑长发束起，佩戴汉服头饰（粉花金簪步摇），
瓜子脸带微笑型，柳叶眉杏仁眼，眼神傲慢轻蔑，
身高170cm，气质霸道迂腐，威压感强烈，
粉底黑纹长襦裙配精美花饰刺绣，宽袖流仙裙，丝绸面料，黑色腰封配粉玉流苏，
主要配色：粉色+黑色+金色（#F5D0C5浅粉、#1A1A1A玄黑、#D4AF37金色），
关键配饰：玉簪花发饰、珍珠耳坠、粉玉腰佩流苏、刺绣牡丹纹样，

刺绣纹样精致，丝绸质感，古风妆造，传统中式美学，
最高品质，细节丰富，masterpiece，best quality，8K，ultra-detailed，
character turnaround sheet, multiple views, same character, consistent design,
hanfu, chinese ancient clothing, oriental beauty
```

## 负面提示词

```
(worst quality, low quality:1.4), deformed, mutated, ugly, disfigured, blurry,
multiple characters, different outfits, inconsistent design, extra limbs,
bad anatomy, bad hands, watermark, signature, text, logo,
modern clothing, western clothing, casual wear, complex background, shadows on background
```

## 推荐参数

- 推荐尺寸：864x1152（竖版3:4）或 1024x1536（竖版2:3）
- 推荐模型：即梦AI、Midjourney v6、Seedream
- 生成次数：建议生成2-4张挑选最佳效果
