# -*- coding: utf-8 -*-
"""50 个 Ace Pro（一代）旅游场景数据 — 第一部分（场景 01–17）"""

SCENES_PART_1 = [
    {
        "id": "sunny-mountain-lake-video",
        "title": "晴天山川湖海大风光",
        "subtitle": "天空云层不过曝，湖水山林细节拉满",
        "mediaType": "video",
        "category": "自然山海",
        "lighting": "晴天强光",
        "difficulty": "入门",
        "aliases": ["晴天风景", "山川", "湖泊", "大海", "大太阳", "天空发白", "风光视频", "自然风光", "爬山风景"],
        "quickParams": {
            "mode": "普通录像",
            "resolution": "4K",
            "fps": 30,
            "aspectRatio": "16:9",
            "fov": "自然广角",
            "stabilization": "标准"
        },
        "advancedParams": {
            "exposureMode": "自动 (Auto)",
            "ev": "-0.3",
            "isoMax": "自动（晴天自动低 ISO）",
            "shutter": "自动",
            "whiteBalance": "自动",
            "colorProfile": "标准",
            "filter": "无（或清新/徕卡自然）",
            "sharpness": "中",
            "audio": "降风噪",
            "exposurePreset": "无（默认）",
            "activeHdr": True,
            "facePriority": False,
            "underwaterMode": False,
            "clarityZoom": "无需开启",
            "extraSwitch": "开启九宫格网格线"
        },
        "paramReasons": [
            "一代 Ace Pro 选 4K 30fps 会自动激活 Active HDR，大晴天蓝天白云和背阴山体都能看清",
            "EV 减 0.3 可守住云层和水面高光细节，画面更有质感不发灰",
            "自然广角既保留开阔感，又能矫正边缘山峰和海平面的弯曲畸变"
        ],
        "menuSteps": [
            {"gesture": "mode", "label": "左右滑动切换模式", "action": "切至【普通录像】"},
            {"gesture": "swipe_up", "label": "底部上滑（拍摄规格）", "action": "选 4K / 30fps、16:9，防抖选【标准】"},
            {"gesture": "swipe_left", "label": "右侧左滑（拍摄参数）", "action": "EV 调至 -0.3，锐度【中】，色彩【标准】"},
            {"gesture": "corner_fov", "label": "点击右下角视角图标", "action": "切换为【自然广角】"},
            {"gesture": "swipe_down", "label": "顶部下滑（快捷菜单）", "action": "开启【网格线】，音频选【降风噪】"}
        ],
        "pitfalls": [
            "一代 Ace Pro 如果切到 4K 60fps 将不会开启 Active HDR，大晴天强光差容易把云层拍成死白",
            "切忌像扫雷一样左右来回快速甩镜头，每个空镜只朝一个方向慢移"
        ],
        "framing": {
            "overlayDefault": "thirds",
            "compositionTitle": "三分法地平线 + 岸边前景层次",
            "tips": [
                "海平面或远山线压在下三分线（拍天空云海）或上三分线（拍清澈湖面），不要正切屏幕正中间",
                "镜头前 1~2 米带入一块礁石、栈道或树枝当前景，立刻告别“游客打卡照”的扁平感"
            ],
            "positionType": "eye_level",
            "positionDesc": "胸前或眼平高度双手稳持，风大时夹紧双肘贴身防抖",
            "movementSteps": [
                "站在观景台或岸边找好前景与远山，先静止不动录 2 秒",
                "身体当轴心，缓慢匀速向右平移或缓缓向前推进 6~8 秒",
                "终点再定格停稳 2 秒结束录制，后期剪辑衔接极顺滑"
            ],
            "gear": ["迷你手柄/短自拍杆", "擦镜布（防强光眩光）"],
            "postTip": "直出色彩已经很通透，如需电影感可在影石 App 微调饱和度 +10、高光 -15。"
        },
        "image": {
            "localPath": "assets/images/scenes/sunny-mountain-lake-video.jpg",
            "alt": "晴天山川湖泊风光参考构图",
            "searchQuery": "mountain lake sunny landscape scenery",
            "fallbackQuery": "mountain lake nature"
        }
    },
    {
        "id": "sunny-landscape-photo",
        "title": "晴天壮丽风光大片",
        "subtitle": "4800万超高像素直出壁纸级风景照",
        "mediaType": "photo",
        "category": "自然山海",
        "lighting": "晴天强光",
        "difficulty": "入门",
        "aliases": ["风景照", "拍风景", "风光照片", "拍照", "壁纸", "山景照片", "海景照片", "晴天拍照"],
        "quickParams": {
            "mode": "HDR 拍照",
            "resolution": "48MP",
            "fps": None,
            "aspectRatio": "4:3",
            "fov": "自然广角",
            "stabilization": "不适用（拍照/固定三脚架）"
        },
        "advancedParams": {
            "exposureMode": "自动 (Auto)",
            "ev": "-0.3",
            "isoMax": "自动",
            "shutter": "自动",
            "whiteBalance": "自动",
            "colorProfile": "鲜艳",
            "filter": "无（或徕卡鲜艳）",
            "sharpness": "中",
            "audio": "无声/不适用",
            "exposurePreset": "不适用",
            "activeHdr": False,
            "facePriority": False,
            "underwaterMode": False,
            "clarityZoom": "拍远山可用 2x（仅 12MP）",
            "extraSwitch": "开启九宫格网格线，JPG 格式直出"
        },
        "paramReasons": [
            "晴天光线极足时选 48MP 可发挥传感器全部解析力，后期放大裁切发朋友圈依然锐利",
            "HDR 拍照会自动合成明暗多张照片，救回亮天空和暗山谷",
            "4:3 画幅视野最大，比 16:9 多保留上下 25% 画面方便后期二次构图"
        ],
        "menuSteps": [
            {"gesture": "mode", "label": "左右滑动切换模式", "action": "切至【HDR 拍照】（若前景有快速移动人群改用【普通拍照】）"},
            {"gesture": "swipe_up", "label": "底部上滑（拍摄规格）", "action": "选择 48MP（4:3）"},
            {"gesture": "swipe_left", "label": "右侧左滑（拍摄参数）", "action": "EV 设 -0.3，色彩选【鲜艳】或【标准】"},
            {"gesture": "corner_fov", "label": "点击右下角视角图标", "action": "选【自然广角】或【去畸变】"},
            {"gesture": "swipe_down", "label": "顶部下滑（快捷菜单）", "action": "打开【网格线】对齐地平线"}
        ],
        "pitfalls": [
            "使用 HDR 拍照按下快门后需稳住相机 1 秒再放下，否则多帧合成容易出现重影",
            "大风吹动树叶或海浪急涌时，改用【普通拍照】防止动态物体鬼影"
        ],
        "framing": {
            "overlayDefault": "thirds",
            "compositionTitle": "天地三分法 + 视觉焦点落交叉点",
            "tips": [
                "将最显眼的山峰、灯塔、孤树或帆船放在九宫格的任意一个交叉点上",
                "地平线务必紧贴网格横线保持绝对水平，微歪 2° 都会让风光照片失色"
            ],
            "positionType": "eye_level",
            "positionDesc": "双手稳握相机，按下快门瞬间屏息 1 秒防手抖",
            "movementSteps": [
                "先环顾四周找一处干净前景（栏杆外、草丛上、水面边）避开杂乱电线",
                "对齐网格线水平，半秒停稳后轻按顶部快门键",
                "左侧右滑进相册放大检查云层是否过曝，偏亮就再降一档 EV 补拍"
            ],
            "gear": ["擦镜布", "迷你三脚架（可选）"],
            "postTip": "4:3 原片可直接在手机相册裁成 16:9 电影感横图或 3:4 小红书竖图。"
        },
        "image": {
            "localPath": "assets/images/scenes/sunny-landscape-photo.jpg",
            "alt": "晴天壮丽山海风光照片参考",
            "searchQuery": "scenic mountain valley blue sky landscape",
            "fallbackQuery": "landscape mountain sky"
        }
    },
    {
        "id": "sunrise-sunset-video",
        "title": "日出日落黄金时刻",
        "subtitle": "守住橘红晚霞金光，不拍成惨白一片",
        "mediaType": "video",
        "category": "自然山海",
        "lighting": "日出日落",
        "difficulty": "入门",
        "aliases": ["日落", "日出", "夕阳", "晚霞", "黄昏", "落日", "橘子海", "黄金时刻", "太阳落山"],
        "quickParams": {
            "mode": "普通录像",
            "resolution": "4K",
            "fps": 30,
            "aspectRatio": "16:9",
            "fov": "自然广角",
            "stabilization": "标准"
        },
        "advancedParams": {
            "exposureMode": "自动 (Auto)",
            "ev": "-0.7",
            "isoMax": "800",
            "shutter": "自动",
            "whiteBalance": "手动 5600K~6000K（锁住暖金色）",
            "colorProfile": "标准",
            "filter": "无（或复古/暖调滤镜）",
            "sharpness": "低",
            "audio": "降风噪",
            "exposurePreset": "无（默认）",
            "activeHdr": True,
            "facePriority": False,
            "underwaterMode": False,
            "clarityZoom": "拍特写红日可双击 2x 变焦",
            "extraSwitch": "开机前务必擦干净镜头"
        },
        "paramReasons": [
            "手动把白平衡锁到 5600K~6000K 是拍橘子海和金光晚霞的灵魂，防止自动白平衡把晚霞纠正成灰白色",
            "EV 压低到 -0.7 让太阳周围霞光呈现浓郁橘红层次，同时让岸边人物和礁石变成高级剪影",
            "4K 30fps 触发 Active HDR，大幅缓解正对太阳时的明暗死黑与死白"
        ],
        "menuSteps": [
            {"gesture": "mode", "label": "左右滑动切换模式", "action": "切至【普通录像】"},
            {"gesture": "swipe_up", "label": "底部上滑（拍摄规格）", "action": "选择 4K / 30fps、16:9，防抖【标准】"},
            {"gesture": "swipe_left", "label": "右侧左滑（拍摄参数）", "action": "EV 调至 -0.7，白平衡手动拉到 5800K，锐度【低】"},
            {"gesture": "double_tap", "label": "可选双击屏幕", "action": "想把夕阳拍大时双击开启【2x 清晰变焦】"}
        ],
        "pitfalls": [
            "镜头只要有一点指纹或油污，正对夕阳就会出现大片发白雾蒙蒙眩光，拍前必擦镜头",
            "拍完日落去拍别的场景时，记得把手动白平衡 5800K 调回【自动】，否则后面室内画面会发黄"
        ],
        "framing": {
            "overlayDefault": "thirds",
            "compositionTitle": "下三分海面反光 + 夕阳落交叉点",
            "tips": [
                "将落日放在左/右上方三分交叉点，让海面金色波光斜向延伸到画面底角",
                "如果太阳太小，直接双击屏幕开启 2x 清晰变焦，落日视觉体积瞬间翻倍"
            ],
            "positionType": "low_angle",
            "positionDesc": "蹲低或将翻转屏微仰，贴近海面/沙滩拍出水面金色光带",
            "movementSteps": [
                "镜头对准夕阳与海面波光，稳住不动录 4 秒氛围空镜",
                "可以缓慢从前景礁石或芒草后方平移露出夕阳（遮挡转场感）",
                "若有人走过画面形成黑色剪影，继续保持机位不动让人物自然走出画面"
            ],
            "gear": ["擦镜布（必备）", "迷你三脚架"],
            "postTip": "落日前后 15 分钟光线变化极快，可以顺手补录一条 10 秒的定机位空镜做片尾。"
        },
        "image": {
            "localPath": "assets/images/scenes/sunrise-sunset-video.jpg",
            "alt": "海边日落黄金时刻晚霞参考构图",
            "searchQuery": "golden sunset ocean horizon reflection",
            "fallbackQuery": "sunset beach orange sky"
        }
    },
    {
        "id": "blue-hour-silhouette-photo",
        "title": "海边蓝调时刻剪影",
        "subtitle": "日落后 20 分钟深蓝紫天空，高级氛围剪影照",
        "mediaType": "photo",
        "category": "自然山海",
        "lighting": "日出日落",
        "difficulty": "进阶",
        "aliases": ["蓝调时刻", "剪影", "日落后", "海边剪影", "傍晚拍照", "深蓝天空", "倒影剪影"],
        "quickParams": {
            "mode": "普通拍照",
            "resolution": "12MP",
            "fps": None,
            "aspectRatio": "4:3",
            "fov": "广角 (Wide)",
            "stabilization": "不适用（拍照/固定三脚架）"
        },
        "advancedParams": {
            "exposureMode": "自动 (Auto)",
            "ev": "-1.0",
            "isoMax": "800",
            "shutter": "自动",
            "whiteBalance": "手动 4200K（强化梦幻深蓝紫）",
            "colorProfile": "标准",
            "filter": "无（或暗调/胶片滤镜）",
            "sharpness": "低",
            "audio": "无声/不适用",
            "exposurePreset": "不适用",
            "activeHdr": False,
            "facePriority": False,
            "underwaterMode": False,
            "clarityZoom": "无需开启",
            "extraSwitch": "关闭人脸优先测光（防止相机强行把剪影提亮）"
        },
        "paramReasons": [
            "日落后光线已暗，选 12MP 启用像素四合一，进光更纯净噪点远低于 48MP",
            "EV 压到 -1.0 且关闭人脸优先测光，人物和树木才会变成轮廓干脆的纯黑剪影",
            "白平衡微冷至 4200K 可放大天际粉紫与深海蓝的电影感冷暖对比"
        ],
        "menuSteps": [
            {"gesture": "mode", "label": "左右滑动切换模式", "action": "切至【普通拍照】"},
            {"gesture": "swipe_up", "label": "底部上滑（拍摄规格）", "action": "选择 12MP（4:3）"},
            {"gesture": "swipe_left", "label": "右侧左滑（拍摄参数）", "action": "EV 调至 -1.0，白平衡 4200K，确认关闭【人脸优先测光】"},
            {"gesture": "corner_fov", "label": "点击右下角视角图标", "action": "选择【广角】收纳大片蓝调天空"}
        ],
        "pitfalls": [
            "拍剪影必须让人物摆出清晰侧脸或张开手臂/牵手动作，正面抱臂站直会拍成一团黑柱子",
            "蓝调时刻只有日落后 15~25 分钟，动作要快，天全黑后天空失去蓝色层次"
        ],
        "framing": {
            "overlayDefault": "center",
            "compositionTitle": "低机位仰拍 + 湿沙滩天空镜像",
            "tips": [
                "蹲到接近沙滩水面位置仰拍，让人物整个上半身完全置身于明亮天空背景内，轮廓不与深色海面重叠",
                "退潮后的湿沙滩像镜子一样能映出晚霞与剪影倒影，尽量贴地拍"
            ],
            "positionType": "low_angle",
            "positionDesc": "机身放低至距地面 20~30cm，把翻转屏翻起 90° 朝上低头看屏构图",
            "movementSteps": [
                "请同行小伙伴站在水线边缘，摆出侧身看海、举手或牵手姿势",
                "贴近湿沙滩向上微仰，把地平线压在画面下 1/3 处",
                "稳住双手连拍 3 张，挑选动作最舒展、轮廓最干净的一张"
            ],
            "gear": ["迷你三脚架", "毛巾（防止机身沾沙）"],
            "postTip": "拍照后在手机略微拉高对比度和黑色色阶，剪影边缘立刻如海报般锋利。"
        },
        "image": {
            "localPath": "assets/images/scenes/blue-hour-silhouette-photo.jpg",
            "alt": "海边蓝调时刻人物剪影参考构图",
            "searchQuery": "twilight blue hour ocean silhouette beach",
            "fallbackQuery": "blue hour sunset silhouette"
        }
    },
    {
        "id": "forest-stream-video",
        "title": "森林溪流与林荫光影",
        "subtitle": "树影明暗反差大也能拍出绿野仙踪通透感",
        "mediaType": "video",
        "category": "自然山海",
        "lighting": "柔和阴天",
        "difficulty": "入门",
        "aliases": ["森林", "树林", "溪流", "山林", "竹林", "公园", "绿野", "林荫道", "小溪"],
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
            "isoMax": "800",
            "shutter": "自动",
            "whiteBalance": "自动",
            "colorProfile": "标准",
            "filter": "无（或清新/胶片滤镜）",
            "sharpness": "低",
            "audio": "立体声",
            "exposurePreset": "无（默认）",
            "activeHdr": True,
            "facePriority": False,
            "underwaterMode": False,
            "clarityZoom": "拍露珠或枝叶细节可双击 2x",
            "extraSwitch": "音频切【立体声】收录流水鸟鸣 ASMR"
        },
        "paramReasons": [
            "树冠缝隙漏下的阳光与阴暗林地反差极大，4K 30fps Active HDR 可同时保住丁达尔光束和青苔细节",
            "林间满屏碎树叶，锐度必须调【低】，否则高锐度会让树叶边缘出现刺眼闪烁锯齿",
            "森林无强风时把音频切回【立体声】，溪水潺潺与鸟鸣能让旅拍视频瞬间有治愈沉浸感"
        ],
        "menuSteps": [
            {"gesture": "mode", "label": "左右滑动切换模式", "action": "切至【普通录像】"},
            {"gesture": "swipe_up", "label": "底部上滑（拍摄规格）", "action": "选 4K / 30fps、16:9，防抖【标准】"},
            {"gesture": "swipe_left", "label": "右侧左滑（拍摄参数）", "action": "锐度调为【低】，EV -0.3，色彩【标准】"},
            {"gesture": "swipe_down", "label": "顶部下滑（快捷菜单）", "action": "音频切换为【立体声】留住鸟鸣溪水声"}
        ],
        "pitfalls": [
            "树林中不要选高锐度，成千上万片细碎树叶叠加电子锐化会导致画质发脆发脏",
            "从阴暗林间走出到明亮草坪时移动放慢，给自动曝光半秒平滑过渡时间"
        ],
        "framing": {
            "overlayDefault": "leading",
            "compositionTitle": "溪流/林间栈道纵向引导线 + 仰拍树冠",
            "tips": [
                "让蜿蜒的小溪或木栈道从画面底部中央延伸向远方，纵深感极强",
                "多拍一段“仰头 45° 穿过树冠看阳光”的慢速仰拍，剪辑时当空镜转场绝美"
            ],
            "positionType": "low_angle",
            "positionDesc": "贴近溪流或木栈道扶手低机位推进，利用蕨类植物擦过画面边缘当前景",
            "movementSteps": [
                "把相机放低至溪流上方约 30cm，先拍 3 秒静谧水流",
                "缓缓向前匀速推进，让两侧树叶或石块从画面边角掠过",
                "结尾缓慢抬头仰向树冠透光处，完成一组森林呼吸感长镜头"
            ],
            "gear": ["短手柄/自拍杆"],
            "postTip": "保留原声流水声作为背景白噪音，配轻柔钢琴/吉他纯音乐效果最佳。"
        },
        "image": {
            "localPath": "assets/images/scenes/forest-stream-video.jpg",
            "alt": "森林溪流与林荫阳光参考构图",
            "searchQuery": "green forest stream sunlight nature path",
            "fallbackQuery": "forest river green trees"
        }
    },
    {
        "id": "snow-mountain-day",
        "title": "雪山与强反光雪景",
        "subtitle": "白雪洁白通透不发灰，蓝天雪顶层次分明",
        "mediaType": "video",
        "category": "自然山海",
        "lighting": "晴天强光",
        "difficulty": "入门",
        "aliases": ["雪山", "下雪", "雪景", "雪地", "冰川", "冬天旅游", "雪拍灰了", "白雪", "东北雪乡"],
        "quickParams": {
            "mode": "普通录像",
            "resolution": "4K",
            "fps": 30,
            "aspectRatio": "16:9",
            "fov": "自然广角",
            "stabilization": "标准"
        },
        "advancedParams": {
            "exposureMode": "自动 (Auto)",
            "ev": "+0.3 ~ +0.7",
            "isoMax": "自动",
            "shutter": "自动",
            "whiteBalance": "自动（若雪面偏蓝可手动 5500K）",
            "colorProfile": "标准",
            "filter": "无",
            "sharpness": "中",
            "audio": "降风噪",
            "exposurePreset": "无（默认）",
            "activeHdr": True,
            "facePriority": True,
            "underwaterMode": False,
            "clarityZoom": "拍远处雪峰细节可双击 2x",
            "extraSwitch": "低温环境不用时将相机揣内衣兜保温"
        },
        "paramReasons": [
            "摄影铁律“白加黑减”：雪地大面积反光会骗过自动测光把白雪拍成脏灰色，必须加 +0.3~+0.7 EV 才洁白",
            "4K 30fps Active HDR 能在加亮雪地的同时压住天空高光，保留云朵纹理",
            "如果画面有人像，打开人脸优先测光防止亮雪背景下脸部发黑"
        ],
        "menuSteps": [
            {"gesture": "mode", "label": "左右滑动切换模式", "action": "切至【普通录像】"},
            {"gesture": "swipe_up", "label": "底部上滑（拍摄规格）", "action": "选 4K / 30fps、16:9，防抖【标准】"},
            {"gesture": "swipe_left", "label": "右侧左滑（拍摄参数）", "action": "EV 调至 +0.3（大晴天满屏雪调 +0.7），按需开【人脸优先测光】"},
            {"gesture": "swipe_down", "label": "顶部下滑（快捷菜单）", "action": "音频切【降风噪】，打开【网格线】"}
        ],
        "pitfalls": [
            "千万别忘加 EV！很多小白雪景回来一看全是灰蒙蒙的，都是因为 EV 停在 0 或负值",
            "零下 10°C 以下电池掉电加快，不拍时放进羽绒服内袋贴身保暖，从室外进暖气房前先装进密封袋防镜头起雾"
        ],
        "framing": {
            "overlayDefault": "thirds",
            "compositionTitle": "冷暖撞色点缀 + 雪峰三分线",
            "tips": [
                "纯白雪景容易单调，把穿红/黄/橙色冲锋衣的人物、木屋或彩旗放在三分交叉点瞬间抓眼",
                "侧光拍摄时雪地表面会有凹凸起伏的细腻阴影质感，比顺光更有立体感"
            ],
            "positionType": "eye_level",
            "positionDesc": "稳定平移展现雪山延绵感，或贴近雪地仰拍踩雪特写",
            "movementSteps": [
                "先找前景（雾凇枝桠、雪地脚印或木栅栏）稳定构图",
                "缓慢水平横移 6 秒，展现雪山宏大尺度",
                "可蹲低贴近雪面拍一段人物从旁走过扬起雪花的近景镜头"
            ],
            "gear": ["备用电池（贴身保温）", "防雾布/擦镜布"],
            "postTip": "如果雪地发蓝偏冷，在影石 App 中把色温稍微往右（暖色）拉 +5 即可恢复洁白。"
        },
        "image": {
            "localPath": "assets/images/scenes/snow-mountain-day.jpg",
            "alt": "晴天雪山与洁白雪景参考构图",
            "searchQuery": "snowy mountain peak blue sky winter landscape",
            "fallbackQuery": "snow mountain winter"
        }
    },
    {
        "id": "grassland-highway-video",
        "title": "草原与绝美公路大片",
        "subtitle": "风吹草低与延伸公路的电影级自由感",
        "mediaType": "video",
        "category": "自然山海",
        "lighting": "晴天强光",
        "difficulty": "入门",
        "aliases": ["草原", "公路", "新疆", "川西", "青海湖", "独库公路", "内蒙古", "自驾公路", "马路大片"],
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
            "colorProfile": "鲜艳",
            "filter": "无（或清新滤镜）",
            "sharpness": "低",
            "audio": "降风噪",
            "exposurePreset": "无（默认）",
            "activeHdr": True,
            "facePriority": False,
            "underwaterMode": False,
            "clarityZoom": "拍远山牛羊可双击 2x",
            "extraSwitch": "草原风极大，必开【降风噪】"
        },
        "paramReasons": [
            "草原多为风大空旷的大晴天，4K 30fps Active HDR 可让大朵白云与翠绿草海同样鲜活",
            "大面积草叶纹理密集，锐度设【低】防止草地闪烁刺眼",
            "色彩选【鲜艳】让草原绿与蓝天对比更治愈，直出即大片"
        ],
        "menuSteps": [
            {"gesture": "mode", "label": "左右滑动切换模式", "action": "切至【普通录像】"},
            {"gesture": "swipe_up", "label": "底部上滑（拍摄规格）", "action": "选 4K / 30fps、16:9，防抖选【高】"},
            {"gesture": "swipe_left", "label": "右侧左滑（拍摄参数）", "action": "色彩选【鲜艳】，EV -0.3，锐度【低】"},
            {"gesture": "swipe_down", "label": "顶部下滑（快捷菜单）", "action": "音频务必切换为【降风噪】"}
        ],
        "pitfalls": [
            "严禁站在有车通行的公路中央长时间摆拍！只能在安全停车区/观景台边缘用长自拍杆伸出取景",
            "高海拔草原紫外线与风都极大，切勿忘记开降风噪否则满视频呼呼风声"
        ],
        "framing": {
            "overlayDefault": "leading",
            "compositionTitle": "公路中线透视引导 + 低机位贴草推进",
            "tips": [
                "让笔直公路从屏幕底边向画面中心远山汇聚，形成强烈电影公路片视觉张力",
                "在草地边把相机压低到离草尖 20cm 高度平推进，风吹草浪就在镜头眼前掠过"
            ],
            "positionType": "low_angle",
            "positionDesc": "安全路肩处低机位俯贴地面，或用自拍杆举高拍开阔草原大视野",
            "movementSteps": [
                "站在公路安全观景台边缘，对准通向远山的公路中线",
                "压低相机贴近路面或草丛，匀速缓慢向前推进 6 秒",
                "也可拍一段车辆从镜头旁安全驶向远方的定机位空镜"
            ],
            "gear": ["隐形自拍杆", "擦镜布"],
            "postTip": "搭配节奏舒缓的民谣或公路摇滚 BGM，把 3 秒远景 + 3 秒草丛低机位切着剪极具质感。"
        },
        "image": {
            "localPath": "assets/images/scenes/grassland-highway-video.jpg",
            "alt": "草原与笔直公路延伸向远山参考构图",
            "searchQuery": "scenic highway grassland mountains road trip",
            "fallbackQuery": "open road mountain grassland"
        }
    },
    {
        "id": "desert-dunes-sunset",
        "title": "沙漠戈壁与沙丘光影",
        "subtitle": "拍出沙脊刀锋般的明暗曲线与大漠孤烟感",
        "mediaType": "photo",
        "category": "自然山海",
        "lighting": "日出日落",
        "difficulty": "入门",
        "aliases": ["沙漠", "沙丘", "戈壁", "鸣沙山", "敦煌", "骆驼", "沙漠拍照", "大漠"],
        "quickParams": {
            "mode": "普通拍照",
            "resolution": "48MP",
            "fps": None,
            "aspectRatio": "4:3",
            "fov": "自然广角",
            "stabilization": "不适用（拍照/固定三脚架）"
        },
        "advancedParams": {
            "exposureMode": "自动 (Auto)",
            "ev": "-0.3",
            "isoMax": "自动",
            "shutter": "自动",
            "whiteBalance": "手动 5800K（凸显金黄大漠质感）",
            "colorProfile": "鲜艳",
            "filter": "无（或徕卡鲜艳）",
            "sharpness": "中",
            "audio": "无声/不适用",
            "exposurePreset": "不适用",
            "activeHdr": False,
            "facePriority": False,
            "underwaterMode": False,
            "clarityZoom": "拍远处驼队可切 12MP 用 2x 清晰变焦",
            "extraSwitch": "沙尘大时切勿开盖换电池或插拔卡"
        },
        "paramReasons": [
            "手动 5800K 白平衡可把苍白黄沙渲染成浓烈高级的沙漠琥珀金",
            "EV -0.3 让沙丘背阴面变深，沙脊线条呈现刀锋般一明一暗的强烈雕塑感",
            "48MP 清晰记录风吹过沙面的每一道细密波纹"
        ],
        "menuSteps": [
            {"gesture": "mode", "label": "左右滑动切换模式", "action": "切至【普通拍照】"},
            {"gesture": "swipe_up", "label": "底部上滑（拍摄规格）", "action": "选择 48MP（4:3）"},
            {"gesture": "swipe_left", "label": "右侧左滑（拍摄参数）", "action": "EV 调至 -0.3，白平衡 5800K，色彩【鲜艳】"},
            {"gesture": "corner_fov", "label": "点击右下角视角图标", "action": "选【自然广角】保沙脊曲线自然"}
        ],
        "pitfalls": [
            "沙漠正午顶光拍出来全是一片平白黄沙毫无层次，一定要选清晨或日落前 1.5 小时的低角度侧光！",
            "细沙极易钻进翻转屏铰链和按键缝，风起时避免反复翻折屏幕，回酒店用气吹清理不要硬擦镜头"
        ],
        "framing": {
            "overlayDefault": "diagonal",
            "compositionTitle": "S 形沙脊对角线 + 渺小人物/驼队点睛",
            "tips": [
                "让蜿蜒的沙脊线从左下角斜穿到右上角，把画面一分为二（一边亮金、一边暗影）",
                "请同行者走到远处沙脊顶上留出剪影，用人物渺小反衬大漠浩瀚"
            ],
            "positionType": "low_angle",
            "positionDesc": "蹲低贴近未踩踏的干净沙纹取景，避开脚印杂乱区域",
            "movementSteps": [
                "避开游客脚印区，寻找一道完整的斜向沙丘脊线",
                "把太阳放在你的左手或右手 90° 侧方，沙丘阴阳面瞬间显现",
                "等待人物或驼队走到沙脊高点剪影处立刻按下快门"
            ],
            "gear": ["镜头气吹（防沙粒刮花）", "密封防沙袋"],
            "postTip": "可顺手拍几张 16:9 电影比例裁切图，极具《沙丘》大片既视感。"
        },
        "image": {
            "localPath": "assets/images/scenes/desert-dunes-sunset.jpg",
            "alt": "沙漠沙丘日落侧光曲线参考构图",
            "searchQuery": "sand dunes desert sunset shadows lines",
            "fallbackQuery": "desert dunes golden light"
        }
    },
    {
        "id": "waterfall-slowmo-video",
        "title": "瀑布溪水飞溅慢动作",
        "subtitle": "4K 120帧 4倍慢放，水花晶莹丝滑震撼",
        "mediaType": "slowmo",
        "category": "自然山海",
        "lighting": "晴天强光",
        "difficulty": "入门",
        "aliases": ["瀑布", "慢动作", "水花", "飞溅", "升格", "喷泉", "跳跃慢动作", "浪花慢放"],
        "quickParams": {
            "mode": "慢动作",
            "resolution": "4K",
            "fps": 120,
            "aspectRatio": "16:9",
            "fov": "广角 (Wide)",
            "stabilization": "标准"
        },
        "advancedParams": {
            "exposureMode": "自动 (Auto)",
            "ev": "-0.3",
            "isoMax": "自动",
            "shutter": "自动（高帧率自动高速快门）",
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
            "extraSwitch": "瀑布水雾大，裸机虽防水但拍前要擦净镜面水滴"
        },
        "paramReasons": [
            "4K 120fps 可在 30fps 时间线上实现 4 倍超清慢动作，把奔腾坠落的每一颗水珠定格在空中",
            "白色瀑布反光极强，EV -0.3 防止白花花的水幕过曝失去层次",
            "慢动作需要充足进光，适合白天户外光线良好时使用"
        ],
        "menuSteps": [
            {"gesture": "mode", "label": "左右滑动切换模式", "action": "切至【慢动作】模式"},
            {"gesture": "swipe_up", "label": "底部上滑（拍摄规格）", "action": "选择 4K / 120fps（4倍慢放），防抖【标准】"},
            {"gesture": "swipe_left", "label": "右侧左滑（拍摄参数）", "action": "EV 调至 -0.3，锐度【中】"},
            {"gesture": "hardware", "label": "物理准备", "action": "擦净镜头表面飞溅的水雾，确认电池盖紧闭"}
        ],
        "pitfalls": [
            "慢动作模式下不录制音频，而且文件体积大，每次拍 5~8 秒（慢放后就是 20~32 秒）足够用了",
            "不要在天黑或深暗树洞里拍 120fps，进光量只有 30fps 的四分之一会满屏噪点"
        ],
        "framing": {
            "overlayDefault": "vertical_safe",
            "compositionTitle": "低机位仰拍倾泻感 + 留足底部水潭溅射",
            "tips": [
                "如果发抖音/小红书，建议把相机竖过来装，或者用广角居中留足瀑布从顶到底的纵深",
                "蹲低靠近瀑布落水潭边缘仰拍，能同时拍到高崖坠落感与腾空水雾"
            ],
            "positionType": "low_angle",
            "positionDesc": "靠近观景台低位微仰，双手稳握如雕塑般不动或极缓上仰",
            "movementSteps": [
                "擦干镜头水雾，对准瀑布与水潭交界处",
                "按快门录制 5~6 秒，期间相机保持静止或极其缓慢地自下而上抬头",
                "人物也可以在前景抛水花或跃起，4倍慢放充满映画感"
            ],
            "gear": ["防水擦镜布", "短手柄"],
            "postTip": "在影石 App 剪辑时可做“前半段 1x 正常速 → 瀑布水花炸开瞬间切 0.25x 慢放”的变速卡点！"
        },
        "image": {
            "localPath": "assets/images/scenes/waterfall-slowmo-video.jpg",
            "alt": "瀑布飞流直下水花慢动作参考构图",
            "searchQuery": "waterfall splashing water nature cliff",
            "fallbackQuery": "waterfall forest water"
        }
    },
    {
        "id": "cherry-blossom-flowers-photo",
        "title": "春日樱花/油菜花海人景",
        "subtitle": "2x 清晰变焦避开路人，花瓣粉嫩通透",
        "mediaType": "photo",
        "category": "季节天气",
        "lighting": "晴天强光",
        "difficulty": "入门",
        "aliases": ["樱花", "赏花", "油菜花", "花海", "春天", "桃花", "郁金香", "拍花", "公园拍照"],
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
            "isoMax": "自动",
            "shutter": "自动",
            "whiteBalance": "自动",
            "colorProfile": "标准",
            "filter": "清新（或无）",
            "sharpness": "低",
            "audio": "无声/不适用",
            "exposurePreset": "不适用",
            "activeHdr": False,
            "facePriority": True,
            "underwaterMode": False,
            "clarityZoom": "强烈推荐：双击屏幕开 2x 清晰变焦！",
            "extraSwitch": "开启人脸优先测光"
        },
        "paramReasons": [
            "赏花景点人山人海，用 12MP + 双击 2x 清晰变焦可瞬间裁掉旁边杂乱游客，制造花枝扑面的空间压缩感",
            "EV +0.3 让粉白樱花和人物皮肤呈现出日系明亮清新的通透感，避免花朵灰暗",
            "去畸变 + 低锐度让人像脸型自然柔和"
        ],
        "menuSteps": [
            {"gesture": "mode", "label": "左右滑动切换模式", "action": "切至【普通拍照】"},
            {"gesture": "swipe_up", "label": "底部上滑（拍摄规格）", "action": "选 12MP（以启用 2x 清晰变焦）"},
            {"gesture": "swipe_left", "label": "右侧左滑（拍摄参数）", "action": "EV 调至 +0.3，锐度【低】，开启【人脸优先测光】"},
            {"gesture": "corner_fov", "label": "点击右下角视角图标", "action": "选【去畸变 (Dewarp)】"},
            {"gesture": "double_tap", "label": "双击屏幕中央", "action": "切换至 2x 清晰变焦，避开周围杂乱人群"}
        ],
        "pitfalls": [
            "不要站远用超广角拍一排人头和光秃树干，走近花枝、低机位仰拍以蓝天和花冠为背景才出片",
            "请文明赏花，不要拉扯花枝，可以用镜头贴近低垂的自然花朵当前景虚化"
        ],
        "framing": {
            "overlayDefault": "frame",
            "compositionTitle": "贴花仰拍蓝天背景 + 花枝前景框架",
            "tips": [
                "让相机离一簇低垂的花朵只有 15cm 做画面边角前景，穿过花缝拍站在后面的人物，层次感秒变微单效果",
                "蹲低仰拍，直接用满屏盛开的樱花和湛蓝天空填满背景，彻底过滤地面游客"
            ],
            "positionType": "low_angle",
            "positionDesc": "蹲低穿过前景花枝微仰拍摄，翻转屏翻起方便低角度构图",
            "movementSteps": [
                "找一枝低垂的花丛，将镜头贴近花瓣边缘做柔美前景框",
                "让被拍者站在花后 1~2 米处微笑回眸或轻嗅花香",
                "双击 2x 清晰变焦定格构图，连拍 2~3 张选最自然表情"
            ],
            "gear": ["短手柄", "浅色穿搭更配花海"],
            "postTip": "可尝试在影石 App 叠加少许日系清新调色，粉白花瓣更柔和。"
        },
        "image": {
            "localPath": "assets/images/scenes/cherry-blossom-flowers-photo.jpg",
            "alt": "春日樱花与晴天蓝天构图参考",
            "searchQuery": "cherry blossom pink flowers spring blue sky",
            "fallbackQuery": "cherry blossoms spring park"
        }
    },
    {
        "id": "autumn-foliage-video",
        "title": "秋日红叶与银杏大道",
        "subtitle": "金黄枫红浓郁治愈，逆光叶片透亮如琉璃",
        "mediaType": "video",
        "category": "季节天气",
        "lighting": "日出日落",
        "difficulty": "入门",
        "aliases": ["红叶", "枫叶", "银杏", "秋天", "秋景", "落叶", "金黄", "森林公园秋天"],
        "quickParams": {
            "mode": "普通录像",
            "resolution": "4K",
            "fps": 30,
            "aspectRatio": "16:9",
            "fov": "自然广角",
            "stabilization": "标准"
        },
        "advancedParams": {
            "exposureMode": "自动 (Auto)",
            "ev": "-0.3",
            "isoMax": "自动",
            "shutter": "自动",
            "whiteBalance": "手动 5500K（让红黄叶更浓郁暖亮）",
            "colorProfile": "鲜艳",
            "filter": "无（或徕卡鲜艳/复古滤镜）",
            "sharpness": "低",
            "audio": "立体声",
            "exposurePreset": "无（默认）",
            "activeHdr": True,
            "facePriority": False,
            "underwaterMode": False,
            "clarityZoom": "拍透光单叶特写可双击 2x",
            "extraSwitch": "立体声留住踩落叶沙沙声"
        },
        "paramReasons": [
            "手动白平衡 5500K + 色彩【鲜艳】让银杏黄与枫叶红饱满浓郁不发淡",
            "斜阳光穿透枫叶反差大，4K 30fps Active HDR 完美呈现逆光红叶的发光通透感",
            "满树密集落叶调低锐度画面才柔顺高级"
        ],
        "menuSteps": [
            {"gesture": "mode", "label": "左右滑动切换模式", "action": "切至【普通录像】"},
            {"gesture": "swipe_up", "label": "底部上滑（拍摄规格）", "action": "选 4K / 30fps、16:9，防抖【标准】"},
            {"gesture": "swipe_left", "label": "右侧左滑（拍摄参数）", "action": "色彩选【鲜艳】，白平衡 5500K，EV -0.3，锐度【低】"},
            {"gesture": "swipe_down", "label": "顶部下滑（快捷菜单）", "action": "音频切【立体声】录制落叶沙沙声"}
        ],
        "pitfalls": [
            "不要挑大中午太阳在头顶时拍红叶，下午 3~5 点低斜阳光打透叶片时才发光通透",
            "拍完记得把 5500K 手动白平衡切回自动"
        ],
        "framing": {
            "overlayDefault": "leading",
            "compositionTitle": "落叶大道纵深引导 + 逆光仰拍金黄树顶",
            "tips": [
                "站在银杏大道中央一侧，让满地金色落叶与两排树干形成通道引导线",
                "贴近地面拍脚踩落叶特写，再缓慢抬头拉升至金黄树冠，转场极其治愈"
            ],
            "positionType": "low_angle",
            "positionDesc": "先低机位贴地拍落叶与脚步，再流畅平推或仰拍树冠",
            "movementSteps": [
                "蹲低镜头离满地银杏叶 20cm，沿着道路向前匀速慢推 5 秒",
                "抬头逆光对准透光的枫叶枝头，双击 2x 清晰变焦拍 4 秒微风摇曳特写",
                "让同伴捧起一把落叶抛向空中（可临时切 4K 60fps 拍慢放镜头）"
            ],
            "gear": ["迷你手柄"],
            "postTip": "保留踩在干落叶上的沙沙原声，比纯配乐更有秋日临场感。"
        },
        "image": {
            "localPath": "assets/images/scenes/autumn-foliage-video.jpg",
            "alt": "秋日金黄银杏与红叶大道参考构图",
            "searchQuery": "autumn golden yellow foliage trees road path",
            "fallbackQuery": "autumn trees red leaves road"
        }
    },
    {
        "id": "foggy-sea-of-clouds",
        "title": "高山云海与晨雾仙境",
        "subtitle": "保住翻涌云海丝绸层次，不拍成一片白雾",
        "mediaType": "video",
        "category": "季节天气",
        "lighting": "日出日落",
        "difficulty": "入门",
        "aliases": ["云海", "晨雾", "大雾", "山顶云海", "黄山", "武功山", "峨眉山", "泰山", "仙境"],
        "quickParams": {
            "mode": "普通录像",
            "resolution": "4K",
            "fps": 30,
            "aspectRatio": "16:9",
            "fov": "自然广角",
            "stabilization": "标准"
        },
        "advancedParams": {
            "exposureMode": "自动 (Auto)",
            "ev": "-0.3",
            "isoMax": "800",
            "shutter": "自动",
            "whiteBalance": "手动 5400K（晨曦微暖不惨白）",
            "colorProfile": "标准",
            "filter": "无",
            "sharpness": "低",
            "audio": "降风噪",
            "exposurePreset": "无（默认）",
            "activeHdr": True,
            "facePriority": False,
            "underwaterMode": False,
            "clarityZoom": "拍云海露出的孤峰可双击 2x",
            "extraSwitch": "高山水汽重，随时检查镜头防雾"
        },
        "paramReasons": [
            "云海极容易过曝变成一片死白，EV -0.3 + 4K 30fps Active HDR 可清晰保留云浪的暗灰与亮白层次",
            "山顶清晨风大，必开降风噪",
            "低锐度让云雾更绵密如丝绸般顺滑"
        ],
        "menuSteps": [
            {"gesture": "mode", "label": "左右滑动切换模式", "action": "切至【普通录像】"},
            {"gesture": "swipe_up", "label": "底部上滑（拍摄规格）", "action": "选 4K / 30fps、16:9，防抖【标准】"},
            {"gesture": "swipe_left", "label": "右侧左滑（拍摄参数）", "action": "EV 调至 -0.3，锐度【低】，白平衡 5400K"},
            {"gesture": "swipe_down", "label": "顶部下滑（快捷菜单）", "action": "音频切【降风噪】，开启【网格线】"}
        ],
        "pitfalls": [
            "山顶气温低湿度大，镜头容易瞬间起一层薄雾，拍每条前都要瞄一眼镜面",
            "云海实时流速其实很慢，除了拍普通视频外强烈建议架起三脚架顺手拍一段延时摄影（场景 #49）！"
        ],
        "framing": {
            "overlayDefault": "thirds",
            "compositionTitle": "暗色山峰前景压角 + 漫无边际云海",
            "tips": [
                "不要只拍白茫茫云层，把山顶松树、栏杆或深色山脊压在画面底部 1/3 做暗前景，瞬间衬托出云海层次",
                "如果云海正从山坳翻滚而出，稳住机位录制 10 秒让观众看清流动"
            ],
            "positionType": "eye_level",
            "positionDesc": "在观景台高处稳持水平横移，或固定在栏杆/三脚架上拍摄",
            "movementSteps": [
                "找一棵松枝或山脊做左下/右下前景锚点",
                "稳稳水平缓移 8 秒扫过翻涌云海与远处露出云层的群峰",
                "有条件的话再架起三脚架切【延时摄影】录 10 分钟云海奔涌"
            ],
            "gear": ["迷你三脚架", "镜头擦镜布"],
            "postTip": "后期可轻微增加“清晰度/去雾”让远处山影轮廓更立体。"
        },
        "image": {
            "localPath": "assets/images/scenes/foggy-sea-of-clouds.jpg",
            "alt": "高山云海与清晨薄雾山峰参考构图",
            "searchQuery": "mountain sea of clouds sunrise mist peaks",
            "fallbackQuery": "foggy mountains clouds sunrise"
        }
    },
    {
        "id": "rainy-street-reflection",
        "title": "雨天城市街道与水洼倒影",
        "subtitle": "利用 Ace Pro 裸机防水，把下雨天拍成王家卫大片",
        "mediaType": "video",
        "category": "季节天气",
        "lighting": "柔和阴天",
        "difficulty": "进阶",
        "aliases": ["下雨", "雨天", "雨水", "倒影", "水洼", "雨景", "撑伞", "旅游下雨怎么办"],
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
            "isoMax": "1600",
            "shutter": "自动",
            "whiteBalance": "手动 4600K（清冷雨天电影色调）",
            "colorProfile": "标准",
            "filter": "暗调 / 城市（或徕卡单色）",
            "sharpness": "低",
            "audio": "立体声",
            "exposurePreset": "防闪烁",
            "activeHdr": True,
            "facePriority": False,
            "underwaterMode": False,
            "clarityZoom": "无需开启",
            "extraSwitch": "确认电池盖与 USB 盖锁死（裸机防雨）；天黑后改切纯净夜景"
        },
        "paramReasons": [
            "Ace Pro 裸机 10 米防水，下雨天别人收相机时正是你拍惊艳大片的好机会！",
            "白平衡偏冷至 4600K + EV -0.3 让湿漉漉的柏油路和霓虹倒影充满清冷电影质感",
            "立体声保留雨滴打在伞面和地面的滴答声，氛围感直接封神"
        ],
        "menuSteps": [
            {"gesture": "hardware", "label": "硬件防水检查", "action": "确认电池盖和接口盖完全锁死，无橙色露出"},
            {"gesture": "mode", "label": "左右滑动切换模式", "action": "白天选【普通录像】；傍晚天黑立刻切【纯净夜景】"},
            {"gesture": "swipe_up", "label": "底部上滑（拍摄规格）", "action": "选 4K / 30fps、16:9，防抖【标准】"},
            {"gesture": "swipe_left", "label": "右侧左滑（拍摄参数）", "action": "EV -0.3，白平衡 4600K，曝光预设选【防闪烁】"},
            {"gesture": "swipe_down", "label": "顶部下滑（快捷菜单）", "action": "音频切【立体声】收雨声"}
        ],
        "pitfalls": [
            "千万不要让雨滴长时间挂在镜头正中间导致画面糊掉，尽量站在屋檐或雨伞下伸出镜头，并随时吹掉/擦掉水珠",
            "傍晚暗光雨夜别留恋普通录像，马上切【纯净夜景 (PureVideo)】才够纯净"
        ],
        "framing": {
            "overlayDefault": "center",
            "compositionTitle": "极低贴水镜面对称 + 透明雨伞前景",
            "tips": [
                "把相机倒过来拿（镜头贴近地面水洼仅 5cm！），水里的建筑、招牌和行人倒影立刻成为大片主角",
                "买一把透明雨伞当道具，水珠挂在伞面上作为前景拍街景非常出片"
            ],
            "positionType": "low_angle",
            "positionDesc": "蹲低倒持相机让镜头紧贴水洼表面，翻转屏朝上轻松看清倒影",
            "movementSteps": [
                "在街道找一滩能映出招牌或建筑的大水洼",
                "将镜头放低至离水面 5~10cm，先定拍雨滴在水面激起的涟漪 4 秒",
                "慢慢抬升镜头从水面倒影平滑过渡到真实街道行人，教科书级运镜！"
            ],
            "gear": ["透明雨伞", "吸水擦镜布"],
            "postTip": "倒持拍摄时 Ace Pro 会自动旋转画面方向，无需担心成片倒置。"
        },
        "image": {
            "localPath": "assets/images/scenes/rainy-street-reflection.jpg",
            "alt": "雨天街道水洼倒影与雨伞参考构图",
            "searchQuery": "rainy city street puddle reflection umbrella",
            "fallbackQuery": "rain street reflection night"
        }
    },
    {
        "id": "overcast-cloudy-day",
        "title": "阴天多云灰蒙蒙天气补救",
        "subtitle": "把不好看的白灰天空藏起来，画面依旧高级出彩",
        "mediaType": "video",
        "category": "季节天气",
        "lighting": "柔和阴天",
        "difficulty": "入门",
        "aliases": ["阴天", "多云", "天气不好", "天灰蒙蒙", "没太阳", "阴沉", "拯救废片"],
        "quickParams": {
            "mode": "普通录像",
            "resolution": "4K",
            "fps": 30,
            "aspectRatio": "16:9",
            "fov": "去畸变 (Dewarp)",
            "stabilization": "标准"
        },
        "advancedParams": {
            "exposureMode": "自动 (Auto)",
            "ev": "-0.3",
            "isoMax": "自动",
            "shutter": "自动",
            "whiteBalance": "手动 5400K（给灰冷阴天加一丝暖意）",
            "colorProfile": "鲜艳",
            "filter": "徕卡鲜艳 / 复古 / 胶片（按风格选）",
            "sharpness": "低",
            "audio": "降风噪",
            "exposurePreset": "无（默认）",
            "activeHdr": True,
            "facePriority": True,
            "underwaterMode": False,
            "clarityZoom": "强烈推荐 2x 清晰变焦拍中近景细节！",
            "extraSwitch": "构图少拍天空，多拍色彩丰富的建筑/人文/人像"
        },
        "paramReasons": [
            "阴天光线极其柔和没有丑陋的脸部阴影，其实是拍人像和色彩细节的绝佳天然柔光箱！",
            "选【鲜艳】或内置复古/徕卡滤镜 + 5400K 暖色微调，立刻告别惨淡灰蒙感",
            "用去畸变 + 2x 变焦聚焦局部建筑、小店招牌、鲜花和人物，把难看的白灰天空排在画外"
        ],
        "menuSteps": [
            {"gesture": "mode", "label": "左右滑动切换模式", "action": "切至【普通录像】"},
            {"gesture": "swipe_up", "label": "底部上滑（拍摄规格）", "action": "选 4K / 30fps、16:9，防抖【标准】"},
            {"gesture": "swipe_left", "label": "右侧左滑（拍摄参数）", "action": "色彩选【鲜艳】或加【徕卡/复古滤镜】，EV -0.3，白平衡 5400K"},
            {"gesture": "corner_fov", "label": "点击右下角视角图标", "action": "选【去畸变】，必要时双击屏幕开 2x 避开天空"}
        ],
        "pitfalls": [
            "阴天最大的错就是抬头拍大面积死白天空！天空占比一定控制在画面 1/5 以内甚至完全不拍天",
            "不要死磕纯风景大远景，转而拍人文街景、门窗细节、彩色招牌、人物近景效果立竿见影"
        ],
        "framing": {
            "overlayDefault": "frame",
            "compositionTitle": "避开白灰天空 + 色彩主体/局部细节构图",
            "tips": [
                "压低镜头角度多拍地面石板路、水面倒影、彩色墙面、咖啡店橱窗和街头行人",
                "利用门框、桥洞或树枝遮挡上方灰白天际，画面立刻紧凑高级"
            ],
            "positionType": "eye_level",
            "positionDesc": "平视或略俯拍，多用中近景和 2x 清晰变焦捕捉局部故事感",
            "movementSteps": [
                "寻找街道上色彩鲜艳的元素（红墙、黄车、彩招牌、人物亮色穿搭）",
                "略微压低镜头减少天空入镜比例",
                "缓慢水平横移或缓慢拉近拍摄局部特写，搭配滤镜立刻有杂志质感"
            ],
            "gear": ["迷你手柄"],
            "postTip": "阴天素材非常适合套用影石 App 里的电影青橙或黑白人文滤镜，质感秒变大片。"
        },
        "image": {
            "localPath": "assets/images/scenes/overcast-cloudy-day.jpg",
            "alt": "阴天柔和光线彩色街景避天构图参考",
            "searchQuery": "colorful street alley overcast moody travel",
            "fallbackQuery": "european old street colorful houses"
        }
    },
    {
        "id": "city-landmark-architecture-photo",
        "title": "晴天城市地标与高楼建筑",
        "subtitle": "去畸变横平竖直不歪楼，48MP 建筑美学",
        "mediaType": "photo",
        "category": "城市人文",
        "lighting": "晴天强光",
        "difficulty": "入门",
        "aliases": ["建筑", "高楼", "地标", "城市建筑", "东方明珠", "大教堂", "拍楼歪了", "对称建筑", "打卡地标"],
        "quickParams": {
            "mode": "普通拍照",
            "resolution": "48MP",
            "fps": None,
            "aspectRatio": "4:3",
            "fov": "去畸变 (Dewarp)",
            "stabilization": "不适用（拍照/固定三脚架）"
        },
        "advancedParams": {
            "exposureMode": "自动 (Auto)",
            "ev": "-0.3",
            "isoMax": "自动",
            "shutter": "自动",
            "whiteBalance": "自动",
            "colorProfile": "标准",
            "filter": "无（或徕卡自然/黑白）",
            "sharpness": "中",
            "audio": "无声/不适用",
            "exposurePreset": "不适用",
            "activeHdr": False,
            "facePriority": False,
            "underwaterMode": False,
            "clarityZoom": "无需开启",
            "extraSwitch": "必开【九宫格网格线】校准垂直建筑边缘"
        },
        "paramReasons": [
            "运动相机广角默认有弧形弯曲，拍建筑必须选【去畸变 (Dewarp)】，大楼线条才会笔直庄重",
            "晴天选 48MP 连远方大楼玻璃幕墙和雕花细节都纤毫毕现",
            "EV -0.3 保住玻璃反光与云层高光细节"
        ],
        "menuSteps": [
            {"gesture": "mode", "label": "左右滑动切换模式", "action": "切至【普通拍照】"},
            {"gesture": "swipe_up", "label": "底部上滑（拍摄规格）", "action": "选择 48MP（4:3）"},
            {"gesture": "corner_fov", "label": "点击右下角视角图标", "action": "务必切换为【去畸变 (Dewarp)】！"},
            {"gesture": "swipe_left", "label": "右侧左滑（拍摄参数）", "action": "EV 调至 -0.3，锐度【中】"},
            {"gesture": "swipe_down", "label": "顶部下滑（快捷菜单）", "action": "开启【网格线】对齐建筑垂直边"}
        ],
        "pitfalls": [
            "千万别用运动广角拍摩天大楼或古建筑，边缘柱子会被拉弯成弧形香蕉楼",
            "如果太靠近大楼硬仰拍导致楼顶向中间汇聚太严重，退后 20 米再拍比例更协调"
        ],
        "framing": {
            "overlayDefault": "center",
            "compositionTitle": "严格中心对称 + 垂直网格线校准",
            "tips": [
                "站在建筑中轴线正前方，让建筑中心严格落在屏幕正中，左右对称极度舒适",
                "想拍超震撼摩天大楼，也可走到楼脚下完全 90° 朝天垂直仰拍，利用楼宇围合出几何天空框"
            ],
            "positionType": "eye_level",
            "positionDesc": "退后找到开阔机位平视对齐网格竖线，或利用广场水池拍对称倒影",
            "movementSteps": [
                "退后到完整容纳建筑顶部且留有呼吸天空的距离",
                "左右移动几步让建筑中轴严格居中，对照九宫格竖线摆平机身",
                "稳持按下快门，顺手拍一张横屏和一张相机竖拿的竖屏备用"
            ],
            "gear": ["擦镜布"],
            "postTip": "手机相册自带“垂直透视矫正”微调 2 秒即可让建筑像移轴镜头般工整。"
        },
        "image": {
            "localPath": "assets/images/scenes/city-landmark-architecture-photo.jpg",
            "alt": "晴天城市地标建筑对称构图参考",
            "searchQuery": "city landmark architecture symmetry blue sky",
            "fallbackQuery": "modern skyscraper architecture city"
        }
    },
    {
        "id": "city-walk-street-video",
        "title": "城市漫步 CityWalk 扫街",
        "subtitle": "自然不晕眩的街头生活感，随走随拍记录旅行",
        "mediaType": "video",
        "category": "城市人文",
        "lighting": "晴天强光",
        "difficulty": "入门",
        "aliases": ["扫街", "citywalk", "逛街", "压马路", "城市漫步", "街头", "旅游记录", "散步视频"],
        "quickParams": {
            "mode": "普通录像",
            "resolution": "4K",
            "fps": 30,
            "aspectRatio": "16:9",
            "fov": "自然广角",
            "stabilization": "标准"
        },
        "advancedParams": {
            "exposureMode": "自动 (Auto)",
            "ev": "-0.3",
            "isoMax": "自动",
            "shutter": "自动",
            "whiteBalance": "自动",
            "colorProfile": "标准",
            "filter": "无（或徕卡自然/城市滤镜）",
            "sharpness": "低",
            "audio": "降风噪",
            "exposurePreset": "无（默认）",
            "activeHdr": True,
            "facePriority": False,
            "underwaterMode": False,
            "clarityZoom": "看到远处特色招牌双击 2x 抓拍",
            "extraSwitch": "可开启【预录制】防错过街头偶发趣事"
        },
        "paramReasons": [
            "城市街道一半太阳一半大楼阴影，4K 30fps Active HDR 防止进出阴影时画面明暗剧烈闪烁",
            "自然广角最接近人眼视角，拍街道建筑和路人既开阔又不变形",
            "标准防抖足以化解步行颠簸，同时保留舒服的散步呼吸节奏"
        ],
        "menuSteps": [
            {"gesture": "mode", "label": "左右滑动切换模式", "action": "切至【普通录像】"},
            {"gesture": "swipe_up", "label": "底部上滑（拍摄规格）", "action": "选 4K / 30fps、16:9，防抖【标准】"},
            {"gesture": "swipe_left", "label": "右侧左滑（拍摄参数）", "action": "EV -0.3，锐度【低】，色彩【标准】或套【徕卡自然】"},
            {"gesture": "corner_fov", "label": "点击右下角视角图标", "action": "选【自然广角】"},
            {"gesture": "swipe_down", "label": "顶部下滑（快捷菜单）", "action": "音频切【降风噪】"}
        ],
        "pitfalls": [
            "不要一按录制就举着走 10 分钟不关，后期根本剪不动！改成每到一个好看街角录 5~8 秒短镜头",
            "走路时脚后跟先着地轻走（“忍者步”），能消除 90% 上下点头的脚步抖动"
        ],
        "framing": {
            "overlayDefault": "leading",
            "compositionTitle": "街道纵深景别组合（远景+中景+特写）",
            "tips": [
                "记住剪辑万能公式：1 条街道大景（交代在哪）+ 1 条路牌/电车/店门 2x 特写 + 1 条行走第一视角",
                "善用十字路口斑马线、树荫、电车轨道作为画面纵深引导线"
            ],
            "positionType": "chest_pov",
            "positionDesc": "胸前手持小手柄或磁吸挂脖，自然低调不打扰路人",
            "movementSteps": [
                "街口定机位拍 5 秒有轨电车或行人穿过斑马线",
                "双手稳持于胸前，采用轻缓步伐匀速向前行走录制 6 秒",
                "发现可爱招牌、路牌或街头艺人在不打扰的前提下双击 2x 补一条 4 秒特写"
            ],
            "gear": ["迷你三脚架手柄", "磁吸挂脖支架（解放双手）"],
            "postTip": "把 8~10 条 5 秒的街头片段拼起来，就能剪出极具电影感的 1 分钟旅行 Vlog。"
        },
        "image": {
            "localPath": "assets/images/scenes/city-walk-street-video.jpg",
            "alt": "城市漫步街道与电车行人参考构图",
            "searchQuery": "city street walk urban sunlight buildings tram",
            "fallbackQuery": "city street sunlight pedestrians"
        }
    },
    {
        "id": "ancient-town-alley-photo",
        "title": "古镇水乡与石板小巷",
        "subtitle": "青砖黛瓦与河道小桥，质感古韵大片",
        "mediaType": "photo",
        "category": "城市人文",
        "lighting": "柔和阴天",
        "difficulty": "入门",
        "aliases": ["古镇", "水乡", "江南", "乌镇", "丽江", "平遥", "凤凰", "老街", "小巷", "胡同"],
        "quickParams": {
            "mode": "普通拍照",
            "resolution": "48MP",
            "fps": None,
            "aspectRatio": "4:3",
            "fov": "去畸变 (Dewarp)",
            "stabilization": "不适用（拍照/固定三脚架）"
        },
        "advancedParams": {
            "exposureMode": "自动 (Auto)",
            "ev": "-0.3",
            "isoMax": "自动",
            "shutter": "自动",
            "whiteBalance": "自动",
            "colorProfile": "标准",
            "filter": "复古 / 徕卡永恒（按喜好选）",
            "sharpness": "中",
            "audio": "无声/不适用",
            "exposurePreset": "不适用",
            "activeHdr": False,
            "facePriority": False,
            "underwaterMode": False,
            "clarityZoom": "拍飞檐牌匾可切 12MP 用 2x",
            "extraSwitch": "开启九宫格网格线"
        },
        "paramReasons": [
            "古镇窄巷两旁全是木门和砖墙，【去畸变】确保古老门廊笔直不弯曲",
            "EV -0.3 压暗些许亮度，凸显青石板的沧桑质感与红灯笼暖光",
            "48MP 清晰捕捉瓦片、木雕花窗和河面波纹"
        ],
        "menuSteps": [
            {"gesture": "mode", "label": "左右滑动切换模式", "action": "切至【普通拍照】"},
            {"gesture": "swipe_up", "label": "底部上滑（拍摄规格）", "action": "选择 48MP（4:3）"},
            {"gesture": "corner_fov", "label": "点击右下角视角图标", "action": "切至【去畸变 (Dewarp)】"},
            {"gesture": "swipe_left", "label": "右侧左滑（拍摄参数）", "action": "EV 调至 -0.3，可尝试套用【复古】或【徕卡】滤镜"}
        ],
        "pitfalls": [
            "热门古镇上午 10 点后全是人头，要么清晨 7~8 点拍空巷晨曦，要么抬头拍屋檐灯笼避开人群",
            "别让大面积惨白阴天占据上方画面，用门洞或飞檐压住顶角"
        ],
        "framing": {
            "overlayDefault": "leading",
            "compositionTitle": "石板深巷引导线 + 拱桥水面倒影框",
            "tips": [
                "站在古巷中轴略偏低位置，让青石板路与两排马头墙向深处聚拢，等一位行人走进深处按下快门",
                "在水乡河岸边低拍石拱桥，桥洞与水面倒影会拼成一个完美的圆环！"
            ],
            "positionType": "low_angle",
            "positionDesc": "贴近河岸栏杆或窄巷低位取景，把桥洞倒影或深巷透视收入框内",
            "movementSteps": [
                "找一座拱桥或挂满灯笼的窄巷，打开网格线摆正水平",
                "等待游船摇橹进入桥洞中央，或等一位撑伞行人走到远方消失点",
                "稳持快门拍摄，横竖各留一张"
            ],
            "gear": ["擦镜布"],
            "postTip": "古镇照片稍微降低一点整体饱和度、保留红灯笼暖色，高级胶片感扑面而来。"
        },
        "image": {
            "localPath": "assets/images/scenes/ancient-town-alley-photo.jpg",
            "alt": "古镇水乡拱桥小巷参考构图",
            "searchQuery": "chinese ancient water town canal bridge alley",
            "fallbackQuery": "historic old town stone alley canal"
        }
    }
]
