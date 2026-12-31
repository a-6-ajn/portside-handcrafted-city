# 资产来源与许可说明

本项目为原创虚构城市“港城 Portside”，未使用 Rockstar Games / GTA 的任何地图、纹理、模型、音乐或商标素材。

## 本项目原创生成

- 手写城市节点、道路、车道组与转向拓扑：`src/game/data/cityPlan.ts`、`src/game/data/trafficPlan.ts`。
- 路面、标线、建筑外立面窗格与亮灯贴图、沥青、铺装、草地、霓虹招牌、路牌：运行时通过 HTML Canvas 确定性生成（固定种子 PRNG）。
- 海港货轮、帆船、客机、摩天轮、礼堂柱廊、街灯、树木与交通系统：本项目代码建模与实例化渲染。
- Blender 地标源脚本：`scripts/generate_landmarks.py`（原创建模脚本），生成以下 5 个 GLB：
  - `crown_tower.glb`：皇冠金融中心塔楼
  - `clock_tower.glb`：自由港钟楼与市政厅
  - `arena.glb`：都会竞技馆
  - `airport_terminal.glb`：国际机场航站楼、登机桥与塔台
  - `gantry_crane.glb`：集装箱桥吊
- 音效：Web Audio 实时振荡器与滤波噪声合成（发动机、胎响、喇叭、碰撞、警笛、提示音），无外部音频采样文件。

## 平台 3D 资产库车辆（仅随网页预览项目本地打包）

| 资产 ID | 名称 | 用途 | 存放路径 |
|---|---|---|---|
| `05-V1-0005` | Blue low-poly Skyline-style sports coupe | 玩家默认海湾蓝 GT 轿跑（模板克隆并按材质合批） | `public/assets/cars/sport/` |
| `05-V1-0001` | Low-poly blue sedan | 玩家备选四门轿车 | `public/assets/cars/sedan/` |
| `05-V1-0008` | Police sedan / 警车 | 玩家警车与追尾状态 | `public/assets/cars/police/` |

说明：
- 每个资产目录内保留了资产自带的 `README.md`、`orientation.json`、`receipt.json` 与 `THREE-LICENSE.txt`（Three.js MIT 许可证文本）。
- 按车辆库接口 `createAsset(THREE, { states: 'lazy', sharedResources: true })` 加载并做轴向转换；发现模型朝向后用外层 Group 旋转，不修改资产内部 loader 变换。
- 向外部 GitHub 仓库推送源码时**不包含**上述第三方二进制压缩包与纹理；缺失时 `src/game/vehicles.ts` 自动使用代码内置车辆网格。

## 开源依赖

- `three`（MIT）及官方示例模块 `GLTFLoader`、`BufferGeometryUtils`、`RoomEnvironment`。
- `react` / `react-dom`（MIT）、`react-router`（MIT）、`vite`（MIT）、`typescript`（Apache-2.0）、`lucide-react`（ISC）。
