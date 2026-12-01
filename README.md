# Three.js Scene Craft

一个制作风格化 Three.js 网页场景的中文 Agent Skill。三个案例分别回答三个制作问题：镜头怎样沿小径自然爬坡？点击海面怎样同时改变波纹和水下光影？怎样把分散的地标排进一张可折叠的旅行地图？

## 使用

将仓库内的 `skills/threejs-scene-craft` 文件夹复制到 Codex 的 `~/.codex/skills/` 目录，在新会话中用 `$threejs-scene-craft` 调用。例如：

> 用 $threejs-scene-craft 做一段海边小径漫游。开场让近处树枝遮住海面，转弯后才看见风筝。先给我转弯前后两个浏览器画面，看完再做完整路线。

## 技术指南

从[总 SKILL.md](skills/threejs-scene-craft/SKILL.md)进入。它说明如何把指针位置换算成相机坐标、让相机和模拟各自使用合适的时钟，以及怎样检查渲染目标的分辨率。根据要实现的效果继续读对应案例。

| 要实现的效果 | 技术路线 | 第一个可验证的结果 |
| --- | --- | --- |
| [沿路径漫游](skills/threejs-scene-craft/references/walkthrough.md) | 中心线与连续高度场 → 机位采样 → 实例植被与风场 | 跳到转弯前后，能看到同一主体按预期露出 |
| [可交互的浅海](skills/threejs-scene-craft/references/shallows.md) | 指针射线 → 双缓冲波动模拟 → 水下颜色与深度 → 折射合成 | 点击沙床上方，波高图和水面在同一位置响应 |
| [可折叠的旅行地图](skills/threejs-scene-craft/references/paper-map.md) | 城市投影 → 跨折页纹理 → 地标局部坐标 → 透明度拾取 | 折页时建筑底边贴纸，点击镂空处可选中后方地标 |

以下视频录自三个案例的浏览器页面。点击封面可打开 MP4。

## 沿风入海 · 28 秒

林间的小径一路通向海崖。先从树下穿过，再看见樱树旁的风筝，最后停在孩子与夕阳同框的位置。镜头速度逐渐减慢，停住后风筝仍在动。[镜头与地形的做法](skills/threejs-scene-craft/references/walkthrough.md)

[![沿风入海，从林间走向海边的风筝](media/wind.jpg)](https://raw.githubusercontent.com/snowpubby/threejs-scene-craft/main/media/wind.mp4)

[打开《沿风入海》视频](https://raw.githubusercontent.com/snowpubby/threejs-scene-craft/main/media/wind.mp4)

## 潮汐之境 · 12 秒

点击卡片放入海洋生物，再点水面造波。观察沙床上的亮纹和动物轮廓，两者会随头顶的波面变化。[浅水渲染与交互的做法](skills/threejs-scene-craft/references/shallows.md)

[![潮汐之境，浅水、海床和生物投放面板](media/tidal.jpg)](https://raw.githubusercontent.com/snowpubby/threejs-scene-craft/main/media/tidal.mp4)

[打开《潮汐之境》视频](https://raw.githubusercontent.com/snowpubby/threejs-scene-craft/main/media/tidal.mp4)

## 成都旅行地图 · 14 秒

展开折页，俯看城市，再沿路线靠近立起的地标。13 站共用一张印刷地图，外围景点适度压缩距离，腾出纸面空间给照片和站名。[纸艺地图的做法](skills/threejs-scene-craft/references/paper-map.md) · [画面素材署名](media/credits.md)

[![成都旅行地图，展开后的纸面全景](media/paper.jpg)](https://raw.githubusercontent.com/snowpubby/threejs-scene-craft/main/media/paper.mp4)

[打开《成都旅行地图》视频](https://raw.githubusercontent.com/snowpubby/threejs-scene-craft/main/media/paper.mp4)
