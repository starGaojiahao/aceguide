# AceGuide · 影石 Insta360 Ace Pro（一代）旅拍参数与取景助手

> 专为**摄影小白**打造的 **Insta360 Ace Pro（一代）** 离线旅游拍摄助手 App，内置 **50 个全覆盖旅游场景**、真机四向滑动调参勾选清单、交互式构图辅助线取景器与 3 步拍照问诊。

---

## 核心特性

1. **严格兼容一代 Insta360 Ace Pro 硬件边界**
   - 内置自动化约束校验引擎（`data/camera_constraints.json` + `scripts/validate_data.py`），确保 50 个场景全部遵守一代 Ace Pro 真实规则：
     - Active HDR 仅在普通录像 ≤ 4K 30fps 时生效（避免推荐 4K 60fps + Active HDR 的矛盾参数）
     - 纯净夜景（PureVideo）最高 4K 30fps
     - 自由比例录像（FreeFrame）锁定 4:3 画幅，最高 4K 60fps
     - 所有 FOV、防抖、锐度、曝光预设、音频均严格对齐真机中文菜单
2. **50 个全覆盖旅游场景（9 大类 × 4 种拍摄形态）**
   - 自然山海（9）、季节天气（5）、城市人文（7）、人像 Vlog（8）、玩水冰雪（5）、户外运动（5）、美食萌宠（4）、交通旅途（3）、演出延时（4）。
   - 支持**小白口语模糊搜索**（例如搜“天黑拍不清”“逆光脸黑”“发抖音竖屏”“海里拍鱼”“拍楼歪了”都能秒中！）。
3. **3 步小白“拍照问诊”**
   - 按 `拍什么形式 → 现场光线 → 主角是什么 + 痛点勾选` 点选 3 下，即时给出 Top 3 场景方案与动态微调提示。
4. **仿真参数卡 + 真机四向滑动步进清单**
   - 一键切换**小白极简模式**（只看核心 5 项）与**进阶全参数模式**（含 EV / ISO 上限 / 快门 / 白平衡 / 曝光预设及大白话原理）。
   - 把参数翻译成真机物理触控步骤（顶滑 / 底滑 / 右滑 / 切视角 / 双击 2x），点一项勾一项，15 秒完成真机配置。
5. **可视化构图取景器 + 定制 SVG 机位运镜图解**
   - 50 张本地离线高清实拍参考图（采集自 Wikimedia Commons 开放许可摄影作品，署名见 `assets/images/credits.json`）。
   - 实时叠加切换 7 种构图辅助线：`原图 / 三分线 / 中心对称 / 引导线 / 对角线 / 前景框 / 9:16 竖屏安全框`。
   - 配套定制 SVG 机位姿势示意图、3 步运镜动作拆解与新手踩雷警告。
6. **100% 离线可用（山区/海岛/飞行模式秒开）**
   - 完整 PWA Service Worker 预缓存全部界面代码、50 场景数据与全部 50 张本地参考图；收藏夹、机身预设规划（1–4 号槽位）与实拍笔记全存本机不丢失。

---

## 如何安装到你的安卓手机上？

提供 **3 种零门槛方式**，按需选择：

### 方式一：最快体验 — 电脑与安卓手机连同一个 Wi-Fi 预览
1. 在电脑打开终端（PowerShell）进入本目录，运行：
   ```powershell
   & "C:\cygwin64\bin\python3.9.exe" scripts/serve.py 8080
   ```
   （如已安装标准 Python，直接运行 `python scripts/serve.py 8080`）
2. 终端会打印局域网地址，例如 `http://192.168.1.10:8080/`。
3. 安卓手机浏览器打开该地址即可完整体验（注：局域网 HTTP 无法触发 PWA 桌面离线安装，若要离线安装到桌面请用方式二或方式三）。

