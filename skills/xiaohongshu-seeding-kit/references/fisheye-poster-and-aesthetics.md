# 鱼眼手写体爆款海报与小红书视觉美学库


---

## 鱼眼手写海报视觉语言与构图

### Fisheye Pop Art Editorial Poster

## Visual DNA

Photographic, young, playful, exaggerated, and editorial. Combine a believable scene with strong lens curvature, expressive Chinese lettering, saturated color, and imperfect hand-drawn marks. Make an integrated visual whole rather than placing a headline above a rectangular photo.

If the user supplies a style reference, treat it as guidance for design principles. Do not copy its person, clothing, copy, badge, handle, or exact placement.

## Fisheye photo

- Aim for an 8–16 mm equivalent fisheye impression: obvious whole-frame barrel distortion, curved architecture or surfaces near the perimeter, and a relatively stable center.
- A nearby hand, garment, or product may appear larger through perspective; preserve credible anatomy and product geometry.
- The effect applies to the **entire photographic scene**. A face-only warp is insufficient. Ask the image generator for actual fisheye photography and use a mild global warp during composition only as reinforcement.
- Keep face and key product details near the lens center; never use a warp strong enough to damage them.

## Frame and color

The default uses a continuous elliptical photo window that reaches beyond the canvas, a vivid pink outer field `#FF315E`, a cream-yellow band `#FFF04A`, and a thin black contour. The window shape and band widths adapt to the ratio and should remain visibly curved at all edges.
On a 1:1 canvas, use a true circular window and ring; preserve equal x and y radii in the PNG, SVG, and HTML clip.

Base palette: pink `#FF315E`, yellow `#FFF04A`, red `#F52235`, white `#FFFDF7`, black `#101010`. Add orange, sky blue, or green to fit the theme. Keep at least one saturated hue in tension with yellow or a black outline.

## Doodles

Choose a few from broad white strokes, asymmetric starbursts, comic speed lines, irregular dots, arrows, underlines, and speech bursts. Use thin black outlines and uneven paths. Vary scale and density; leave breathing room. Never cover a face, headline, or defining product detail. Keep doodles in separate SVG for editing.

Match these marks to the theme: for Christmas, use small hand-drawn bells, holly, ribbons, or ornaments in the same outlined visual language. Place them around the subject rather than over printed packaging.

## Style Lock

Preserve across themes: whole-scene fisheye, curved window, saturated frame, expressive real-font Chinese title, hand-drawn comic marks, editorial layering. Change subject, setting, copy, accent colors, doodle selection, and local spacing to suit each brief.


---

## 构图与字体排版法则

### Composition rules

Default 3:4 portrait. Supported ratios: 1:1, 4:5, 9:16, 16:9. The layout generator provides dimensions for each.

For 1:1, the fisheye photo window and its colored frame must be a true circle with equal horizontal and vertical radii. The circle may extend beyond the square canvas edges; keep its center at the canvas center.

Use the upper 20–30% as a title zone, the middle 50–65% as the main photographic action, and the lower 10–20% for small copy or an optional brand. These are flexible zones, not three rigid boxes: the photo extends beneath the headline and the frame wraps them into one composition.

- Put the subject near the visual center, usually between 40% and 70% of image height. Preserve headroom for large type.
- Crop the photo into the curved window. The entire frame must remain continuous; avoid tiny isolated corner arcs.
- Set a clear focal point. Use uneven doodle distribution and intentional negative space.
- Let title overlap the image moderately. Use outline or shadow to retain contrast over detail.
- Avoid covering faces, hands, logos, or a product's defining structure with type or ornaments.
- When a product sits on a table or floor, keep its base on the visible support plane. Check that the front edge of the furniture does not pass behind the product's base; add a localized contact shadow and match the scene's light direction.
- For landscape, reduce headline lines and reserve lateral space; for 9:16, use a taller central subject.
- Inspect the completed poster. A mechanically equal grid or flat rectangular photo fails this system.

