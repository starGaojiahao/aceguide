# -*- coding: utf-8 -*-
"""50 个 Ace Pro（一代）旅游场景数据 — 第三部分（场景 35–50）"""

SCENES_PART_3 = [
    {
        "id": "cycling-motorcycle-pov",
        "title": "骑行/电瓶车/摩旅第一视角",
        "subtitle": "风噪过滤干净，手把公路速度感拉满不糊屏",
        "mediaType": "video",
        "category": "户外运动",
        "lighting": "晴天强光",
        "difficulty": "入门",
        "aliases": ["骑行", "自行车", "摩托车", "摩旅", "电瓶车", "大理环海骑行", "电动车", "第一视角", "pov"],
        "quickParams": {
            "mode": "普通录像",
            "resolution": "4K",
            "fps": 60,
            "aspectRatio": "16:9",
            "fov": "运动广角 (ActionView)",
            "stabilization": "高"
        },
        "advancedParams": {
            "exposureMode": "自动 (Auto)",
            "ev": "-0.3",
            "isoMax": "自动",
            "shutter": "自动",
            "whiteBalance": "自动",
            "colorProfile": "标准",
            "filter": "无",
            "sharpness": "中",
            "audio": "降风噪",
            "exposurePreset": "抖动模糊改善",
            "activeHdr": False,
            "facePriority": False,
            "underwaterMode": False,
            "clarityZoom": "无需开启",
            "extraSwitch": "必开【抖动模糊改善】+【降风噪】；若骑车进出隧道/天黑请改切 4K30"
        },
        "paramReasons": [
            "【运动广角 (ActionView)】把车把、双手和延伸公路全部纳入画面，自带沉浸式电影加速感",
            "公路碎石颠簸加上高速风压，必须用【4K 60fps + 高防抖 + 抖动模糊改善】才能稳如滑轨且画面边缘不发虚",
            "【降风噪】强力过滤 30km/h 以上的呼啸风声"
        ],
        "menuSteps": [
            {"gesture": "hardware", "label": "固定支架", "action": "优先装在胸带/头盔下巴或挂脖支架（比直接硬装车把减震好得多！）"},
            {"gesture": "mode", "label": "左右滑动切换模式", "action": "切至【普通录像】"},
            {"gesture": "swipe_up", "label": "底部上滑（拍摄规格）", "action": "选 4K / 60fps、16:9，防抖选【高】"},
            {"gesture": "corner_fov", "label": "点击右下角视角图标", "action": "选【运动广角 (ActionView)】"},
            {"gesture": "swipe_left", "label": "右侧左滑（拍摄参数）", "action": "曝光预设选【抖动模糊改善】，EV -0.3；顶滑音频切【降风噪】"}
        ],
        "pitfalls": [
            "千万别把相机装得太低只拍到地面柏油路！跨上车摆出骑行俯身姿势后再用翻转屏或手机确认镜头水平看向前方远景",
            "夜晚骑行绝对不要开【抖动模糊改善】和 4K60，否则画面黑糊糊一片，夜骑请切【纯净夜景 4K30】"
        ],
        "framing": {
            "overlayDefault": "leading",
            "compositionTitle": "下方 1/5 露车把仪表 + 前方弯道视觉牵引",
            "tips": [
                "最经典的骑行第一视角构图：屏幕最下方露出车把和双手（约占 15~20%），上面 80% 留给沿途海岸线、林荫道和蓝天",
                "环洱海或沿海公路骑行时，也可以用大力夹装车尾朝后拍自己和朋友追风的画面"
            ],
            "positionType": "chest_pov",
            "positionDesc": "挂脖/胸带或头盔下巴机位（人体本身是最好的减震云台！）",
            "movementSteps": [
                "跨上车保持正常骑行弯腰姿态，微调俯仰角让车把刚好露在画面底边",
                "按下顶部快门键开始录制，骑行中专注安全看路，切忌低头操作屏幕",
                "遇到海湾弯道或林荫隧道时顺畅压弯通过，第一视角沉浸感满分"
            ],
            "gear": ["磁吸挂脖/胸带/头盔下巴支架", "防风棉贴（高速摩旅强烈建议）"],
            "postTip": "连接影石 App 可叠加上手机/手表的 GPS 速度仪表盘贴纸，骑行大片瞬间专业感爆棚！"
        },
        "image": {
            "localPath": "assets/images/scenes/cycling-motorcycle-pov.jpg",
            "alt": "沿海公路骑行第一视角车把与风光参考构图",
            "searchQuery": "cycling scenic coastal road bicycle pov sunlight",
            "fallbackQuery": "bicycle riding mountain road sunny"
        }
    },
    {
        "id": "hiking-mountain-trail",
        "title": "徒步爬山与山脊穿越",
        "subtitle": "解放双手稳录每一步，翻越山顶的震撼开阔感",
        "mediaType": "video",
        "category": "户外运动",
        "lighting": "晴天强光",
        "difficulty": "入门",
        "aliases": ["爬山", "徒步", "登山", "山脊", "户外徒步", "武功山", "泰山", "黄山", "登山杖"],
        "quickParams": {
            "mode": "普通录像",
            "resolution": "4K",
            "fps": 30,
            "aspectRatio": "16:9",
            "fov": "自然广角",
            "stabilization": "高"
        },
        "advancedParams": {
            "exposureMode": "自动 (Auto)",
            "ev": "-0.3",
            "isoMax": "自动",
            "shutter": "自动",
            "whiteBalance": "自动",
            "colorProfile": "标准",
            "filter": "无",
            "sharpness": "低",
            "audio": "降风噪",
            "exposurePreset": "无（默认）",
            "activeHdr": True,
            "facePriority": False,
            "underwaterMode": False,
            "clarityZoom": "拍远处山脊队友剪影可双击 2x",
            "extraSwitch": "推荐夹在背包肩带快拆夹上，按一下拍 10 秒再熄屏最省电！"
        },
        "paramReasons": [
            "徒步往往耗时半天以上，4K 30fps 比 60fps 省电省存储空间约 40%，而且自动开启 Active HDR 兼顾树荫台阶与刺眼山顶天空",
            "【高防抖】彻底抹平跨台阶、崎岖山路带来的剧烈上下颠簸",
            "开启【熄屏快拍（QuickCapture）】，想拍直接按顶部快门开录，按停自动关机，一块电池够爬整座山！"
        ],
        "menuSteps": [
            {"gesture": "hardware", "label": "省电快拍配置", "action": "将相机夹在双肩包肩带快拆夹或磁吸挂脖上，解放双手握登山杖"},
            {"gesture": "mode", "label": "左右滑动切换模式", "action": "切至【普通录像】"},
            {"gesture": "swipe_up", "label": "底部上滑（拍摄规格）", "action": "选 4K / 30fps、16:9，防抖选【高】"},
            {"gesture": "swipe_left", "label": "右侧左滑（拍摄参数）", "action": "EV -0.3，锐度【低】"},
            {"gesture": "swipe_down", "label": "顶部下滑（快捷菜单）", "action": "音频切【降风噪】抵御山顶大风"}
        ],
        "pitfalls": [
            "爬山千万不要一直开着录 1 小时，既发烫又耗光电池还没法剪！只在“起步登山口、穿行森林、陡坡喘气瞬间、登顶云开雾散”这些节点各拍 8 秒",
            "挂在背包肩带如果松垮晃动画面会忽左忽右，务必把肩带收紧贴合身体"
        ],
        "framing": {
            "overlayDefault": "leading",
            "compositionTitle": "山道阶梯前景延伸 + 登顶开阔揭示镜头",
            "tips": [
                "最感人的爬山“高潮转场”：先压低镜头只拍脚下石阶走 3 秒，登顶瞬间缓缓抬头展现豁然开朗的连绵群山！",
                "走到开阔山脊时把相机放路边石头上，拍一段自己迎着山风走过镜头前的第三人称空镜（记得走回来拿相机！）"
            ],
            "positionType": "chest_pov",
            "positionDesc": "背包肩带夹第一视角解放双手，登顶处摘下稳持拍全景",
            "movementSteps": [
                "穿行林间或攀登陡阶时按快门录 6 秒第一视角喘息与风景",
                "快登顶视野豁然开朗那一刻，从脚下台阶缓缓抬头揭示整片群山",
                "在山顶立好小脚架拍一段自己张开双臂或喝水打卡的背影纪念"
            ],
            "gear": ["背包肩带快拆夹", "备用电池+充电宝"],
            "postTip": "剪辑时把几段 3 秒的喘气/脚步特写与登顶壮丽全景切在一起，成就感隔屏溢出！"
        },
        "image": {
            "localPath": "assets/images/scenes/hiking-mountain-trail.jpg",
            "alt": "高山徒步山脊小道与登山者参考构图",
            "searchQuery": "hiking mountain ridge trail backpacker scenic peaks",
            "fallbackQuery": "mountain hiking trail view"
        }
    },
    {
        "id": "running-marathon-pov",
        "title": "海边晨跑/城市夜跑记录",
        "subtitle": "脚步零抖动不晃眼，清晨微风或城市夜跑双适配",
        "mediaType": "video",
        "category": "户外运动",
        "lighting": "日出日落",
        "difficulty": "入门",
        "aliases": ["跑步", "晨跑", "夜跑", "马拉松", "慢跑", "越野跑", "跑步vlog", "运动打卡"],
        "quickParams": {
            "mode": "普通录像",
            "resolution": "4K",
            "fps": 60,
            "aspectRatio": "16:9",
            "fov": "广角 (Wide)",
            "stabilization": "高"
        },
        "advancedParams": {
            "exposureMode": "自动 (Auto)",
            "ev": "-0.3",
            "isoMax": "800",
            "shutter": "自动",
            "whiteBalance": "自动",
            "colorProfile": "标准",
            "filter": "无",
            "sharpness": "中",
            "audio": "降风噪",
            "exposurePreset": "抖动模糊改善",
            "activeHdr": False,
            "facePriority": True,
            "underwaterMode": False,
            "clarityZoom": "无需开启",
            "extraSwitch": "★ 夜跑提醒：天黑跑步请立刻切换【纯净夜景 4K30 + 标准防抖 + 关闭抖动模糊改善】！"
        },
        "paramReasons": [
            "白天/晨跑节奏快上下起伏剧烈，4K 60fps + 高防抖 +【抖动模糊改善】让跑道和风景像滑冰一样平稳锐利",
            "海边清晨和江边跑步风大，【降风噪】保你边跑边喘气说话也能听清",
            "若切换到夜跑暗光环境，需改用纯净夜景并关闭抖动模糊改善避免画面过暗"
        ],
        "menuSteps": [
            {"gesture": "mode", "label": "左右滑动切换模式", "action": "白天/晨跑选【普通录像】；天黑夜跑改切【纯净夜景】"},
            {"gesture": "swipe_up", "label": "底部上滑（拍摄规格）", "action": "白天选 4K / 60fps +【高防抖】；夜跑选 4K / 30fps +【标准防抖】"},
            {"gesture": "swipe_left", "label": "右侧左滑（拍摄参数）", "action": "白天曝光预设选【抖动模糊改善】，开【人脸优先测光】"},
            {"gesture": "swipe_down", "label": "顶部下滑（快捷菜单）", "action": "音频切【降风噪】"}
        ],
        "pitfalls": [
            "跑步时千万不要把手臂跟着步伐剧烈前后猛甩，拍片段的那 10 秒稍微把拿相机的手臂端稳在胸前或侧前方，成片立刻丝滑两倍！",
            "马拉松长跑别全程一直开着录，手会酸且耗电快，挑起跑、打卡地标、冲线时刻各拍 10 秒最出片"
        ],
        "framing": {
            "overlayDefault": "thirds",
            "compositionTitle": "侧前方反手自拍奔跑 + 跑道引导线第一视角",
            "tips": [
                "最燃跑步视角：手持短自拍杆伸向斜前方 45° 朝自己拍，阳光从背后洒在肩头，身旁海滨跑道飞速后退！",
                "顺手把相机放在海边跑道长椅上，拍 5 秒自己迎着朝阳跑过镜头的固定空镜当片头"
            ],
            "positionType": "selfie_arm",
            "positionDesc": "轻量短手柄握稳不剧烈摆臂，自拍时伸向斜前方 45° 展现奔跑姿态与跑道",
            "movementSteps": [
                "开跑前放路边低机位拍 5 秒系鞋带或起步跑离镜头的远景",
                "跑步途中短自拍杆伸向前侧 45°，保持手臂相对稳定录 8 秒边跑边打招呼",
                "切回朝前录 5 秒迎着海面朝阳奔跑的第一视角"
            ],
            "gear": ["轻量防滑短手柄", "防丢腕带"],
            "postTip": "结合手机运动手表的配速、公里数数据贴纸（影石 App 支持导入佳明/苹果手表数据），自律跑步 Vlog 质感满分！"
        },
        "image": {
            "localPath": "assets/images/scenes/running-marathon-pov.jpg",
            "alt": "海滨清晨日出跑步与跑道构图参考",
            "searchQuery": "runner jogging sunrise coastal road beach morning",
            "fallbackQuery": "running morning sunrise road fitness"
        }
    },
    {
        "id": "camping-bonfire-night",
        "title": "户外露营与篝火晚会",
        "subtitle": "留住跳跃火苗暖橙氛围，帐篷星光温馨纯净",
        "mediaType": "video",
        "category": "户外运动",
        "lighting": "夜晚灯光",
        "difficulty": "进阶",
        "aliases": ["露营", "篝火", "野餐", "帐篷", "篝火晚会", "营地", "烧烤", "户外过夜"],
        "quickParams": {
            "mode": "纯净夜景 (PureVideo)",
            "resolution": "4K",
            "fps": 30,
            "aspectRatio": "16:9",
            "fov": "广角 (Wide)",
            "stabilization": "低"
        },
        "advancedParams": {
            "exposureMode": "自动 (Auto)",
            "ev": "-0.3",
            "isoMax": "1600",
            "shutter": "自动",
            "whiteBalance": "手动 4600K（保留浓郁暖火光而不发黄过头）",
            "colorProfile": "标准",
            "filter": "无（或胶片滤镜）",
            "sharpness": "低",
            "audio": "立体声",
            "exposurePreset": "无（默认）",
            "activeHdr": False,
            "facePriority": True,
            "underwaterMode": False,
            "clarityZoom": "拍火星跳跃/烤肉特写可双击 2x",
            "extraSwitch": "立体声录下木柴噼啪燃烧与吉他欢笑声！"
        },
        "paramReasons": [
            "露营夜晚极暗但火焰和帐篷灯局部很亮，【纯净夜景】4K30 + EV -0.3 能把夜空和草地降噪拍净，又不让篝火炸成白块",
            "手动锁 4600K 白平衡能完美留住营地氛围灯的温暖橘色，不被自动白平衡洗白",
            "【立体声】留住柴火噼啪爆裂与昆虫蛙鸣，代入感治愈爆棚"
        ],
        "menuSteps": [
            {"gesture": "mode", "label": "左右滑动切换模式", "action": "切至【纯净夜景 (PureVideo)】"},
            {"gesture": "swipe_up", "label": "底部上滑（拍摄规格）", "action": "选 4K / 30fps、16:9，防抖选【低】（架脚架可直接【关闭】）"},
            {"gesture": "swipe_left", "label": "右侧左滑（拍摄参数）", "action": "EV -0.3，ISO 上限 1600，白平衡 4600K，开【人脸优先测光】"},
            {"gesture": "swipe_down", "label": "顶部下滑（快捷菜单）", "action": "音频切【立体声】留住篝火噼啪声"}
        ],
        "pitfalls": [
            "千万别把相机架在离篝火太近的上风口或正上方！热浪与飞溅火星会烤坏外壳和镀膜，保持 1 米以上安全距离，想拍特写用 2x 清晰变焦",
            "暗光营地尽量用迷你三脚架架稳拍固定/慢移镜头，少剧烈走动"
        ],
        "framing": {
            "overlayDefault": "thirds",
            "compositionTitle": "篝火暖光前景 + 发亮帐篷三角几何中景",
            "tips": [
                "让篝火或煤油灯占据画面左/右下方三分点发出暖光，中后景是一顶亮起暖黄灯光的尖顶帐篷，露营氛围天花板！",
                "大家围坐碰杯时把相机放低放在草地或蛋卷桌上，翻转屏朝上观察构图，亲密感十足"
            ],
            "positionType": "tripod_fixed",
            "positionDesc": "迷你三脚架支在草地或蛋卷桌上低角度拍摄，或手持极慢平移",
            "movementSteps": [
                "先架起迷你脚架定拍 6 秒篝火噼啪燃烧与飘升火星（留原声！）",
                "稍微后退把亮灯的帐篷、星星灯串与围坐聊天的朋友一同框入",
                "双击 2x 清晰变焦拍 4 秒烧烤滋滋冒油或手冲热咖啡特写"
            ],
            "gear": ["迷你三脚架（必备）", "营地暖色串灯/氛围灯（极佳补光道具）"],
            "postTip": "别忘了夜深关掉营地大灯后，直接用三脚架顺手拍一段星空延时（场景 #50）！"
        },
        "image": {
            "localPath": "assets/images/scenes/camping-bonfire-night.jpg",
            "alt": "户外露营夜晚发光帐篷与篝火氛围参考构图",
            "searchQuery": "camping tent glowing night campfire bonfire forest",
            "fallbackQuery": "campfire tent night camping warm light"
        }
    },
    {
        "id": "amusement-park-rollercoaster",
        "title": "游乐园过山车与刺激项目",
        "subtitle": "第一视角肾上腺素狂飙，或翻转屏拍尖叫表情",
        "mediaType": "video",
        "category": "户外运动",
        "lighting": "晴天强光",
        "difficulty": "入门",
        "aliases": ["游乐园", "迪士尼", "环球影城", "过山车", "摩天轮", "激流勇进", "刺激项目", "主题乐园"],
        "quickParams": {
            "mode": "普通录像",
            "resolution": "4K",
            "fps": 60,
            "aspectRatio": "16:9",
            "fov": "运动广角 (ActionView)",
            "stabilization": "高"
        },
        "advancedParams": {
            "exposureMode": "自动 (Auto)",
            "ev": "0",
            "isoMax": "自动",
            "shutter": "自动",
            "whiteBalance": "自动",
            "colorProfile": "鲜艳",
            "filter": "无",
            "sharpness": "中",
            "audio": "降风噪",
            "exposurePreset": "抖动模糊改善",
            "activeHdr": False,
            "facePriority": True,
            "underwaterMode": False,
            "clarityZoom": "无需开启",
            "extraSwitch": "★ 安全第一：严禁不绑安全带手持！必须征得工作人员允许并使用牢固胸带/腕带"
        },
        "paramReasons": [
            "高速俯冲失重瞬间极快，4K 60fps + 高防抖 +【运动广角】既稳如泰山又完美保留轨道俯冲的惊险视觉",
            "若镜头朝向自己拍尖叫大笑，打开【人脸优先测光】防止头顶蓝天过亮把脸拍黑",
            "高速气流极强，必开【降风噪】才能在狂风中留住爆笑尖叫声"
        ],
        "menuSteps": [
            {"gesture": "hardware", "label": "安全合规确认", "action": "先询问工作人员是否允许穿戴式运动相机；必须牢固固定在胸带或专用腕带，严禁伸出自拍杆！"},
            {"gesture": "mode", "label": "左右滑动切换模式", "action": "切至【普通录像】"},
            {"gesture": "swipe_up", "label": "底部上滑（拍摄规格）", "action": "选 4K / 60fps、16:9，防抖选【高】"},
            {"gesture": "corner_fov", "label": "点击右下角视角图标", "action": "选【运动广角 (ActionView)】"},
            {"gesture": "swipe_left", "label": "右侧左滑（拍摄参数）", "action": "开【人脸优先测光】，曝光预设【抖动模糊改善】，顶滑开【降风噪】"}
        ],
        "pitfalls": [
            "许多大型过山车绝对禁止手持任何设备（跌落会砸伤下方游客！），只能穿戴牢固胸带或遵守园区规定，千万不要偷偷单手举相机！",
            "如果坐夜间灯光项目或室内过山车（如创极速光轮），提前切到【纯净夜景 4K30】"
        ],
        "framing": {
            "overlayDefault": "center",
            "compositionTitle": "正对轨道第一视角俯冲 / 或翻转屏表情包记录",
            "tips": [
                "穿戴胸带朝前：在最高点悬停那一刻正好框出整个游乐园全景与垂直轨道，俯冲瞬间极具视觉冲击",
                "旋转木马/摩天轮/碰碰车等温和项目：放心开启翻转屏拍双人开心互动与城堡背景"
            ],
            "positionType": "chest_pov",
            "positionDesc": "高速项目严格采用牢固胸带；温和项目（旋转木马/摩天轮）手持短柄拍互动",
            "movementSteps": [
                "在安全压杆落锁前提前按下录制键开始录影，全程双手抓紧安全扶手",
                "爬升到最高点时可稍微挺胸让胸带视角越过前方座椅看清轨道全貌",
                "温和项目如摩天轮可贴近玻璃拍城堡日落，旋转木马用 4K60 拍慢放氛围大片"
            ],
            "gear": ["专业固定胸带/手腕魔术贴带（高速项目禁带自拍杆）"],
            "postTip": "在俯冲瞬间前 0.5 秒保留心跳喘息声，下坠瞬间配燃爆鼓点，快乐翻倍！"
        },
        "image": {
            "localPath": "assets/images/scenes/amusement-park-rollercoaster.jpg",
            "alt": "游乐园过山车轨道与晴天蓝天参考构图",
            "searchQuery": "amusement park roller coaster tracks blue sky sunny",
            "fallbackQuery": "theme park ferris wheel roller coaster"
        }
    },
    {
        "id": "restaurant-food-closeup",
        "title": "餐厅美食探店高颜值特写",
        "subtitle": "去畸变 + 2x 清晰变焦，运动相机也能拍出诱人美食大片",
        "mediaType": "photo",
        "category": "美食萌宠",
        "lighting": "室内暗光",
        "difficulty": "入门",
        "aliases": ["美食", "探店", "吃饭", "餐厅", "菜品", "甜品", "拍吃的", "下午茶拍照", "美食拍照"],
        "quickParams": {
            "mode": "普通拍照",
            "resolution": "12MP",
            "fps": None,
            "aspectRatio": "4:3",
            "fov": "去畸变 (Dewarp)",
            "stabilization": "不适用（拍照/固定三脚架）"
        },
        "advancedParams": {
            "exposureMode": "自动 (Auto)",
            "ev": "+0.3",
            "isoMax": "800",
            "shutter": "自动",
            "whiteBalance": "手动 5400K（让食物色泽暖润有食欲）或 自动",
            "colorProfile": "鲜艳",
            "filter": "无",
            "sharpness": "中",
            "audio": "无声/不适用",
            "exposurePreset": "不适用",
            "activeHdr": False,
            "facePriority": False,
            "underwaterMode": False,
            "clarityZoom": "★ 必开：双击屏幕开启 2x 清晰变焦！",
            "extraSwitch": "顶部下滑关闭快门提示音，利用窗边自然光拍摄"
        },
        "paramReasons": [
            "运动相机原生广角拍饭菜会把圆盘子拉成奇怪椭圆！切【去畸变 + 12MP + 双击 2x 清晰变焦】立刻把盘子变规整、主体饱满诱人",
            "食物最怕拍得灰暗发蓝（看了没胃口），EV +0.3 +【鲜艳】+ 偏暖色温让菜品色泽油亮流口水",
            "记住：12MP 模式下才能使用 2x 清晰变焦且室内暗光噪点更低"
        ],
        "menuSteps": [
            {"gesture": "mode", "label": "左右滑动切换模式", "action": "切至【普通拍照】"},
            {"gesture": "swipe_up", "label": "底部上滑（拍摄规格）", "action": "选择 12MP（4:3，解锁 2x 清晰变焦）"},
            {"gesture": "corner_fov", "label": "点击右下角视角图标", "action": "选【去畸变 (Dewarp)】"},
            {"gesture": "double_tap", "label": "双击屏幕中央", "action": "务必开启【2x 清晰变焦】聚焦菜品！"},
            {"gesture": "swipe_left", "label": "右侧左滑（拍摄参数）", "action": "EV +0.3，色彩选【鲜艳】，白平衡 5400K（室内冷白灯时极有用）"}
        ],
        "pitfalls": [
            "注意 Ace Pro 最近对焦距离约 40cm！贴得太近（15cm）画面会发虚糊掉，所以一定要【退后到 45cm 左右再开 2x 清晰变焦】，清晰又饱满！",
            "俯拍时留心别让自己的脑袋或手臂在盘子上投下一大块黑影"
        ],
        "framing": {
            "overlayDefault": "center",
            "compositionTitle": "45° 经典食客视角 / 90° 满桌上帝俯拍",
            "tips": [
                "汉堡、拉面、蛋糕等有立体高度的食物：用 45° 斜俯拍或干脆放平桌面平拍，展现层次感",
                "摆盘精致的一整桌菜、咖啡杯和餐具：站起来 90° 垂直顶拍，把几只盘子按三角形错落排开"
            ],
            "positionType": "top_down",
            "positionDesc": "距食物 45cm 以上并开启 2x 清晰变焦，45° 俯拍单品或 90° 垂直顶拍满桌美食",
            "movementSteps": [
                "把杂乱纸巾、手机和塑料袋清出桌面，留出整洁餐具与饮品陪衬",
                "退到 45cm 距离并双击 2x 清晰变焦，调整角度避开身体阴影",
                "请同行小伙伴拿筷子夹起食物或淋酱汁瞬间抓拍，画面瞬间活起来！"
            ],
            "gear": ["擦镜布（防餐厅热气起雾）"],
            "postTip": "尽量抢靠窗位，自然侧窗光拍出来的食物质感秒杀任何餐厅头顶白炽灯！"
        },
        "image": {
            "localPath": "assets/images/scenes/restaurant-food-closeup.jpg",
            "alt": "餐厅高颜值美食特写 45° 俯拍构图参考",
            "searchQuery": "gourmet restaurant food dish closeup table delicious",
            "fallbackQuery": "delicious food plate restaurant table"
        }
    },
    {
        "id": "cooking-sizzle-food-video",
        "title": "火锅/烧烤/铁板滋滋动态美食",
        "subtitle": "4K 60帧慢放升格，沸腾油花与拉丝流口水",
        "mediaType": "video",
        "category": "美食萌宠",
        "lighting": "室内暗光",
        "difficulty": "入门",
        "aliases": ["火锅", "烧烤", "烤肉", "拉丝", "美食视频", "探店视频", "冒热气", "铁板烧", "煮沸"],
        "quickParams": {
            "mode": "普通录像",
            "resolution": "4K",
            "fps": 60,
            "aspectRatio": "16:9",
            "fov": "去畸变 (Dewarp)",
            "stabilization": "低"
        },
        "advancedParams": {
            "exposureMode": "自动 (Auto)",
            "ev": "0",
            "isoMax": "1600",
            "shutter": "自动",
            "whiteBalance": "手动 5400K（让红油/烤肉焦香诱人）",
            "colorProfile": "鲜艳",
            "filter": "无",
            "sharpness": "中",
            "audio": "指向性收音",
            "exposurePreset": "防闪烁",
            "activeHdr": False,
            "facePriority": False,
            "underwaterMode": False,
            "clarityZoom": "★ 必开：双击屏幕 2x 清晰变焦（离锅 45cm 防油烟+保对焦）",
            "extraSwitch": "防闪烁必须打开，消除火锅店顶灯频闪黑条"
        },
        "paramReasons": [
            "火锅翻滚、芝士拉丝、淋热油、涮肥牛用 4K 60fps 拍下来，剪辑时放慢 0.5x 宛如《舌尖上的中国》！",
            "保持 45cm 安全距离 +【双击 2x 清晰变焦】，既刚好在清晰对焦区，又不会被热油和水蒸气糊满镜头",
            "【指向性收音】把咕嘟咕嘟冒泡与烤肉滋滋声录得超清晰"
        ],
        "menuSteps": [
            {"gesture": "mode", "label": "左右滑动切换模式", "action": "切至【普通录像】"},
            {"gesture": "swipe_up", "label": "底部上滑（拍摄规格）", "action": "选 4K / 60fps、16:9，防抖【低】"},
            {"gesture": "corner_fov", "label": "点击右下角视角图标", "action": "选【去畸变】，随后双击屏幕开启【2x 清晰变焦】"},
            {"gesture": "swipe_left", "label": "右侧左滑（拍摄参数）", "action": "曝光预设选【防闪烁】，色彩【鲜艳】，白平衡 5400K"},
            {"gesture": "swipe_down", "label": "顶部下滑（快捷菜单）", "action": "音频切【指向性收音】对准锅子收滋滋声"}
        ],
        "pitfalls": [
            "切勿把镜头直接凑到滚烫火锅正上方 15cm 处，一秒钟就会蒙上一层水雾而且超出最近对焦距离变模糊！斜 45° 退后 45cm 用 2x 变焦才最清",
            "如果餐厅灯光昏暗到 60fps 画面发暗噪点重，改切【普通录像 4K 30fps】或【纯净夜景 4K 30fps】"
        ],
        "framing": {
            "overlayDefault": "center",
            "compositionTitle": "2x 微距感聚焦动作（夹起/淋汁/翻面）",
            "tips": [
                "干拍一锅静止的菜很无聊，一定要有【互动动作】：筷子夹起毛肚蘸油碟、勺子舀起红汤缓慢倒回、剪刀剪开流心烤肉！",
                "双手把肘部撑在餐桌边缘当固定云台，画面稳如专业商拍"
            ],
            "positionType": "top_down",
            "positionDesc": "距锅边约 45cm 斜 45° 架稳，开 2x 变焦让翻滚红汤和筷子动作占满画面",
            "movementSteps": [
                "先找好角度退后 45cm 开 2x，确认画面无频闪、对焦锋利",
                "按开始录制后提示同伴缓慢夹起一块挂满红油的肉/淋下酱汁（动作越慢越诱人）",
                "同步微微向侧面平移 5cm，拍完 5 秒立刻停止"
            ],
            "gear": ["擦镜布（防热气油烟）", "桌面迷你脚架"],
            "postTip": "原音滋滋声留大一点 + 画面放慢 0.5x，发朋友圈简直是深夜放毒核武器！"
        },
        "image": {
            "localPath": "assets/images/scenes/cooking-sizzle-food-video.jpg",
            "alt": "热气腾腾火锅烧烤动态美食特写参考构图",
            "searchQuery": "hotpot bbq sizzling grill food steam delicious",
            "fallbackQuery": "barbecue grill meat flames sizzling food"
        }
    },
    {
        "id": "zoo-aquarium-animals",
        "title": "动物园与水族馆隔玻璃拍动物",
        "subtitle": "消除玻璃反光鬼影，水母深蓝隧道梦幻纯净",
        "mediaType": "video",
        "category": "美食萌宠",
        "lighting": "室内暗光",
        "difficulty": "进阶",
        "aliases": ["水族馆", "海洋馆", "动物园", "海底世界", "水母", "企鹅", "大熊猫", "玻璃反光", "拍动物"],
        "quickParams": {
            "mode": "纯净夜景 (PureVideo)",
            "resolution": "4K",
            "fps": 30,
            "aspectRatio": "16:9",
            "fov": "广角 (Wide)",
            "stabilization": "低"
        },
        "advancedParams": {
            "exposureMode": "自动 (Auto)",
            "ev": "-0.3",
            "isoMax": "1600",
            "shutter": "自动",
            "whiteBalance": "自动",
            "colorProfile": "鲜艳",
            "filter": "无",
            "sharpness": "低",
            "audio": "立体声",
            "exposurePreset": "防闪烁",
            "activeHdr": False,
            "facePriority": False,
            "underwaterMode": False,
            "clarityZoom": "户外动物园拍远处的熊猫/长颈鹿必开 2x 清晰变焦！",
            "extraSwitch": "★ 关闭机身【指示灯】防红灯映在玻璃上！户外动物园请改切普通录像 4K60"
        },
        "paramReasons": [
            "水族馆和夜行馆漆黑一片只有鱼缸亮灯，【纯净夜景】4K30 + EV -0.3 让荧光水母和蓝色深海隧道通透绚丽、毫无雪花噪点",
            "关闭机身前面红/蓝指示灯，否则玻璃会把你的相机灯拍成一道鬼影反光！",
            "在阳光充足的户外动物园拍熊猫/鸟类时，切换【普通录像 4K60 + 双击 2x 清晰变焦】抓拍呆萌慢放动作"
        ],
        "menuSteps": [
            {"gesture": "swipe_down", "label": "顶部下滑（快捷菜单）", "action": "先关闭【指示灯】和【提示音】（严禁拍动物用闪光灯！）"},
            {"gesture": "mode", "label": "左右滑动切换模式", "action": "水族馆暗厅切【纯净夜景】；户外阳光动物园切【普通录像】"},
            {"gesture": "swipe_up", "label": "底部上滑（拍摄规格）", "action": "水族馆选 4K / 30fps 防抖【低】；户外选 4K / 60fps"},
            {"gesture": "swipe_left", "label": "右侧左滑（拍摄参数）", "action": "EV -0.3，色彩【鲜艳】，曝光预设【防闪烁】"},
            {"gesture": "double_tap", "label": "拉近动物细节", "action": "隔较远看大熊猫或小水母时双击屏幕开启【2x 清晰变焦】"}
        ],
        "pitfalls": [
            "水族馆最大翻车是【玻璃反光】把后排游客手机屏幕全映在鱼缸上！绝招：把镜头直接【轻贴紧在亚克力玻璃表面】，反光瞬间 100% 消失！",
            "绝对不要拍打玻璃惊吓动物，也不要把镜头隔着铁丝网远拍（凑近让镜头穿过网孔或紧贴网面就能虚化掉铁网）"
        ],
        "framing": {
            "overlayDefault": "center",
            "compositionTitle": "海底隧道人物背影剪影 + 镜头紧贴玻璃无反光",
            "tips": [
                "海洋馆最绝美机位：站在蓝色巨幕鱼缸前退后 2 米，请同行者走近玻璃仰望鱼群或张开双臂，拍下人物深色剪影与游过的魔鬼鱼！",
                "拍发光水母时把镜头轻贴玻璃稳住不动，让透明水母从画面角落缓慢飘进聚光区"
            ],
            "positionType": "glass_press",
            "positionDesc": "拍鱼缸特写时镜头直接轻贴玻璃消除一切反光；拍大缸剪影时退后 2 米低位仰拍",
            "movementSteps": [
                "关闭相机所有指示灯，确认穿深色外套或用另一只手在镜头旁遮住走廊杂光",
                "拍水母/海龟特写时将镜头轻轻抵住玻璃稳拍 6 秒，绝不晃动",
                "走到巨幕大洋池前退后，拍人物在蓝光鱼群前的震撼剪影背影"
            ],
            "gear": ["擦镜布", "深色衣物减少玻璃倒影"],
            "postTip": "户外动物园拍大熊猫啃竹子，用 4K60 + 2x 变焦后期慢放，毛茸茸的呆萌感爆棚！"
        },
        "image": {
            "localPath": "assets/images/scenes/zoo-aquarium-animals.jpg",
            "alt": "水族馆蓝光玻璃巨幕与发光水母鱼群参考构图",
            "searchQuery": "aquarium blue tunnel jellyfish marine fish silhouette",
            "fallbackQuery": "jellyfish glowing blue aquarium"
        }
    },
    {
        "id": "street-cat-pet-lowangle",
        "title": "旅途偶遇猫咪/萌宠低角度",
        "subtitle": "90° 翻转屏贴地平视毛孩子，治愈感直击心坎",
        "mediaType": "video",
        "category": "美食萌宠",
        "lighting": "晴天强光",
        "difficulty": "入门",
        "aliases": ["猫", "猫咪", "小狗", "宠物", "萌宠", "流浪猫", "景区猫", "故宫猫", "动物特写"],
        "quickParams": {
            "mode": "普通录像",
            "resolution": "4K",
            "fps": 60,
            "aspectRatio": "16:9",
            "fov": "去畸变 (Dewarp)",
            "stabilization": "标准"
        },
        "advancedParams": {
            "exposureMode": "自动 (Auto)",
            "ev": "0",
            "isoMax": "自动",
            "shutter": "自动",
            "whiteBalance": "自动",
            "colorProfile": "标准",
            "filter": "无",
            "sharpness": "低",
            "audio": "立体声",
            "exposurePreset": "无（默认）",
            "activeHdr": False,
            "facePriority": False,
            "underwaterMode": False,
            "clarityZoom": "怕吓跑胆小猫咪时务必开启 2x 清晰变焦远拍！",
            "extraSwitch": "上翻 90° 触摸屏腰平取景，不用趴地上也能贴地拍！"
        },
        "paramReasons": [
            "小动物动作转瞬即逝（甩头、打哈欠、跑过来蹭镜头），4K 60fps 方便后期 0.5x 慢放定格萌瞬间",
            "【90° 翻转屏】是拍萌宠神技：把机身放到离地面 10cm 处，你蹲着低头看翻转屏就行，不用脏衣服趴地上",
            "【去畸变 + 2x 清晰变焦】在 1 米外就能把猫咪大脸拍饱满，不惊动怕生的小家伙"
        ],
        "menuSteps": [
            {"gesture": "hardware", "label": "翻转 90° 屏幕", "action": "将触摸屏向上翻折 90° 朝上，方便极低角度低头看画面"},
            {"gesture": "mode", "label": "左右滑动切换模式", "action": "切至【普通录像】"},
            {"gesture": "swipe_up", "label": "底部上滑（拍摄规格）", "action": "选 4K / 60fps、16:9，防抖【标准】"},
            {"gesture": "corner_fov", "label": "点击右下角视角图标", "action": "选【去畸变 (Dewarp)】，若猫咪怕生双击开【2x 清晰变焦】"},
            {"gesture": "swipe_left", "label": "右侧左滑（拍摄参数）", "action": "锐度调【低】让毛发蓬松柔软不扎眼"}
        ],
        "pitfalls": [
            "99% 的小白拍猫狗都是站着往下俯拍（“上帝居高临下视角”），拍出来腿短没灵魂！一定要把镜头降到和猫狗眼睛一样高！",
            "遇到陌生流浪猫狗保持 40cm 以上礼貌距离，既防抓伤也避免太近超出最近对焦距离变虚"
        ],
        "framing": {
            "overlayDefault": "thirds",
            "compositionTitle": "完全贴地与动物眼睛齐平 + 眼神光捕捉",
            "tips": [
                "将相机直接放地面石阶上，镜头高度与小猫眼睛平齐，猫咪立刻拥有电影主角般的尊贵气场",
                "让猫面对天空或窗光方向，眼里会出现亮晶晶的白色高光点（眼神光），萌度翻倍！"
            ],
            "positionType": "low_angle",
            "positionDesc": "机身几乎贴地（离地 5~15cm）与宠物视线平齐，翻起屏幕 90° 轻松构图",
            "movementSteps": [
                "放轻脚步在 1 米外蹲下，把相机降到和猫咪眼睛同高",
                "轻柔“咪咪”呼唤吸引它看一眼镜头，按下录制保持 6 秒稳定画面",
                "若猫咪大方走向镜头嗅探，保持原地不动录下它可爱的凑近特写！"
            ],
            "gear": ["迷你小手柄"],
            "postTip": "保留猫咪呼噜声或轻叫原声，再把伸懒腰/回头那 2 秒调 0.5x 慢放，治愈感爆棚！"
        },
        "image": {
            "localPath": "assets/images/scenes/street-cat-pet-lowangle.jpg",
            "alt": "低角度平视街角晒太阳小猫参考构图",
            "searchQuery": "cute street cat sunlight low angle eye level closeup",
            "fallbackQuery": "cat sitting street sunlight cute"
        }
    },
    {
        "id": "train-plane-window-view",
        "title": "高铁/飞机舷窗外风景",
        "subtitle": "消除车窗玻璃反光，移动延时浓缩千里旅途",
        "mediaType": "timelapse",
        "category": "交通旅途",
        "lighting": "晴天强光",
        "difficulty": "入门",
        "aliases": ["高铁", "火车", "飞机", "机窗", "舷窗", "车窗", "坐车", "在路上", "云层", "移动延时"],
        "quickParams": {
            "mode": "移动延时 (TimeShift)",
            "resolution": "4K",
            "fps": 30,
            "aspectRatio": "16:9",
            "fov": "广角 (Wide)",
            "stabilization": "标准"
        },
        "advancedParams": {
            "exposureMode": "自动 (Auto)",
            "ev": "-0.3",
            "isoMax": "自动",
            "shutter": "自动",
            "whiteBalance": "自动",
            "colorProfile": "标准",
            "filter": "无",
            "sharpness": "中",
            "audio": "无声/不适用",
            "exposurePreset": "无（默认）",
            "activeHdr": False,
            "facePriority": False,
            "underwaterMode": False,
            "clarityZoom": "无需开启",
            "extraSwitch": "倍速选【自动】或【6x】；飞机起降穿云时改用【普通录像 4K 60fps】实时录！"
        },
        "paramReasons": [
            "高铁穿越山川湖泊或飞机滑行穿云，用【移动延时 (TimeShift)】把 3 分钟旅途浓缩成 15 秒丝滑大片，是旅行 Vlog 绝佳开场！",
            "飞机舷窗外高空云海阳光极其耀眼，EV -0.3 保住棉花糖般的云海细节不过曝",
            "想拍窗外飞逝风景的唯美慢放（如绿皮火车过桥、高铁落日），也可直接切【普通录像 4K 60fps】"
        ],
        "menuSteps": [
            {"gesture": "hardware", "label": "防玻璃反光大法", "action": "关闭机身前指示灯，镜头尽量贴近舷窗玻璃（留 1cm 避震动），并用外套或手掌遮挡周围车厢灯光"},
            {"gesture": "mode", "label": "左右滑动切换模式", "action": "长途巡航切【移动延时 (TimeShift)】；起飞降落瞬时美景切【普通录像 4K60】"},
            {"gesture": "swipe_up", "label": "底部上滑（拍摄规格）", "action": "选 4K / 30fps，倍速选【6x】或【自动】"},
            {"gesture": "swipe_left", "label": "右侧左滑（拍摄参数）", "action": "EV 调至 -0.3，锐度【中】"}
        ],
        "pitfalls": [
            "车厢内亮灯时（尤其是傍晚进隧道）玻璃瞬间变成镜子把你和后排乘客全映出来！务必关闭机身指示灯、拉近贴窗并用手遮住镜边漏光",
            "飞机起降滑行阶段请遵守机组安全指令，不要使用大型吸盘粘在舷窗上，全程轻拿手中即可"
        ],
        "framing": {
            "overlayDefault": "frame",
            "compositionTitle": "椭圆形舷窗框式构图 + 机翼压边定视觉",
            "tips": [
                "拍飞机窗外不要只怼着光秃秃蓝天拍！微微退后 10cm 把椭圆舷窗边框和窗外机翼带入画面一角，立刻交代“我正在飞向远方”的故事感",
                "高铁窗外拍落日或沿途田野，用一侧车窗框或桌板上的咖啡杯当前景更有旅途松弛味"
            ],
            "positionType": "glass_press",
            "positionDesc": "贴近车窗避反光（留微缝避车体高频震动），或用椭圆形机窗做前景框",
            "movementSteps": [
                "先找一块干净无划痕的窗户区域，用纸巾擦掉窗玻璃内侧油渍",
                "稳稳贴靠窗边支起手肘，确保机翼或窗框占据边角 1/4",
                "录制 1~2 分钟移动延时（成片约 10~15 秒），绝佳旅行转场素材到手！"
            ],
            "gear": ["小吸盘支架（仅限高铁平稳段使用）", "擦镜布"],
            "postTip": "把飞机穿出云层的移动延时放在整支旅行 Vlog 最开头前 5 秒，立刻抓住观众眼球！"
        },
        "image": {
            "localPath": "assets/images/scenes/train-plane-window-view.jpg",
            "alt": "飞机舷窗机翼云海与旅途窗景参考构图",
            "searchQuery": "airplane window wing clouds sunset aerial view",
            "fallbackQuery": "airplane wing clouds sky window view"
        }
    },
    {
        "id": "roadtrip-car-interior",
        "title": "自驾游车内第一视角/仪表台",
        "subtitle": "车内车外明暗同时清晰，副驾欢笑与公路尽收眼底",
        "mediaType": "video",
        "category": "交通旅途",
        "lighting": "晴天强光",
        "difficulty": "入门",
        "aliases": ["自驾", "自驾游", "开车", "车内", "副驾", "公路旅行", "房车", "吸盘", "方向盘视角"],
        "quickParams": {
            "mode": "普通录像",
            "resolution": "4K",
            "fps": 30,
            "aspectRatio": "16:9",
            "fov": "广角 (Wide)",
            "stabilization": "标准"
        },
        "advancedParams": {
            "exposureMode": "自动 (Auto)",
            "ev": "-0.3",
            "isoMax": "自动",
            "shutter": "自动",
            "whiteBalance": "自动",
            "colorProfile": "标准",
            "filter": "无",
            "sharpness": "低",
            "audio": "立体声",
            "exposurePreset": "无（默认）",
            "activeHdr": True,
            "facePriority": True,
            "underwaterMode": False,
            "clarityZoom": "无需开启",
            "extraSwitch": "★ 必须选 4K 30fps（一代 Active HDR 救车内外极大光比！）"
        },
        "paramReasons": [
            "车内暗、挡风玻璃外烈日亮，是全旅游光比最恐怖的场景之一！一代 Ace Pro 必须用【4K 30fps】激活 Active HDR，才能同时看清车里的人和窗外雪山公路",
            "车内无强风，音频切【立体声】完美录下车里车载音乐和朋友谈笑声",
            "开【人脸优先测光】拍主副驾聊天，避免车窗太亮导致人脸死黑"
        ],
        "menuSteps": [
            {"gesture": "hardware", "label": "安全安装位置", "action": "吸盘装在前挡风副驾侧靠上或中控遮阳板夹，严禁遮挡驾驶员视线和气囊弹出区！"},
            {"gesture": "mode", "label": "左右滑动切换模式", "action": "切至【普通录像】"},
            {"gesture": "swipe_up", "label": "底部上滑（拍摄规格）", "action": "务必选 4K / 30fps（开启 Active HDR），防抖【标准】"},
            {"gesture": "swipe_left", "label": "右侧左滑（拍摄参数）", "action": "EV -0.3，拍车内人开【人脸优先测光】，锐度【低】"},
            {"gesture": "swipe_down", "label": "顶部下滑（快捷菜单）", "action": "音频切【立体声】；若想做自驾行车记录循环录制可切【循环录影】"}
        ],
        "pitfalls": [
            "切忌选 4K 60fps 拍车内视角！没有 Active HDR 的话，要么窗外惨白一片啥也看不见，要么车里漆黑一团",
            "行车途中严禁驾驶员边开车边操作相机！全程由副驾或语音控制操作，且尽量选停靠观景台时整理支架"
        ],
        "framing": {
            "overlayDefault": "frame",
            "compositionTitle": "后排中轴贯穿驾驶舱看公路 / 副驾侧窗外景",
            "tips": [
                "最电影感自驾机位：把相机架在前后排扶手箱中间偏上位置朝前拍，左右是主副驾侧影和方向盘，正前方挡风玻璃像IMAX巨幕一样展开公路风光！",
                "车内前挡风玻璃反光严重时，尽量把中控台上反光的白纸、塑料膜移走"
            ],
            "positionType": "tripod_fixed",
            "positionDesc": "牢固吸盘固定于副驾侧玻璃或后排头枕支架，安全不挡驾驶员视线",
            "movementSteps": [
                "发车前在静止状态固定支架并检查画面是否遮挡视线、是否清晰看清窗外风景",
                "开车上绝美路段后由副驾按录制或语音喊“开始录像”，录 15 秒聊天+公路片段",
                "可把一段 10 分钟盘山公路录成【移动延时 (TimeShift)】，发卡弯飞驰感超爽！"
            ],
            "gear": ["车用强力吸盘支架/头枕支架", "车载充电线（长途边充边录）"],
            "postTip": "夏季前挡风阳光直射下车内温度极高，长时间录制记得对着空调出风口吹风防过热。"
        },
        "image": {
            "localPath": "assets/images/scenes/roadtrip-car-interior.jpg",
            "alt": "自驾游车内挡风玻璃望向雪山公路参考构图",
            "searchQuery": "road trip car dashboard view scenic mountain highway",
            "fallbackQuery": "driving car view mountain road scenic"
        }
    },
    {
        "id": "ferry-cruise-sea-deck",
        "title": "轮渡/游轮甲板出海航行",
        "subtitle": "海浪摇晃也能锁死水平面，海风呼啸人声依然清",
        "mediaType": "video",
        "category": "交通旅途",
        "lighting": "晴天强光",
        "difficulty": "入门",
        "aliases": ["游轮", "轮渡", "坐船", "出海", "甲板", "帆船", "游艇", "海鸥", "船尾浪花"],
        "quickParams": {
            "mode": "普通录像",
            "resolution": "4K",
            "fps": 60,
            "aspectRatio": "16:9",
            "fov": "45°水平矫正",
            "stabilization": "高"
        },
        "advancedParams": {
            "exposureMode": "自动 (Auto)",
            "ev": "-0.3",
            "isoMax": "自动",
            "shutter": "自动",
            "whiteBalance": "自动",
            "colorProfile": "鲜艳",
            "filter": "无",
            "sharpness": "中",
            "audio": "降风噪",
            "exposurePreset": "无（默认）",
            "activeHdr": False,
            "facePriority": True,
            "underwaterMode": False,
            "clarityZoom": "拍追船海鸥或远处岛屿可双击 2x",
            "extraSwitch": "★ 必须套手腕防丢绳！海风极大且甲板外直接是大海"
        },
        "paramReasons": [
            "船身随海浪左右摇晃会让画面海平面一歪一斜极易看晕，开启【45°水平矫正 + 高防抖】让海平面纹丝不动！",
            "4K 60fps 抓拍追船飞翔的海鸥和船尾翻滚白浪，后期 0.5x 慢放极度治愈",
            "甲板海风呼啸，【降风噪】绝对必开"
        ],
        "menuSteps": [
            {"gesture": "hardware", "label": "防丢防盐准备", "action": "系紧防丢腕带！切勿单手把无保护相机悬空伸出船舷栏杆外"},
            {"gesture": "mode", "label": "左右滑动切换模式", "action": "切至【普通录像】"},
            {"gesture": "swipe_up", "label": "底部上滑（拍摄规格）", "action": "选 4K / 60fps、16:9，防抖选【高】"},
            {"gesture": "corner_fov", "label": "点击右下角视角图标", "action": "切至【45°水平矫正】对抗船体左右晃动"},
            {"gesture": "swipe_left", "label": "右侧左滑（拍摄参数）", "action": "EV -0.3，色彩【鲜艳】，顶滑音频选【降风噪】"}
        ],
        "pitfalls": [
            "轮渡和快艇甲板风浪极大，不系防丢绳手一滑相机直接沉入百米深海！一定要把腕带死死套在手腕上",
            "坐快艇水花容易劈头盖脸溅满镜头，随时检查擦掉盐水雾滴，下船后淡水轻冲擦干"
        ],
        "framing": {
            "overlayDefault": "leading",
            "compositionTitle": "船尾白色尾流延伸线 + 栏杆人像迎风剪影",
            "tips": [
                "游轮/轮渡最经典机位是【船尾甲板】：站定拍船螺旋桨在湛蓝海面划出的长长雪白航迹，一路延伸向远方海岸线，浪漫到哭！",
                "遇到成群追船的海鸥，站稳双手对准船尾天空拍 8 秒 4K60，剪成慢动作堪称绝美"
            ],
            "positionType": "eye_level",
            "positionDesc": "站稳甲板栏杆内侧，双手稳握防丢短杆平拍海鸥或俯拍船尾白色尾浪",
            "movementSteps": [
                "在船尾护栏内套好腕带，以白色船栏杆一角为前景对准绵长白色尾浪拍 6 秒",
                "请同行者扶栏迎风眺望海面，从斜后方缓慢横移拍下衣发飘扬的氛围感背影",
                "若有海鸥贴近飞过，跟随海鸥轨迹流畅平移记录（后期 0.5x 慢放）"
            ],
            "gear": ["防丢腕带（必备）", "擦镜布（防海盐水雾）"],
            "postTip": "黄昏返航时记得切回【4K 30fps + EV -0.7】拍海面金色落日（参考场景 #03）。"
        },
        "image": {
            "localPath": "assets/images/scenes/ferry-cruise-sea-deck.jpg",
            "alt": "游轮轮渡甲板出海与白色船尾海浪参考构图",
            "searchQuery": "ferry cruise ship deck wake ocean sea view",
            "fallbackQuery": "boat deck ocean wake blue sea"
        }
    },
    {
        "id": "concert-stage-show",
        "title": "演唱会/音乐节/灯光秀现场",
        "subtitle": "大屏舞美不过曝死白，荧光海氛围感拉满",
        "mediaType": "video",
        "category": "演出延时",
        "lighting": "夜晚灯光",
        "difficulty": "进阶",
        "aliases": ["演唱会", "音乐节", "灯光秀", "演出", "livehouse", "舞台", "看台", "大屏过曝", "追星"],
        "quickParams": {
            "mode": "纯净夜景 (PureVideo)",
            "resolution": "4K",
            "fps": 30,
            "aspectRatio": "16:9",
            "fov": "去畸变 (Dewarp)",
            "stabilization": "低"
        },
        "advancedParams": {
            "exposureMode": "自动 (Auto)",
            "ev": "-0.7",
            "isoMax": "1600",
            "shutter": "自动",
            "whiteBalance": "自动",
            "colorProfile": "标准",
            "filter": "无",
            "sharpness": "低",
            "audio": "指向性收音",
            "exposurePreset": "防闪烁",
            "activeHdr": False,
            "facePriority": False,
            "underwaterMode": False,
            "clarityZoom": "★ 必开：看台或中后排双击屏幕 2x 清晰变焦！",
            "extraSwitch": "EV 务必压低到 -0.7 ~ -1.0，防舞台聚光灯和 LED 大屏炸成白板！"
        },
        "paramReasons": [
            "演唱会现场观众席全黑、舞台巨幕极亮，90% 小白拍成一坨刺眼白光就是因为没减 EV！压到【EV -0.7】舞台舞美与歌手立刻清晰无比",
            "舞台 LED 巨幕刷新率极易出现滚动条纹，曝光预设选【防闪烁】精准压制",
            "【指向性收音】聚焦前方舞台音响，略微减轻身旁邻座跑调大合唱的轰炸"
        ],
        "menuSteps": [
            {"gesture": "mode", "label": "左右滑动切换模式", "action": "切至【纯净夜景 (PureVideo)】"},
            {"gesture": "swipe_up", "label": "底部上滑（拍摄规格）", "action": "选 4K / 30fps、16:9，防抖选【低】"},
            {"gesture": "swipe_left", "label": "右侧左滑（拍摄参数）", "action": "★ EV 压到 -0.7（舞台特别亮拉到 -1.0），曝光预设【防闪烁】，ISO 上限 1600"},
            {"gesture": "corner_fov", "label": "点击右下角视角图标", "action": "选【去畸变】，需要拉近舞台时双击屏幕开【2x 清晰变焦】"},
            {"gesture": "swipe_down", "label": "顶部下滑（快捷菜单）", "action": "音频选【指向性收音】，关闭指示灯与提示音"}
        ],
        "pitfalls": [
            "严禁高举长自拍杆遮挡后排观众视线（且绝大多数演唱会安检禁止带自拍杆和专业长焦，小巧 Ace Pro 徒手在胸口/眉间高度录制最文明！）",
            "千万别用 16mm 超广角在山顶看台一直对着小蚂蚁大的舞台拍，广角留给拍【全场荧光棒灯海 + 舞台大氛围】才震撼！"
        ],
        "framing": {
            "overlayDefault": "thirds",
            "compositionTitle": "下方荧光棒灯海前景 + 上方震撼舞台激光",
            "tips": [
                "充分发挥 Ace Pro 广角优势：把前排观众挥舞的荧光棒/灯光海放在画面下 1/3 做热烈前景，中上部展示巨型舞美与镭射激光，史诗现场感拉满！",
                "高潮大合唱时可以把屏幕翻转 180°，快速拍 5 秒自己和朋友欢呼挥舞与背后灯光海同框的感动瞬间"
            ],
            "positionType": "eye_level",
            "positionDesc": "双手稳握于下巴至额头之间（不高过头顶挡后排），稳拍不随音乐疯狂乱抖",
            "movementSteps": [
                "开场倒计时或亮灯瞬间用 1x 广角稳稳录下全场荧光海点亮的震撼大景",
                "副歌高潮双击 2x 清晰变焦稳稳对准舞台舞美与喷火彩带特效",
                "严守礼仪不遮挡他人，用眼睛享受现场，只记录最爱的 2~3 首副歌"
            ],
            "gear": ["擦镜布（不带自拍杆，遵守场馆安检）"],
            "postTip": "如果现场实在音量爆表，稍微用手指轻轻虚挡（非堵死）机身麦克风孔附近可减缓破音。"
        },
        "image": {
            "localPath": "assets/images/scenes/concert-stage-show.jpg",
            "alt": "演唱会舞台灯光激光与全场观众灯海参考构图",
            "searchQuery": "concert stage lights crowd glow sticks music festival night",
            "fallbackQuery": "music concert stage spotlight crowd"
        }
    },
    {
        "id": "fireworks-night-sky",
        "title": "海边/景区烟花秀拍摄",
        "subtitle": "绽放烟花色彩艳丽不发白，夜空纯净零拖影",
        "mediaType": "video",
        "category": "演出延时",
        "lighting": "夜晚灯光",
        "difficulty": "进阶",
        "aliases": ["烟花", "烟火", "迪士尼烟花", "跨年烟花", "烟花秀", "放烟花", "礼花", "浏阳烟花"],
        "quickParams": {
            "mode": "纯净夜景 (PureVideo)",
            "resolution": "4K",
            "fps": 30,
            "aspectRatio": "16:9",
            "fov": "广角 (Wide)",
            "stabilization": "关闭"
        },
        "advancedParams": {
            "exposureMode": "手动 (Manual)",
            "ev": "手动控制",
            "isoMax": "手动 ISO 400~800",
            "shutter": "手动 1/60s",
            "whiteBalance": "手动 4200K~4500K（夜空更深邃蓝黑）",
            "colorProfile": "鲜艳",
            "filter": "无",
            "sharpness": "低",
            "audio": "立体声",
            "exposurePreset": "无（默认）",
            "activeHdr": False,
            "facePriority": False,
            "underwaterMode": False,
            "clarityZoom": "无需开启",
            "extraSwitch": "★ 新手偷懒法：不会调手动就切【纯净夜景 自动曝光 + EV -0.7】也极美！有脚架务必关闭防抖"
        },
        "paramReasons": [
            "烟花在漆黑夜空瞬间爆出极强闪光，自动曝光常常反应慢半拍导致第一秒炸成一片白！手动锁【快门 1/60s + ISO 400~800】每一朵烟花颜色都像宝石般饱满（小白直接用自动 + EV -0.7 也很稳）",
            "用三脚架固定拍摄时【关闭防抖】，视野更广且彻底消灭暗光电子防抖拖影",
            "立体声录下烟花升空“咻——砰！”的震撼音效与人群欢呼"
        ],
        "menuSteps": [
            {"gesture": "hardware", "label": "支起固定机位", "action": "烟花升空位置固定，强烈建议架在迷你三脚架上仰拍"},
            {"gesture": "mode", "label": "左右滑动切换模式", "action": "切至【纯净夜景 (PureVideo)】（如发竖屏建议竖装相机或用自由比例）"},
            {"gesture": "swipe_up", "label": "底部上滑（拍摄规格）", "action": "选 4K / 30fps、16:9，架三脚架时防抖选【关闭】（手持选【低】）"},
            {"gesture": "swipe_left", "label": "右侧左滑（拍摄参数）", "action": "进阶切手动【1/60s + ISO 400~800】；小白保留自动并把【EV 拉至 -0.7】，色彩【鲜艳】"},
            {"gesture": "swipe_down", "label": "顶部下滑（快捷菜单）", "action": "音频切【立体声】留住烟花炸裂与人群惊叹声"}
        ],
        "pitfalls": [
            "第一发烟花升空时往往比你预想的要高得多！提前把镜头微仰留足上方 70% 夜空，底部 30% 带入城堡、摩天轮或海面剪影，不要把烟花顶切掉！",
            "尽量站在【上风口】位置观看和拍摄，站在下风口三分钟后满天浓烟什么都拍不到"
        ],
        "framing": {
            "overlayDefault": "thirds",
            "compositionTitle": "下方 1/4 地标/人群剪影 + 上方 3/4 绚烂夜空",
            "tips": [
                "光拍黑夜里一团烟花太单调！底边务必带上城堡、海岸、桥梁或观景人群的黑色剪影，整幅画面才有磅礴故事感",
                "因为装在三脚架上全程无需动手，按下录制后你就可以安心用肉眼享受漫天烟花浪漫啦！"
            ],
            "positionType": "tripod_fixed",
            "positionDesc": "迷你三脚架架稳微仰 20°~30°，提前留出充裕上方天空高度",
            "movementSteps": [
                "提前 10 分钟看清风向选上风口占位，支好三脚架将城堡/海岸压在底部 1/4",
                "第一发试探烟花炸开瞬间核对高度，若切顶迅速再微仰一点",
                "全程不动机位静静录制压轴漫天烟花齐放的 30 秒绝美高潮！"
            ],
            "gear": ["迷你三脚架（强烈推荐）", "擦镜布"],
            "postTip": "4K 烟花视频导进手机后，随时可以把最完美绽放的那一帧直接“视频截帧”保存成高清烟花壁纸照！"
        },
        "image": {
            "localPath": "assets/images/scenes/fireworks-night-sky.jpg",
            "alt": "夜空绚丽烟花与下方城市剪影倒影参考构图",
            "searchQuery": "fireworks night sky reflection city celebration colorful",
            "fallbackQuery": "fireworks night sky festival"
        }
    },
    {
        "id": "sunset-cloud-timelapse",
        "title": "日落云海与车流固定延时",
        "subtitle": "把 20 分钟风云变幻浓缩成 10 秒电影开场大片",
        "mediaType": "timelapse",
        "category": "演出延时",
        "lighting": "日出日落",
        "difficulty": "进阶",
        "aliases": ["延时", "延时摄影", "timelapse", "云海延时", "日落延时", "车流延时", "云朵流动", "缩时摄影"],
        "quickParams": {
            "mode": "延时摄影 (Timelapse)",
            "resolution": "4K",
            "fps": 30,
            "aspectRatio": "16:9",
            "fov": "自然广角",
            "stabilization": "不适用（拍照/固定三脚架）"
        },
        "advancedParams": {
            "exposureMode": "手动 (Manual)",
            "ev": "锁定曝光防闪屏（日落跨度大可用自动）",
            "isoMax": "ISO 100~400",
            "shutter": "拍车流拖轨选慢快门；拍云朵选自动",
            "whiteBalance": "手动 5500K（必须锁定！防色彩忽冷忽暖闪烁）",
            "colorProfile": "标准",
            "filter": "无",
            "sharpness": "中",
            "audio": "无声/不适用",
            "exposurePreset": "无（默认）",
            "activeHdr": False,
            "facePriority": False,
            "underwaterMode": False,
            "clarityZoom": "无需开启",
            "extraSwitch": "★ 拍摄间隔口诀：快云/车流选 1~2 秒；日落慢云选 3~5 秒；至少拍够 10~15 分钟！"
        },
        "paramReasons": [
            "延时摄影是零门槛提升旅行片逼格的神器！30fps 成片每秒需要 30 张画面，间隔 2 秒拍 10 分钟 = 整整 10 秒丝滑震撼风云变幻",
            "【锁定白平衡（手动 5500K）】至关重要，否则自动白平衡会在 10 分钟内不断跳色导致画面像坏电视一样一闪一闪",
            "必须固定三脚架或放稳石墩，任何触碰都会让整段延时突然跳帧"
        ],
        "menuSteps": [
            {"gesture": "hardware", "label": "绝对稳固固定", "action": "架在三脚架或平放牢固矮墙上（配重防大风吹倒），确认电量 >40%"},
            {"gesture": "mode", "label": "左右滑动切换模式", "action": "切至【延时摄影 (Timelapse)】"},
            {"gesture": "swipe_up", "label": "底部上滑（拍摄规格）", "action": "选 4K / 30fps，间隔按场景选：【车流人潮 1~2s】、【日落云海 3~5s】"},
            {"gesture": "swipe_left", "label": "右侧左滑（拍摄参数）", "action": "白平衡务必切手动锁定（如 5500K）；拍从白天黑到夜晚的日落可保持自动曝光 + EV -0.5"},
            {"gesture": "swipe_down", "label": "顶部下滑（快捷菜单）", "action": "调低屏幕亮度省电，开启网格线摆平地平线"}
        ],
        "pitfalls": [
            "拍延时最常见翻车就是【只拍了 2 分钟就手痒按停】！间隔 3 秒拍 2 分钟只能合成区区 1.3 秒视频，一眨眼就没了！请耐心等足 10~15 分钟",
            "拍摄期间绝对不要去碰脚架，也别站在相机前面挡镜头，可以在旁边坐着喝杯咖啡静待奇迹"
        ],
        "framing": {
            "overlayDefault": "thirds",
            "compositionTitle": "动静结合：1/3 静止建筑山峰 + 2/3 奔涌云海/车流",
            "tips": [
                "一定要有“静止参照物”（山峰、建筑、桥梁、灯塔）和“高速运动主体”（云层、太阳、车灯、船只、人流）形成动静强烈对比！",
                "拍日出/日落延时提前确认太阳运行轨迹（斜升或斜落），把整个运动路线都预留在画框里"
            ],
            "positionType": "tripod_fixed",
            "positionDesc": "三脚架稳固架设在观景台、阳台或山顶背风处，全程零触碰",
            "movementSteps": [
                "选好动静结合机位，打开网格线把地平线调到绝对水平",
                "锁死手动白平衡，选好间隔秒数（日落推荐 3 秒），按下快门后双手离开相机",
                "静静等待 15 分钟（相机屏幕会实时显示已合成的成片时长，凑够 10 秒再停！）"
            ],
            "gear": ["稳固迷你三脚架（必备）", "充电宝（拍 30 分钟以上超长延时建议接电）"],
            "postTip": "把一段日落从金黄变成华灯初上的 10 秒延时放在旅行片转场处，瞬间拉出纪录片级质感！"
        },
        "image": {
            "localPath": "assets/images/scenes/sunset-cloud-timelapse.jpg",
            "alt": "日落云海城市车流延时摄影动静构图参考",
            "searchQuery": "sunset clouds timelapse mountains city skyline dramatic sky",
            "fallbackQuery": "dramatic sunset clouds mountain landscape"
        }
    },
    {
        "id": "starry-sky-starlapse",
        "title": "星空与星轨奇观延时",
        "subtitle": "一键自动拍出漫天繁星流动与绚丽同心圆星轨",
        "mediaType": "timelapse",
        "category": "演出延时",
        "lighting": "漆黑星空",
        "difficulty": "进阶",
        "aliases": ["星空", "星星", "银河", "星轨", "starlapse", "拍星星", "夜景星空", "高原星空", "露营看星星"],
        "quickParams": {
            "mode": "星空延时 (Starlapse)",
            "resolution": "4K",
            "fps": 30,
            "aspectRatio": "16:9",
            "fov": "广角 (Wide)",
            "stabilization": "不适用（拍照/固定三脚架）"
        },
        "advancedParams": {
            "exposureMode": "自动 (Auto)",
            "ev": "0",
            "isoMax": "自动（星空模式自动长曝光高感）",
            "shutter": "自动（单张长曝光约 15~25 秒）",
            "whiteBalance": "手动 4000K（让深邃夜空呈现高级湛蓝而非发黄）",
            "colorProfile": "标准",
            "filter": "无",
            "sharpness": "低",
            "audio": "无声/不适用",
            "exposurePreset": "无（默认）",
            "activeHdr": False,
            "facePriority": False,
            "underwaterMode": False,
            "clarityZoom": "无需开启",
            "extraSwitch": "★ 必关【机身指示灯】！外接充电宝拍 1~2 小时；可在模式内选【星轨效果】直出拉丝星轨！"
        },
        "paramReasons": [
            "影石专属【星空延时 (Starlapse)】彻底解放小白！无需懂复杂的赤道仪和后期堆栈，一键全自动长曝光拍出流动银河甚至直出拉丝星轨！",
            "手动白平衡 4000K 让银河夜空呈现通透迷人的午夜幽蓝，避免受远处城镇灯光影响发泥黄",
            "关闭指示灯防止红绿灯反射在前景石头、帐篷或镜头上造成怪异色斑"
        ],
        "menuSteps": [
            {"gesture": "hardware", "label": "必备三脚架与电源", "action": "稳固架设三脚架并接上充电宝（拍星空动辄 1~2 小时，拆掉电池盖仅在无露水干燥环境或直接插满电+外挂电池）"},
            {"gesture": "swipe_down", "label": "顶部下滑（快捷菜单）", "action": "关闭【指示灯】与【提示音】，将屏幕亮度调至最低"},
            {"gesture": "mode", "label": "左右滑动切换模式", "action": "切至【星空延时 (Starlapse)】"},
            {"gesture": "swipe_up", "label": "底部上滑（拍摄规格）", "action": "选 4K、16:9，按喜好勾选是否开启【星轨效果】"},
            {"gesture": "swipe_left", "label": "右侧左滑（拍摄参数）", "action": "白平衡手动锁定【4000K】，其余留自动一键开拍"}
        ],
        "pitfalls": [
            "大城市中心和满月夜晚（农历十三到十七）光污染太严重拍不出银河！必须在无云、远离城市灯光（高原/草原/海岛/沙漠）、农历初一前后新月夜拍",
            "拍星空至少需要持续录制 40 分钟~2 小时（每 20~30 秒才拍 1 帧，拍 1 小时大约合成 4~6 秒绝美星空大片），一定要提前耐心规划时间并注意夜间镜头结露起雾！"
        ],
        "framing": {
            "overlayDefault": "thirds",
            "compositionTitle": "底部 1/5 山峦/帐篷黑色剪影 + 顶部 4/5 浩瀚星海",
            "tips": [
                "切忌镜头 90° 朝天只拍满屏黑底白点！底部 1/5 带入山脉轮廓、孤树、海面或一顶亮着微弱暖光的露营帐篷，画面立刻拥有地理杂志级史诗感",
                "如果面向正北方（北极星方向）开启星轨效果，星星会围绕北极星画出一圈圈绝美同心圆！"
            ],
            "positionType": "tripod_fixed",
            "positionDesc": "三脚架低重心稳固固定，仰角约 30°~45° 将地景剪影压在底边 1/5",
            "movementSteps": [
                "用手机星空 App（如 Star Walk）提前看一眼银河或北极星方位",
                "架好三脚架微仰 35°，把山峰或发光帐篷压在画面最下沿，关闭所有手电筒",
                "按开始录制后彻底远离防踢脚架，安心盖好被子赏星空 1~1.5 小时收获大片！"
            ],
            "gear": ["稳固三脚架（绝对必备）", "大容量充电宝+长线", "镜头暖贴/防露水带（夜间露水重时超管用）"],
            "postTip": "录完后不仅有震撼的 4K 星空延时视频，还可以从视频里导出绝美高清单张星轨照片当手机壁纸！"
        },
        "image": {
            "localPath": "assets/images/scenes/starry-sky-starlapse.jpg",
            "alt": "高山帐篷前景与璀璨银河星轨参考构图",
            "searchQuery": "milky way starry night sky mountain silhouette star trails",
            "fallbackQuery": "night sky stars milky way mountains"
        }
    }
]
