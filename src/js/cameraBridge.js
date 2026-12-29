/**
 * CameraBridge — V2 预留：Insta360 Ace Pro 直连控制扩展抽象层
 *
 * 当前状态（V1）：
 * - 影石官方 Camera SDK 需企业资质审批；非官方 Wi-Fi TCP 6666 + Protobuf 协议
 *   未完整开放 Ace Pro 复合模式（PureVideo / Active HDR / 清晰变焦 / 滤镜），
 *   且 PWA 浏览器沙箱无法建立裸 TCP Socket 连接。
 * - 因此 V1 默认返回 'manual-guide' 模式，使用高可靠的真机四向手势向导。
 *
 * 未来升级路径（V2）：
 * - 当通过 Capacitor 打包原生 Android APK 并集成官方 Android SDK 或原生 TCP Socket 插件时，
 *   可在此处注入原生 bridge 实例，实现连接相机 Wi-Fi（192.168.42.1:6666）与一键下发预设。
 */

export const cameraBridge = {
  mode: 'manual-guide',
  connected: false,
  targetHost: '192.168.42.1',
  targetPort: 6666,

  isDirectControlSupported() {
    return Boolean(window.Capacitor && window.Capacitor.Plugins && window.Capacitor.Plugins.Insta360Bridge);
  },

  getCapabilitySummary() {
    if (this.isDirectControlSupported()) {
      return {
        supported: true,
        title: '原生直连模块已就绪（实验性）',
        detail: '检测到原生插件，可尝试连接 Ace Pro Wi-Fi 热点下发基础拍摄参数。',
      };
    }
    return {
      supported: false,
      title: '当前为真机手势引导模式（离线最稳）',
      detail: '由于影石官方 SDK 限制及浏览器安全沙箱限制，V1 提供 100% 匹配一代 Ace Pro 真机菜单的四向滑动操作清单，无需连相机 Wi-Fi、不断网、更省电。',
    };
  },

  async applyScenePreset(scene) {
    if (!this.isDirectControlSupported()) {
      return {
        ok: false,
        reason: 'UNSUPPORTED_IN_WEB_SANDBOX',
        message: '请按下方“真机 4 步手势清单”在 Ace Pro 屏幕上滑动设置（约 15 秒完成）。',
      };
    }
    return window.Capacitor.Plugins.Insta360Bridge.applyPreset({
      sceneId: scene.id,
      quickParams: scene.quickParams,
      advancedParams: scene.advancedParams,
    });
  },
};