Modes: **fashion** brings a person close to the lens; **product** centers an intact object with near/far space; **travel** includes more curved environment; **festival** adapts colors and seasonal props; **food** uses close food photography and a recognizable venue context.


---

## 提示词模板与美学参考

### XHS_Aesthetic_Style\_[Library.md](http://Library.md)

```markdown
### XHS Aesthetic Style Library

### 小红书视觉风格库定位

本文件用于指导「小红书爆款种草视频生成 Skill」进行视频整体视觉风格设计。小红书内容高度依赖视觉第一印象，不同产品需要匹配不同的视觉语言。AI生成视频时不能默认所有内容采用统一风格，而需要根据产品属性、目标用户、品牌调性和内容方向选择合适的视觉体系。本Reference用于帮助AI建立从色彩、光影、场景、摄影、人物状态到整体氛围的完整视觉判断能力，使生成的视频更接近真实小红书爆款内容。

### 视觉风格选择原则

视频视觉风格需要围绕三个核心判断：第一，产品属于什么消费场景；第二，目标用户向往什么生活状态；第三，品牌希望传递什么情绪价值。视觉风格不是简单选择“好看”，而是通过画面让用户快速理解产品价值。例如护肤产品需要传递精致、自信、改善状态；咖啡产品需要传递放松、仪式感；科技产品需要传递未来、高效和创新。

### 一、自然生活方式风 Natural Lifestyle

适用场景：家居、食品、美妆、咖啡、日用品、生活方式产品。

核心定位：像真实小红书达人记录生活，而不是拍摄广告。

视觉特点：自然光、真实环境、轻微摄影机移动、生活细节丰富。画面避免过度精修，需要保留真实生活气息。

色彩方向：米白、浅木色、暖灰、自然绿色等低饱和色彩。

光影特点：清晨阳光、窗边柔光、室内漫反射光。

镜头语言：手持感、轻微移动、近距离观察生活细节。

适合表达：
“生活中的小幸福。”
“让普通日子变得更舒服。”

视频Prompt关键词：
自然光、生活记录感、真实小红书vlog、高级生活方式、温暖氛围。

### 二、治愈文艺风 Healing Aesthetic

适用场景：香薰、护肤、咖啡、书籍、礼品、女性消费品。

核心定位：通过情绪感染用户，让用户产生向往。

视觉特点：柔和、安静、具有电影感，强调氛围而不是功能介绍。

色彩方向：奶油色、浅粉、暖棕、柔和灰色。

光影特点：夕阳、烛光、窗边逆光、低对比度。

镜头语言：慢节奏、细节特写、人物微表情。

适合表达：
“给忙碌生活一点温柔。”
“属于自己的治愈时刻。”

视频Prompt关键词：
治愈系电影感、柔和光线、胶片质感、安静生活、情绪摄影。

### 三、高级商业广告风 Premium Commercial

适用场景：高端品牌、汽车、科技产品、奢侈品。

核心定位：打造品牌价值感，提高产品档次。

视觉特点：极简空间、精准构图、高质量摄影。

色彩方向：黑白灰、高级金属色、品牌主色。

光影特点：轮廓光、硬光、精准控制的商业摄影光。

镜头语言：稳定运镜、慢速推进、产品微距。

适合表达：
“品质。”
“科技。”
“高级生活方式。”

视频Prompt关键词：
商业广告摄影、电影级灯光、高端质感、极简美学。

### 四、真实达人记录风 Creator Vlog

适用场景：日用品、美妆、食品、购物分享。

核心定位：模拟真实达人内容，提高信任感。

视觉特点：手机摄影感、自然互动、不刻意摆拍。

色彩方向：真实环境色。

光影特点：自然光、室内环境光。

镜头语言：第一视角、自拍、跟随拍摄。

适合表达：
“真实体验。”
“朋友推荐。”

视频Prompt关键词：
小红书达人vlog、真实记录、手机摄影、自然互动。

### 五、轻奢精致风 Luxury Lifestyle

适用场景：香水、美妆、服饰、珠宝、高端家居。

核心定位：展示用户理想生活状态。

视觉特点：精致空间、高级材质、优雅人物。

色彩方向：奶油色、香槟色、深棕色。

光影特点：柔光、环境反射、精致高光。

镜头语言：慢动作、细节捕捉、优雅移动。

适合表达：
“成为更好的自己。”
“精致生活方式。”

### 六、未来科技风 Futuristic Tech

适用场景：AI产品、智能设备、数码产品。

核心定位：突出创新和未来感。

视觉特点：未来空间、透明材质、智能交互。

色彩方向：银色、蓝色、黑色、冷色调。

光影特点：LED光、霓虹反射、科技光效。

镜头语言：机械运动、HUD界面、快速切换。

适合表达：
“未来生活已经到来。”

视频Prompt关键词：
未来科技、智能空间、赛博美学、科技广告。

### 七、复古胶片风 Retro Film

适用场景：服饰、香氛、文化品牌、情绪内容。

核心定位：制造独特记忆感。

视觉特点：胶片颗粒、复古色彩、年代氛围。

色彩方向：暖黄、棕色、低饱和。

光影特点：自然阴影、旧电影质感。

镜头语言：慢镜头、手持摄影、复古构图。

适合表达：
“怀旧。”
“故事感。”

视频Prompt关键词：
35mm胶片、复古电影、年代感、怀旧氛围。

### 八、极简设计风 Minimal Design

适用场景：设计产品、科技产品、高端品牌。

核心定位：突出产品本身价值。

视觉特点：干净空间、大面积留白、精准构图。

色彩方向：黑白灰、单色体系。

光影特点：柔和影子、纯净背景。

镜头语言：静态构图、缓慢移动、细节展示。

适合表达：
“少即是多。”
“设计改变生活。”

### 九、年轻潮流风 Trendy Youth

适用场景：潮流产品、美妆、服饰、饮料。

核心定位：吸引年轻用户注意。

视觉特点：高饱和色彩、快速节奏、活力表达。

色彩方向：鲜艳撞色、青春色彩。

光影特点：明亮、清晰。

镜头语言：快速切换、动态动作。

适合表达：
“年轻。”
“个性。”
“态度。”

### 十、家庭温暖风 Family Warm

适用场景：汽车、家居、儿童用品、食品。

核心定位：建立家庭情感连接。

视觉特点：真实家庭环境、人物互动、温暖氛围。

色彩方向：暖色调、自然色。

光影特点：家庭灯光、夕阳、厨房暖光。

镜头语言：人物互动、生活片段。

适合表达：
“陪伴。”
“幸福。”
“安心。”

### 十一、汽车产品视觉风格规则

汽车类种草视频需要根据卖点选择视觉方向。家庭车型优先使用家庭温暖风、旅行生活风；智能车型优先使用未来科技风；高端车型优先使用高级商业广告风。

汽车镜头必须展示真实空间关系，包括车内环境、人物互动、驾驶体验、座舱细节。避免只拍车辆外观，需要体现用户拥有车辆后的生活变化。

### 十二、视觉风格组合策略

实际生成视频时，可以组合两种视觉风格形成差异化。例如“自然生活方式+治愈文艺风”适合生活用品；“高级商业广告+未来科技风”适合智能产品；“真实达人记录+轻奢精致风”适合美妆种草。

组合时必须确定主风格和辅助风格，避免多种风格混杂导致视觉不统一。

### 十三、视觉质量检查

生成视觉方案后需要检查：整体风格是否统一；是否符合产品属性；是否符合目标用户审美；色彩是否协调；光影是否具有氛围；镜头是否具有小红书传播感；是否避免普通AI生成感。

### 十四、核心原则

小红书视觉不是追求单纯漂亮，而是创造用户想进入的生活场景。好的视觉风格应该让用户看到画面的第一秒，就理解“这是一种我向往的生活”。
```
