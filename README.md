# Three.js Scene Craft

面向原创 3D 视频的中文 Agent Skill 库。给 AI 一个新题材，它可以依据画面的主要动作选择技术路线，编排镜头并用 Three.js 绘制成片。库内有一个总入口、三种制作技能，以及共用的逐帧 MP4 导出工具。

## 三种制作类型

| 类型 | 可复用的技术 | 可以拍的新题材 |
| --- | --- | --- |
| [三维镜头漫游](skills/threejs-camera-journey/SKILL.md) | 弧长采样、独立注视轨迹、遮挡揭示、焦距与停镜 | 穿过织机线轴看见织面，沿钟表齿轮进入擒纵机构 |
| [动态模拟与交互演示](skills/threejs-dynamic-simulation/SKILL.md) | 状态表示、局部扰动、固定步长、事件回放、状态可视化 | 空气穿过滤网、金属板上的热量传播 |
| [分层立体场景](skills/threejs-layered-diorama/SKILL.md) | 素材拆层、父子节点、局部支点、视差与展开 | 剧院换景、相机镜组分解、立体绘本 |

## 安装与调用

把本仓库 `skills/` 下的四个目录并排复制到 Codex 的 `~/.codex/skills/`。旧版用户一并更新同名的总入口目录。打开新会话，用 `$threejs-scene-craft` 描述新选题；知道类型时，也可以直接点名相应技能。每种技能随附可导入制作工程的 JavaScript 模块。[总入口与导出说明](skills/threejs-scene-craft/SKILL.md)

> 用 $threejs-scene-craft 做一段 8 秒的相机镜头剖面视频。先看到完整镜筒，再让各组镜片沿光轴依次分开，最后从侧面停住，让我看清每组镜片的厚度。横屏，导出 MP4。

## 成品案例

下列作品分别展示三种方法的一次应用。点击封面打开视频，案例笔记记录该作品使用的参数和美术处理。

### 沿风入海 · 28 秒

林间的小径一路通向海崖。先从树下穿过，再看见樱树旁的风筝，最后停在孩子与夕阳同框的位置。镜头速度逐渐减慢，停住后风筝仍在动。[镜头与地形的做法](examples/walkthrough.md)

[![沿风入海，从林间走向海边的风筝](media/wind.jpg)](https://raw.githubusercontent.com/snowpubby/threejs-scene-craft/main/media/wind.mp4)

[打开《沿风入海》视频](https://raw.githubusercontent.com/snowpubby/threejs-scene-craft/main/media/wind.mp4)

### 潮汐之境 · 12 秒

点击卡片放入海洋生物，再点水面造波。观察沙床上的亮纹和动物轮廓，两者会随头顶的波面变化。[浅水渲染与交互的做法](examples/shallows.md)

[![潮汐之境，浅水、海床和生物投放面板](media/tidal.jpg)](https://raw.githubusercontent.com/snowpubby/threejs-scene-craft/main/media/tidal.mp4)

[打开《潮汐之境》视频](https://raw.githubusercontent.com/snowpubby/threejs-scene-craft/main/media/tidal.mp4)

### 成都旅行地图 · 14 秒

展开折页，俯看城市，再沿路线靠近立起的地标。13 站共用一张印刷地图，外围景点适度压缩距离，腾出纸面空间给照片和站名。[纸艺地图的做法](examples/paper-map.md) · [画面素材署名](media/credits.md)

[![成都旅行地图，展开后的纸面全景](media/paper.jpg)](https://raw.githubusercontent.com/snowpubby/threejs-scene-craft/main/media/paper.mp4)

[打开《成都旅行地图》视频](https://raw.githubusercontent.com/snowpubby/threejs-scene-craft/main/media/paper.mp4)