### 方式二（强烈推荐）：免费部署到 GitHub Pages，安卓 Chrome 一键装成离线桌面 App
1. 在 GitHub 新建一个仓库（例如 `aceguide`），把本项目代码推送到 `main` 分支：
   ```bash
   git init
   git add .
   git commit -m "Initial AceGuide 50 scenes"
   git branch -M main
   git remote add origin https://github.com/<你的用户名>/aceguide.git
   git push -u origin main
   ```
2. 在 GitHub 仓库打开 `Settings → Pages → Source`，选择 **`GitHub Actions`**。
3. 等待 1 分钟，内置工作流 `.github/workflows/deploy-pages.yml` 会自动发布你的专属 HTTPS 网址（`https://<你的用户名>.github.io/aceguide/`）。
4. 用**安卓手机 Chrome / Edge 浏览器**打开该网址，点击页面顶部的黄色 **「安装 App」** 按钮（或浏览器菜单 →「添加到主屏幕 / 安装应用」）。
5. 安装完成后桌面会出现 **AceGuide 图标**，打开一次等待 3 秒后台自动缓存完 50 张图片，以后**彻底关网/开飞行模式也能 100% 使用**！

### 方式三：获取原生 Android `.apk` 安装包（无需在本地装 Android Studio！）
本项目已内置 Capacitor 配置（`capacitor.config.json`、`package.json`）与云端打包流水线（`.github/workflows/build-apk.yml`）：
1. 按方式二将代码推送到 GitHub 后，点击仓库顶部的 **`Actions`** 选项卡。
2. 选择工作流 **`Build Android APK (AceGuide)`**（每次推送自动触发，也可点 `Run workflow` 手动运行）。
3. 等待约 3~5 分钟构建完成后，在页面底部的 **`Artifacts`** 区域下载 **`AceGuide-Android-APK`**，解压得到 `app-debug.apk`。
4. 传到安卓手机直接点击安装即可（完全离线原生 App 壳，内置全部 50 个场景与高清图）！

---

## 关于“能否像官方影石 App 一样直连改相机参数”的说明

- 影石官方 Camera SDK 需企业资质审核且受授权限制；开源逆向 Wi-Fi TCP（`192.168.42.1:6666`）协议未完整覆盖一代 Ace Pro 的 PureVideo、Active HDR、滤镜、清晰变焦等复合模式，且 PWA 浏览器沙箱无法建立裸 TCP 连接。
- 因此 V1 采用**最稳妥、不耗相机电、不断手机网的真机四向手势向导 + 机身 Custom Presets 预设规划**。
- 代码中已预留 `src/js/cameraBridge.js` 扩展接口，后续如在原生 Android APK 中接入官方 SDK 或自定义原生插件，可平滑升级支持直连下发。

---

## 开发者常用校验与维护命令

```powershell
# 1. 校验 50 个场景是否 100% 符合一代 Ace Pro 硬件参数约束 & 检查全部本地图片完整性
& "C:\cygwin64\bin\python3.9.exe" scripts/validate_data.py

# 2. 重新组装 data/scenes.json（修改 scripts/scenes_part*.py 后运行）
& "C:\cygwin64\bin\python3.9.exe" scripts/build_scenes_data.py

# 3. 批量裁剪优化所有场景参考图为 800x450 16:9 轻量 JPEG
& "C:\cygwin64\bin\python3.9.exe" scripts/optimize_images.py

# 4. 重新生成完整离线缓存 Service Worker（sw.js）
& "C:\cygwin64\bin\python3.9.exe" scripts/generate_sw.py

# 5. 打包纯静态发布目录 www/（供 Capacitor / 静态托管使用）
& "C:\cygwin64\bin\python3.9.exe" scripts/prepare_www.py
```

---

## 图片开源许可声明

本项目 `assets/images/scenes/` 中的 50 张实拍构图参考图均采集自 [Wikimedia Commons](https://commons.wikimedia.org/) 公开免费许可（CC0 / Public Domain / CC-BY / CC-BY-SA），每张图片的作者、源链接与许可协议完整记录于 [assets/images/credits.json](assets/images/credits.json)，并在 App 对应场景详情页展示署名。
