---
name: threejs-layered-diorama
description: 使用 Three.js 将平面素材与薄体几何装配为 2.5D 分层视频，用于立体绘本、产品剖面、舞台布景或折页展示。实现图层支点、遮挡、视差、部件展开与镜头调度。
---

# 分层立体场景与展演

## 把一个新主题转成装配表

按镜头里需要互相遮挡或独立运动的对象拆层。做剧院布景可分为台口、侧幕、演员、远景，做相机剖面可分为外壳、镜组、光圈和传感器。为每层保存 ID、父节点、可见图、物理宽高、局部深度、归一化支点和运动区间。为原先被遮住的背景补足图像边缘；从镜头运动最远的位置倒推需要补出的宽度。图像平面最适合受限观察角，必须绕到背后看的部件使用薄体或完整网格。

## 把图像真正安装到支点上

设平面在局部 XY，Z 表示层间深度。素材左上为 (0,0)，底边中点为 (0.5,1)。先把图片缩放到统一的物理尺寸，再把平面挂在 Group 下。旋转或缩放 Group 时锚点原地不动。将同目录 [core.mjs](core.mjs) 复制到工程，再用以下方式装一扇门或一页布景。

```js
import * as THREE from 'three';
import { mountLayer } from './core.mjs';
function addDoor(parent, texture) {
  const width = 1.2, height = 2.4;
  texture.colorSpace = THREE.SRGBColorSpace;
  const plane = new THREE.Mesh(new THREE.PlaneGeometry(width, height),
    new THREE.MeshStandardMaterial({ map: texture, alphaTest: 0.45, side: THREE.DoubleSide }));
  return mountLayer(THREE, parent, plane, {
    width, height, anchor: [0, 0.5], position: [-1, 1.2, 0.2]
  });
}
// 用 door.rotation.y 驱动侧铰链；底部立起的纸片改用底边锚点与 X 轴。
```

用物理深度解决近、远层次；薄片距离太小时先调 camera.near/far 和层间距，避免共面闪烁。硬边裁片用 alphaTest，薄纱等半透明面单独管理绘制顺序和 depthWrite。需要接触阴影时，用侧上方光源或贴近底座的软遮罩建立接地感。

## 选运动方式并拍摄

- **视差型。** 固定层位置，给透视相机一个横向小位移。近层在画面中经过得更快。用起点、中点、终点检查露底与图层相交。正交相机平移不会自然产生这种远近视差，使用正交投影时应显式设计各层偏移。
- **铰链型。** 父层先定位，再按局部支点旋转子层。多块刚性面板相连时，下一个面板沿上一块的局部边缘挂接，验证半开时折线连续。对每个部件用 clamp((t−start)/duration,0,1) 求局部进度并缓动。
- **分解展示型。** 为部件保存装配位置、分解方向和行程，用 position = rest + direction × distance × progress。按观察方向错开相邻层的停靠点，让观众在停止帧辨认各部件。回装直接反向采样同一进度函数。
- **需要交互时。** 用相同的节点承载显示与拾取。裁片的矩形包围面先作射线初筛，再以命中 UV 采样 alpha，继续检查透明像素后方的对象。导出影片时用时间线选择部件，无需显示交互按钮。

检查起始帧是否能读懂整体、运动中支点是否漂移、展开后每一层是否都有独立轮廓，再按[公共导出流程](../threejs-scene-craft/SKILL.md)出片。
