# -*- coding: utf-8 -*-
"""50 个 Ace Pro（一代）旅游场景数据 — 第二部分（场景 18–34）"""

SCENES_PART_2 = [
    {
        "id": "temple-palace-cultural",
        "title": "寺庙古建与红墙光影",
        "subtitle": "朱红宫墙、飞檐斗拱与斑驳树影的东方美学",
        "mediaType": "photo",
        "category": "城市人文",
        "lighting": "晴天强光",
        "difficulty": "入门",
        "aliases": ["寺庙", "故宫", "红墙", "古建筑", "宫殿", "道观", "飞檐", "中式建筑", "汉服拍照"],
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
            "whiteBalance": "手动 5400K（让红墙金瓦更温润浓郁）",
            "colorProfile": "鲜艳",
            "filter": "无（或徕卡鲜艳/永恒）",
            "sharpness": "中",
            "audio": "无声/不适用",
            "exposurePreset": "不适用",
            "activeHdr": False,
            "facePriority": False,
            "underwaterMode": False,
            "clarityZoom": "拍檐角脊兽可切 12MP 用 2x",
            "extraSwitch": "顶部下滑关闭【提示音】，尊重宗教场所礼仪"
        },
        "paramReasons": [
            "古建门框与梁柱横平竖直，选【去畸变】才显得庄严大气不歪斜",
            "EV -0.3 让朱红墙面沉稳饱满不过曝，树影打在红墙上的明暗线条清晰动人",
            "进入寺庙随手关闭相机快门提示音，安静文明拍摄"
        ],
        "menuSteps": [
            {"gesture": "swipe_down", "label": "顶部下滑（快捷菜单）", "action": "关闭【系统提示音】，打开【网格线】"},
            {"gesture": "mode", "label": "左右滑动切换模式", "action": "切至【普通拍照】"},
            {"gesture": "swipe_up", "label": "底部上滑（拍摄规格）", "action": "选择 48MP（4:3）"},
            {"gesture": "corner_fov", "label": "点击右下角视角图标", "action": "切至【去畸变 (Dewarp)】"},
            {"gesture": "swipe_left", "label": "右侧左滑（拍摄参数）", "action": "EV 调至 -0.3，色彩【鲜艳】，白平衡 5400K"}
        ],
        "pitfalls": [
            "佛殿内严禁对佛像拍照，请严格遵守景区告示，只在室外院落、红墙、飞檐与回廊取景",
            "拍屋檐时别把大堆电线杆和空调外机框进去，走近微仰以纯蓝天衬托金黄琉璃瓦"
        ],
        "framing": {
            "overlayDefault": "frame",
            "compositionTitle": "朱门窗棂画中画框式构图 + 飞檐切角",
            "tips": [
                "站在大门或月亮门内侧 1 米，用深色门框把外面的宫殿、红墙和蓝天框成一幅画",
                "下午 3~4 点斜阳打在红墙上时，拍半墙树影+半墙暖光最显禅意"
            ],
            "positionType": "eye_level",
            "positionDesc": "借助廊柱、门框对称构图，或贴近红墙沿墙面斜向取景",
            "movementSteps": [
                "找到一扇打开的红漆木门或回廊，利用两侧门框形成对称框架",
                "开启网格线确保门柱绝对垂直",
                "等游人走过门外阳光处或完全空镜瞬间按下快门"
            ],
            "gear": ["擦镜布"],
            "postTip": "穿素白、浅米或新中式服装站在红墙树影旁，人物占画面 1/4 留白极大片。"
        },
        "image": {
            "localPath": "assets/images/scenes/temple-palace-cultural.jpg",
            "alt": "中式古建筑红墙飞檐与光影构图参考",
            "searchQuery": "chinese temple palace red wall architecture roof",
            "fallbackQuery": "forbidden city temple roof red wall"
        }
    },
    {
        "id": "museum-gallery-indoor",
        "title": "博物馆与美术馆室内暗光",
        "subtitle": "消除射灯频闪黑纹，低噪记录绝美文物展品",
        "mediaType": "video",
        "category": "城市人文",
        "lighting": "室内暗光",
        "difficulty": "入门",
        "aliases": ["博物馆", "美术馆", "看展", "文物", "室内暗光", "展厅", "画展", "灯光闪烁", "黑条纹"],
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
            "ev": "-0.3",
            "isoMax": "1600",
            "shutter": "自动",
            "whiteBalance": "自动",
            "colorProfile": "标准",
            "filter": "无",
            "sharpness": "低",
            "audio": "立体声",
            "exposurePreset": "防闪烁",
            "activeHdr": False,
            "facePriority": False,
            "underwaterMode": False,
            "clarityZoom": "拍展柜内文物细节双击 2x 清晰变焦",
            "extraSwitch": "顶部下滑关闭【指示灯】与【提示音】，严禁开补光灯"
        },
        "paramReasons": [
            "博物馆展厅光线极暗且射灯集中，【纯净夜景】4K30 既降噪又能把暗背景压黑、让聚光文物晶莹通透",
            "展厅 LED 射灯常引发频闪黑条纹，曝光预设选【防闪烁】一招根治",
            "防抖选【低】且缓慢平移，大幅减少暗光下电子防抖产生的边缘拖影"
        ],
        "menuSteps": [
            {"gesture": "swipe_down", "label": "顶部下滑（快捷菜单）", "action": "关闭【提示音】和【指示灯】（防玻璃反光+守礼仪）"},
            {"gesture": "mode", "label": "左右滑动切换模式", "action": "暗光展厅切【纯净夜景】；若展厅很亮改切【普通录像】"},
            {"gesture": "swipe_up", "label": "底部上滑（拍摄规格）", "action": "选 4K / 30fps、16:9，防抖选【低】"},
            {"gesture": "swipe_left", "label": "右侧左滑（拍摄参数）", "action": "曝光预设选【防闪烁】，EV -0.3，锐度【低】"},
            {"gesture": "corner_fov", "label": "点击右下角视角图标", "action": "选【去畸变】，近拍展品可双击 2x"}
        ],
        "pitfalls": [
            "绝对不要用自拍杆在博物馆内挥舞（绝大多数场馆禁用自拍杆和闪光灯），直接单手或双手轻握机身拍摄",
            "拍展柜里的文物时最怕把你自己和背后走廊灯光映在玻璃上，记得关掉机身前红灯、稍微斜一点角度或贴近玻璃（不触碰）拍"
        ],
        "framing": {
            "overlayDefault": "center",
            "compositionTitle": "暗黑留白聚光主体 + 极缓横移欣赏",
            "tips": [
                "将文物或画作放在中心或三分点，深暗展柜背景能自然突出主角",
                "机身尽量靠近玻璃（保留 2~3cm 安全距离不碰玻璃）或穿深色衣服，能显著减少玻璃反光"
            ],
            "positionType": "eye_level",
            "positionDesc": "徒手贴近胸前稳持，不带自拍杆，动作极轻极慢",
            "movementSteps": [
                "先站在展柜前找到无反光的斜角机位",
                "双击屏幕开启 2x 清晰变焦，对准文物局部纹饰或全貌",
                "屏气极其缓慢地横移或微幅推进 5 秒，像纪录片一样质感爆棚"
            ],
            "gear": ["擦镜布（禁止带自拍杆入馆）"],
            "postTip": "先拍展品文字说明牌 2 秒再拍文物，回家剪辑时就不会忘记这件国宝叫什么名字！"
        },
        "image": {
            "localPath": "assets/images/scenes/museum-gallery-indoor.jpg",
            "alt": "博物馆暗光聚光文物展厅参考构图",
            "searchQuery": "museum gallery exhibition dark lighting art",
            "fallbackQuery": "art museum gallery interior lighting"
        }
    },
    {
        "id": "neon-city-night-video",
        "title": "霓虹都市夜景扫街",
        "subtitle": "一代 Ace Pro 王牌纯净夜景，暗部干净灯光不炸",
        "mediaType": "video",
        "category": "城市人文",
        "lighting": "夜晚灯光",
        "difficulty": "入门",
        "aliases": ["夜景", "晚上拍", "天黑拍不清", "夜景模糊", "霓虹灯", "城市夜景", "夜晚扫街", "重庆洪崖洞", "外滩夜景"],
        "quickParams": {
            "mode": "纯净夜景 (PureVideo)",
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
            "whiteBalance": "手动 4200K（赛博冷峻）或 自动",
            "colorProfile": "标准",
            "filter": "无（或城市/暗调滤镜）",
            "sharpness": "低",
            "audio": "立体声",
            "exposurePreset": "防闪烁",
            "activeHdr": False,
            "facePriority": False,
            "underwaterMode": False,
            "clarityZoom": "拍高空霓虹招牌可双击 2x",
            "extraSwitch": "开机必擦镜头防路灯拉丝眩光"
        },
        "paramReasons": [
            "这是 Ace Pro 最强杀手锏！切到【纯净夜景】调用 5nm AI 芯片实时降噪，把普通运动相机甩开几条街",
            "EV -0.3 压住刺眼灯箱和车大灯防止变成一团白球，同时保留霓虹饱和色彩",
            "ISO 上限锁在 1600 且锐度调【低】，夜空纯净黑透不长雪花噪点"
        ],
        "menuSteps": [
            {"gesture": "mode", "label": "左右滑动切换模式", "action": "立刻切至【纯净夜景 (PureVideo)】"},
            {"gesture": "swipe_up", "label": "底部上滑（拍摄规格）", "action": "选择 4K / 30fps、16:9，防抖选【标准】"},
            {"gesture": "swipe_left", "label": "右侧左滑（拍摄参数）", "action": "EV 调至 -0.3，ISO 上限 1600，锐度【低】，曝光预设【防闪烁】"},
            {"gesture": "corner_fov", "label": "点击右下角视角图标", "action": "选【广角】或【自然广角】"}
        ],
        "pitfalls": [
            "千万不要在晚上跑步狂晃或急转镜头！暗光快门较慢，剧烈抖动会让防抖产生明显的“路灯重影/拖影果冻”",
            "一代 Ace Pro 纯净夜景最高 4K 30fps；不要为了追求 60fps 切回普通录像，那样夜晚画质会断崖式变差"
        ],
        "framing": {
            "overlayDefault": "leading",
            "compositionTitle": "斑马线与车流纵深引导 + 霓虹上下层次",
            "tips": [
                "站在人行横道一侧或天桥上，让车灯流光和两边霓虹招牌向画面中心聚拢",
                "寻找玻璃橱窗或大理石地面倒影，让霓虹色彩铺满上下半屏"
            ],
            "positionType": "eye_level",
            "positionDesc": "双手稳握小手柄贴紧胸口，以匀速慢步前行，手腕锁死不乱晃",
            "movementSteps": [
                "擦净镜头，站定斑马线或商业街口先固定录 3 秒流动人潮",
                "小碎步慢速平稳向前推进 6 秒，避免左右剧烈摆动",
                "对准绚丽灯牌或楼宇停稳 2 秒再按停止键"
            ],
            "gear": ["迷你三脚架手柄（强烈推荐）", "擦镜布（防灯光眩光）"],
            "postTip": "如果觉得某段夜间行走仍有轻微脚步晃动，站定拍 5 秒空镜+慢推往往比边走边拍高级十倍。"
        },
        "image": {
            "localPath": "assets/images/scenes/neon-city-night-video.jpg",
            "alt": "都市霓虹灯夜景街道参考构图",
            "searchQuery": "neon city street night lights cyber urban",
            "fallbackQuery": "tokyo night street neon lights"
        }
    },
    {
        "id": "city-night-landmark-photo",
        "title": "城市灯光地标夜景打卡",
        "subtitle": "12MP 四合一高进光，建筑灯光锐利夜空纯净",
        "mediaType": "photo",
        "category": "城市人文",
        "lighting": "夜晚灯光",
        "difficulty": "入门",
        "aliases": ["夜景拍照", "晚上拍照", "外滩拍照", "夜景照片", "城市灯光照", "晚上拍模糊", "夜拍地标"],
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
            "ev": "-0.3",
            "isoMax": "800",
            "shutter": "自动",
            "whiteBalance": "自动",
            "colorProfile": "标准",
            "filter": "无（或城市/徕卡滤镜）",
            "sharpness": "低",
            "audio": "无声/不适用",
            "exposurePreset": "不适用",
            "activeHdr": False,
            "facePriority": False,
            "underwaterMode": False,
            "clarityZoom": "拍远岸摩天楼可双击 2x",
            "extraSwitch": "建议设 3 秒倒计时防止按快门瞬间的手抖"
        },
        "paramReasons": [
            "夜晚拍照切记选 12MP 而非 48MP！12MP 启用大像素四合一，进光面积翻 4 倍，夜空噪点骤降",
            "去畸变让江岸高楼和古塔灯光笔直挺拔",
            "EV -0.3 守住大厦 LED 屏幕字体和灯光色彩不过曝成白板"
        ],
        "menuSteps": [
            {"gesture": "mode", "label": "左右滑动切换模式", "action": "切至【普通拍照】"},
            {"gesture": "swipe_up", "label": "底部上滑（拍摄规格）", "action": "选择 12MP（4:3，夜拍画质优于 48MP）"},
            {"gesture": "corner_fov", "label": "点击右下角视角图标", "action": "选【去畸变 (Dewarp)】防建筑倾斜"},
            {"gesture": "swipe_left", "label": "右侧左滑（拍摄参数）", "action": "EV 调至 -0.3，锐度【低】"}
        ],
        "pitfalls": [
            "夜晚快门速度会变慢，按快门那一下手指稍微一抖整张照片就糊了！尽量把机身靠在江边栏杆、石墩或迷你三脚架上",
            "不要挑凌晨全黑后才拍，最佳夜景时间是天刚黑但还没完全黑透的蓝调末尾（亮灯后前 40 分钟）"
        ],
        "framing": {
            "overlayDefault": "thirds",
            "compositionTitle": "江面倒影对称 + 亮灯天际线压中线",
            "tips": [
                "拍江景/湖景夜景时，把水岸线放在画面正中 50%，上方亮灯建筑与下方水中倒影形成绝美镜面",
                "把机身稳稳压在观景台石栏杆上当天然三脚架，画面锐利度飙升"
            ],
            "positionType": "tripod_fixed",
            "positionDesc": "放置在迷你三脚架上或紧贴江边栏杆稳固支撑，切忌悬空单手随手按",
            "movementSteps": [
                "找一处平稳石墩/栏杆或支起迷你脚架，打开网格线校准水平",
                "擦干镜头指纹，对准倒影与建筑群构图",
                "轻按快门（或开启 3 秒倒计时松开手）确保零抖动成片"
            ],
            "gear": ["迷你三脚架", "擦镜布"],
            "postTip": "可开启 DNG RAW+JPG 格式，方便后期手机 Lightroom 精修高光灯光。"
        },
        "image": {
            "localPath": "assets/images/scenes/city-night-landmark-photo.jpg",
            "alt": "城市江岸灯光地标夜景与倒影参考构图",
            "searchQuery": "city skyline night reflection river lights",
            "fallbackQuery": "city night lights skyline bridge"
        }
    },
    {
        "id": "solo-walking-vlog",
        "title": "单人手持边走边拍 Vlog",
        "subtitle": "翻转屏看自己构图，人脸红润声音清晰不晕镜",
        "mediaType": "video",
        "category": "人像Vlog",
        "lighting": "晴天强光",
        "difficulty": "入门",
        "aliases": ["vlog", "自拍视频", "边走边拍", "旅拍vlog", "一个人旅游", "口播", "自拍录像", "日常记录"],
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
            "ev": "0",
            "isoMax": "自动",
            "shutter": "自动",
            "whiteBalance": "自动",
            "colorProfile": "标准",
            "filter": "无（或清新滤镜）",
            "sharpness": "低",
            "audio": "指向性收音",
            "exposurePreset": "无（默认）",
            "activeHdr": True,
            "facePriority": True,
            "underwaterMode": False,
            "clarityZoom": "无需开启",
            "extraSwitch": "上翻 180° 触摸屏自拍预览；户外风大时音频改切【降风噪】"
        },
        "paramReasons": [
            "Ace Pro 的 2.4 寸大翻转屏是 Vlog 神器，180° 上翻随时盯着画面绝不切头",
            "4K 30fps Active HDR +【人脸优先测光】让你走在树荫和烈日交替的街道上，脸始终明亮自然",
            "锐度调【低】自带轻微柔肤感，不显毛孔和法令纹；指向性收音突出你说话的人声"
        ],
        "menuSteps": [
            {"gesture": "hardware", "label": "翻转屏幕", "action": "将 2.4 寸触摸屏向上翻转 180° 朝向自己"},
            {"gesture": "mode", "label": "左右滑动切换模式", "action": "切至【普通录像】（如需同步发抖音竖屏可改选【自由比例录像】）"},
            {"gesture": "swipe_up", "label": "底部上滑（拍摄规格）", "action": "选 4K / 30fps、16:9，防抖【标准】"},
            {"gesture": "swipe_left", "label": "右侧左滑（拍摄参数）", "action": "打开【人脸优先测光】，锐度调【低】"},
            {"gesture": "swipe_down", "label": "顶部下滑（快捷菜单）", "action": "安静街道选【指向性收音】，有风立刻切【降风噪】"}
        ],
        "pitfalls": [
            "自拍说话时眼睛要看【镜头】而不是一直盯着旁边的翻转屏，否则成片眼神飘忽像斜视",
            "自拍杆别举得离脸太近（小于 30cm 会把鼻子拉大），伸出 50~70cm 脸小景大最上镜！"
        ],
        "framing": {
            "overlayDefault": "thirds",
            "compositionTitle": "人放三分之一侧 + 留 2/3 展示身后风景",
            "tips": [
                "不要把大脸死死怼在正中间挡住身后名胜古迹！把人放在画面左/右三分线上，另一侧大方展示风景",
                "镜头略高于眼睛 5~10cm 微微俯拍，显脸小、消除双下巴，同时能看清身后街道"
            ],
            "positionType": "selfie_arm",
            "positionDesc": "短自拍杆伸出一臂距离（约 60cm），相机略高于眉毛微俯 10° 朝自己",
            "movementSteps": [
                "打开翻转屏，把自己放在左/右侧三分线，头顶留一指呼吸空间",
                "开口说话前看一眼镜头中心，边慢走边自然分享眼前见闻（每段 10~15 秒）",
                "说完顺手把镜头平稳翻转 180° 拍 5 秒你眼前的风景，衔接极自然！"
            ],
            "gear": ["迷你三脚架/自拍杆（必备）", "无线领夹麦（嘈杂景区进阶可选）"],
            "postTip": "开启语音控制后喊一句“开始录像”，单人旅拍不用手忙脚乱按按钮。"
        },
        "image": {
            "localPath": "assets/images/scenes/solo-walking-vlog.jpg",
            "alt": "单人旅行手持自拍 Vlog 构图参考",
            "searchQuery": "traveler selfie vlog smiling city background",
            "fallbackQuery": "tourist selfie smiling travel street"
        }
    },
    {
        "id": "group-selfie-photo",
        "title": "双人/多人旅游合影自拍",
        "subtitle": "广角全员入镜不胖脸，比耶手势自动倒计时拍",
        "mediaType": "photo",
        "category": "人像Vlog",
        "lighting": "晴天强光",
        "difficulty": "入门",
        "aliases": ["合影", "合照", "双人自拍", "情侣拍照", "全家福", "手势拍照", "多人拍照", "打卡合照"],
        "quickParams": {
            "mode": "普通拍照",
            "resolution": "12MP",
            "fps": None,
            "aspectRatio": "4:3",
            "fov": "自然广角",
            "stabilization": "不适用（拍照/固定三脚架）"
        },
        "advancedParams": {
            "exposureMode": "自动 (Auto)",
            "ev": "+0.3",
            "isoMax": "自动",
            "shutter": "自动",
            "whiteBalance": "自动",
            "colorProfile": "标准",
            "filter": "无（或清新滤镜）",
            "sharpness": "低",
            "audio": "无声/不适用",
            "exposurePreset": "不适用",
            "activeHdr": False,
            "facePriority": True,
            "underwaterMode": False,
            "clarityZoom": "无需开启",
            "extraSwitch": "顶部下滑开启【手势控制】（伸手掌/比耶自动倒计时拍照）"
        },
        "paramReasons": [
            "【自然广角】是多人合照黄金视角：既能轻松装下 4~6 个人和身后地标，又比运动广角明显减轻边角拉伸发胖",
            "开启【手势控制】后把相机放三脚架或举高自拍杆，对着镜头比耶/摊手自动 3 秒倒计时，无需跑回去按快门",
            "EV +0.3 + 低锐度让全员肤色亮白细腻"
        ],
        "menuSteps": [
            {"gesture": "hardware", "label": "翻转屏幕", "action": "上翻 180° 触摸屏让所有人确认站位"},
            {"gesture": "mode", "label": "左右滑动切换模式", "action": "切至【普通拍照】"},
            {"gesture": "swipe_up", "label": "底部上滑（拍摄规格）", "action": "选 12MP（速度快易连拍）或 48MP（光线极好时）"},
            {"gesture": "corner_fov", "label": "点击右下角视角图标", "action": "选【自然广角】避免边上人变形"},
            {"gesture": "swipe_down", "label": "顶部下滑（快捷菜单）", "action": "打开【手势控制】；右侧左滑开【人脸优先测光】、EV +0.3"}
        ],
        "pitfalls": [
            "最容易翻车：站在最左右两侧的小伙伴被广角边缘拉变形！记得大家往中间靠拢，人物整体占画面中间 70% 区域",
            "举自拍杆拿相机的人千万别紧贴镜头，否则他的脸会比后面的人大两倍，手臂尽量伸直或改用三脚架放远拍"
        ],
        "framing": {
            "overlayDefault": "center",
            "compositionTitle": "人物居中微聚合 + 顶部留足建筑景深",
            "tips": [
                "所有人头顶保持高低错落，尽量聚在画面中下部 70% 安全区内，把左右两角留给风景",
                "自拍杆举高到比最高的人头顶高出 20cm 向下微俯拍，每个人都能显脸小且不挡彼此"
            ],
            "positionType": "selfie_arm",
            "positionDesc": "自拍杆伸出约 80cm 举高微俯，或架在 1.5 米外三脚架上用比耶手势触发",
            "movementSteps": [
                "确认大家都能在翻转屏看到完整身形且没被边缘拉伸",
                "举起手掌或比耶触发【手势控制】，听倒计时滴声时全员看镜头镜头中心",
                "顺手连拍 2~3 张不同表情，避免有人刚好眨眼"
            ],
            "gear": ["隐形自拍杆", "迷你三脚架"],
            "postTip": "开启【语音控制】喊“拍张照”在远距离比手势更方便！"
        },
        "image": {
            "localPath": "assets/images/scenes/group-selfie-photo.jpg",
            "alt": "朋友双人多人旅游自拍合影参考构图",
            "searchQuery": "happy friends couple travel selfie mountain beach",
            "fallbackQuery": "friends selfie smiling vacation"
        }
    },
    {
        "id": "backlight-portrait-fix",
        "title": "大逆光人像不黑脸",
        "subtitle": "背对烈日/海面发丝发光，脸部依然白净清晰",
        "mediaType": "video",
        "category": "人像Vlog",
        "lighting": "晴天强光",
        "difficulty": "入门",
        "aliases": ["逆光", "脸黑", "背光", "逆光拍人", "太阳在后面", "脸太黑", "发丝光", "人像黑脸"],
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
            "ev": "+0.3",
            "isoMax": "自动",
            "shutter": "自动",
            "whiteBalance": "自动",
            "colorProfile": "标准",
            "filter": "无",
            "sharpness": "低",
            "audio": "降风噪",
            "exposurePreset": "无（默认）",
            "activeHdr": True,
            "facePriority": True,
            "underwaterMode": False,
            "clarityZoom": "半身特写可双击 2x 清晰变焦",
            "extraSwitch": "三大救命组合：4K30 Active HDR + 人脸优先测光 + EV +0.3"
        },
        "paramReasons": [
            "一代 Ace Pro 必须选 4K 30fps（不要选 60fps！）才会自动触发 Active HDR，这是逆光同时救回人脸与蓝天的核心",
            "开启【人脸优先测光】告诉相机别管后面太阳多亮，先按人脸亮度测光！",
            "再补 +0.3 EV 并把锐度降到【低】，肤色通透柔和，头发边缘还能冒出金色发光轮廓"
        ],
        "menuSteps": [
            {"gesture": "mode", "label": "左右滑动切换模式", "action": "切至【普通录像】（拍照逆光请选【HDR 拍照】）"},
            {"gesture": "swipe_up", "label": "底部上滑（拍摄规格）", "action": "务必选 4K / 30fps（触发 Active HDR），防抖【标准】"},
            {"gesture": "swipe_left", "label": "右侧左滑（拍摄参数）", "action": "开启【人脸优先测光】，EV 调至 +0.3，锐度【低】"},
            {"gesture": "hardware", "label": "擦净镜头", "action": "彻底擦掉镜头油污，否则逆光整屏发白起雾"}
        ],
        "pitfalls": [
            "逆光最怕太阳直接大摇大摆照进镜头中心产生灰蒙蒙光斑！请让人物的头部或肩膀稍微遮住一部分太阳，或把太阳放在画面侧上方边缘",
            "切记检查帧率是 30fps 而不是 60fps，一代 Ace Pro 切 60fps 会立刻失去 Active HDR 护体！"
        ],
        "framing": {
            "overlayDefault": "thirds",
            "compositionTitle": "侧逆光 45° 发丝镶金边 + 遮阳避眩光",
            "tips": [
                "让太阳位于人物斜后方 45°（侧逆光），既能打出绝美金色发丝轮廓光，又能避开镜头正面吃光发灰",
                "人物靠近镜头站到三分线上，面朝地面浅色沙滩或浅色墙面可利用天然地面反光给脸部补光！"
            ],
            "positionType": "eye_level",
            "positionDesc": "与人物胸肩齐平，稍微侧身避开太阳直射镜头中心",
            "movementSteps": [
                "让人物站在斜逆光下，微调你的站位直到镜头画面不再灰白起雾",
                "观察屏幕确认人脸亮度自然、背后天空不过度死白",
                "采用缓慢半圆弧形环绕人物移动 5 秒，发丝流光感直接拉满！"
            ],
            "gear": ["擦镜布（逆光必备）", "迷你手柄"],
            "postTip": "如果强逆光下人脸还是略暗，拍摄时尽量让人物离镜头在 1.5 米以内，人脸测光识别最稳。"
        },
        "image": {
            "localPath": "assets/images/scenes/backlight-portrait-fix.jpg",
            "alt": "逆光金色发丝人像微笑构图参考",
            "searchQuery": "backlit portrait sunlight golden hair woman smiling",
            "fallbackQuery": "sunset portrait golden light person"
        }
    },
    {
        "id": "night-market-vlog",
        "title": "夜市烟火气逛吃人像",
        "subtitle": "摊位暖光美食诱人，人物脸亮不噪点满天飞",
        "mediaType": "video",
        "category": "人像Vlog",
        "lighting": "夜晚灯光",
        "difficulty": "入门",
        "aliases": ["夜市", "小吃街", "逛吃", "路边摊", "大排档", "烧烤摊", "晚上逛街", "烟火气"],
        "quickParams": {
            "mode": "纯净夜景 (PureVideo)",
            "resolution": "4K",
            "fps": 30,
            "aspectRatio": "16:9",
            "fov": "广角 (Wide)",
            "stabilization": "标准"
        },
        "advancedParams": {
            "exposureMode": "自动 (Auto)",
            "ev": "0",
            "isoMax": "1600",
            "shutter": "自动",
            "whiteBalance": "手动 4600K（暖而不黄）或 自动",
            "colorProfile": "标准",
            "filter": "无",
            "sharpness": "低",
            "audio": "指向性收音",
            "exposurePreset": "防闪烁",
            "activeHdr": False,
            "facePriority": True,
            "underwaterMode": False,
            "clarityZoom": "拍铁板/摊主翻炒瞬间双击 2x 清晰变焦！",
            "extraSwitch": "180° 翻转屏随时切拍自己和美食"
        },
        "paramReasons": [
            "夜市灯光杂乱且暗处极黑，【纯净夜景】4K30 +【人脸优先测光】保证吃播人像和摊位热气都干净明亮",
            "夜市满街廉价 LED 灯条，曝光预设必须选【防闪烁】防滚屏黑纹",
            "指向性收音在嘈杂人群中更聚焦你和面前滋滋响的美食声音"
        ],
        "menuSteps": [
            {"gesture": "mode", "label": "左右滑动切换模式", "action": "切至【纯净夜景 (PureVideo)】"},
            {"gesture": "swipe_up", "label": "底部上滑（拍摄规格）", "action": "选 4K / 30fps、16:9，防抖【标准】"},
            {"gesture": "swipe_left", "label": "右侧左滑（拍摄参数）", "action": "开【人脸优先测光】，曝光预设【防闪烁】，锐度【低】"},
            {"gesture": "double_tap", "label": "拍食物特写时", "action": "双击屏幕开启 2x 清晰变焦拉近热气腾腾的锅气"}
        ],
        "pitfalls": [
            "夜市人多拥挤不要剧烈甩动相机，每次转头拍不同摊位时停顿半秒再缓慢平移",
            "别背对着摊位大白灯泡拍自己，面向摊位暖光灯让灯光当天然美颜补光灯，脸瞬间亮白！"
        ],
        "framing": {
            "overlayDefault": "thirds",
            "compositionTitle": "借摊位暖灯给脸补光 + 2x 锅气特写穿插",
            "tips": [
                "吃小吃自拍时站到亮灯的摊位斜前方，借摊位顶灯照亮脸庞和手中食物，背后留给虚化模糊的灯海人群",
                "一定要拍 3 秒“双击 2x 镜头凑近铁板翻炒、撒辣椒面、冒热气”的动态特写，整条片子瞬间香出屏幕"
            ],
            "positionType": "selfie_arm",
            "positionDesc": "短手柄手持胸前，自拍时面对摊位灯光，拍美食时靠近并开启 2x 清晰变焦",
            "movementSteps": [
                "入口处先拍 4 秒灯笼灯牌满满的夜市全景交代地点",
                "凑近美食摊位双击 2x 清晰变焦拍 4 秒老板制作美食与升腾热气",
                "面向摊位暖灯上翻屏幕，举起手中美食与自己同框试吃分享口感"
            ],
            "gear": ["迷你三脚架手柄", "纸巾/擦镜布（防油烟）"],
            "postTip": "夜市视频多留 1~2 秒铁板滋滋声、叫卖声原音，剪辑节奏超级鲜活！"
        },
        "image": {
            "localPath": "assets/images/scenes/night-market-vlog.jpg",
            "alt": "热闹夜市灯笼与小吃摊烟火气参考构图",
            "searchQuery": "asian night market street food stalls lights crowd",
            "fallbackQuery": "night market street food lanterns"
        }
    },
    {
        "id": "beach-portrait-photo",
        "title": "海边沙滩阳光人像写真",
        "subtitle": "肤色清透显高大长腿，碧海蓝天夏日胶片感",
        "mediaType": "photo",
        "category": "人像Vlog",
        "lighting": "晴天强光",
        "difficulty": "入门",
        "aliases": ["海边人像", "沙滩拍照", "海边拍照", "三亚拍照", "海岛写真", "拍大长腿", "海边写真"],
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
            "clarityZoom": "拍半身特写可切 12MP 用 2x",
            "extraSwitch": "开启九宫格网格线对齐海平线"
        },
        "paramReasons": [
            "沙滩和大海反射光极强，开启【人脸优先测光】+ EV +0.3 保证人物皮肤白皙明亮不发黑",
            "【自然广角】略带一点点修长透视感，贴低机位拍全身照秒出大长腿，又不会像超广角把人拉变型",
            "锐度调【低】让皮肤和海浪过渡柔美清新"
        ],
        "menuSteps": [
            {"gesture": "mode", "label": "左右滑动切换模式", "action": "切至【普通拍照】（抓拍奔跑/扬发改切【连拍】）"},
            {"gesture": "swipe_up", "label": "底部上滑（拍摄规格）", "action": "选 48MP（4:3，方便后期裁竖图）"},
            {"gesture": "corner_fov", "label": "点击右下角视角图标", "action": "选【自然广角】"},
            {"gesture": "swipe_left", "label": "右侧左滑（拍摄参数）", "action": "开【人脸优先测光】，EV +0.3，锐度【低】"}
        ],
        "pitfalls": [
            "海边拍人最忌讳把海平线正好“切在人物脖子或头顶”！请蹲低让海平线落在人物腰部以下，头顶完全衬托在干净蓝天里",
            "大中午 12 点太阳在头顶会把眼窝拍成熊猫黑眼圈，最佳海边人像时间是上午 9~10 点或下午 4~6 点"
        ],
        "framing": {
            "overlayDefault": "thirds",
            "compositionTitle": "脚贴底边 + 头顶留天 40% 的显高大长腿法",
            "tips": [
                "记牢显高神诀：脚尖靠近画面最底边（留一点点沙滩），头顶上方留出 40% 蓝天白云，腰部以下全在低机位拉伸区，160 秒变 175！",
                "不要呆站剪刀手，让人物踩浪小跑、提着草帽回头看、或侧坐沙滩看海，连拍抓最松弛瞬间"
            ],
            "positionType": "low_angle",
            "positionDesc": "摄影师蹲低至膝盖或腰部高度微微仰拍，利用自然广角纵向拉长腿部线条",
            "movementSteps": [
                "观察太阳方向，采用 45° 侧顺光打亮面部（人物不刺眼睁不开眼）",
                "蹲低对齐海平面水平线，让人物脚部靠近底部、头部避开海平线切割",
                "人物自然走动回头瞬间连按 3 次快门，成片松弛感十足"
            ],
            "gear": ["草帽/墨镜道具", "防沙防水袋"],
            "postTip": "4:3 横图或竖拿机身拍的 3:4 竖图最适合发小红书和朋友圈九宫格！"
        },
        "image": {
            "localPath": "assets/images/scenes/beach-portrait-photo.jpg",
            "alt": "海边沙滩晴天阳光人像大长腿构图参考",
            "searchQuery": "woman beach summer sunlight ocean hat vacation",
            "fallbackQuery": "beach vacation sunny portrait sea"
        }
    },
    {
        "id": "cafe-window-portrait",
        "title": "咖啡馆窗边氛围感人像",
        "subtitle": "2x 清晰变焦 + 侧逆窗光，拍出文艺电影感",
        "mediaType": "video",
        "category": "人像Vlog",
        "lighting": "室内暗光",
        "difficulty": "入门",
        "aliases": ["咖啡馆", "咖啡店", "下午茶", "室内人像", "文艺拍照", "探店人像", "窗边", "甜品店"],
        "quickParams": {
            "mode": "普通录像",
            "resolution": "4K",
            "fps": 30,
            "aspectRatio": "16:9",
            "fov": "去畸变 (Dewarp)",
            "stabilization": "低"
        },
        "advancedParams": {
            "exposureMode": "自动 (Auto)",
            "ev": "0",
            "isoMax": "800",
            "shutter": "自动",
            "whiteBalance": "自动（想要暖木质复古感可设 5200K）",
            "colorProfile": "标准",
            "filter": "胶片 / 复古 / 徕卡自然（按店面风格）",
            "sharpness": "低",
            "audio": "立体声",
            "exposurePreset": "防闪烁",
            "activeHdr": True,
            "facePriority": True,
            "underwaterMode": False,
            "clarityZoom": "强烈推荐：双击屏幕开 2x 清晰变焦！",
            "extraSwitch": "关闭相机按键提示音，安静不扰邻桌"
        },
        "paramReasons": [
            "咖啡馆空间紧凑且有窗外强光与室内暗影，4K 30fps Active HDR +【人脸优先测光】让窗外街景不过曝、室内人脸明暗柔和",
            "【去畸变 + 2x 清晰变焦】把 16mm 超广角变成类似 32mm 的人文焦段，彻底告别广角畸变，自带微单叙事感",
            "室内暖光射灯多，必开【防闪烁】防条纹"
        ],
        "menuSteps": [
            {"gesture": "mode", "label": "左右滑动切换模式", "action": "切至【普通录像】"},
            {"gesture": "swipe_up", "label": "底部上滑（拍摄规格）", "action": "选 4K / 30fps、16:9，防抖【低】"},
            {"gesture": "corner_fov", "label": "点击右下角视角图标", "action": "选【去畸变】，随后双击屏幕开启【2x 清晰变焦】"},
            {"gesture": "swipe_left", "label": "右侧左滑（拍摄参数）", "action": "开【人脸优先测光】，曝光预设【防闪烁】，锐度【低】"}
        ],
        "pitfalls": [
            "千万别坐到店里最暗的头顶射灯正下方（会在眼眶和鼻梁下投出难看阴影），一定要抢【靠窗位置】利用柔和窗光！",
            "室内拍摄动作要轻缓，不要大幅度晃动镜头"
        ],
        "framing": {
            "overlayDefault": "frame",
            "compositionTitle": "窗边 90° 侧光立体感 + 桌面咖啡杯前景",
            "tips": [
                "让人物侧身坐在大落地窗边，自然窗光从侧方打亮半边脸，另一半自带温柔阴影极显瘦",
                "把相机贴近桌面，用前景的一杯拿铁、鲜花或绿植做边角虚化遮挡，电影镜头语言立刻拉满"
            ],
            "positionType": "eye_level",
            "positionDesc": "坐姿与桌面齐平，将手肘支在桌面上当稳定器，2x 变焦取半身中近景",
            "movementSteps": [
                "把相机轻放桌面或手肘撑桌，用咖啡杯/蛋糕做近景锚点",
                "人物自然端起咖啡浅啜、翻书或转头看向窗外，切忌死盯镜头",
                "缓慢向侧面平移 10cm 或缓缓微推 5 秒，质感宛如文艺片预告"
            ],
            "gear": ["迷你桌面脚架"],
            "postTip": "可补拍一条 3 秒“2x 变焦拍阳光穿过冰美式气泡/拉花”的特写做无缝切镜。"
        },
        "image": {
            "localPath": "assets/images/scenes/cafe-window-portrait.jpg",
            "alt": "咖啡馆窗边自然光喝咖啡人像构图参考",
            "searchQuery": "woman sitting cafe window coffee natural light cozy",
            "fallbackQuery": "coffee shop window sunlight aesthetic"
        }
    },
    {
        "id": "travel-back-view-walk",
        "title": "旅游背影漫步氛围感镜头",
        "subtitle": "4K 60帧后期半速慢放，电影主角走进风景里",
        "mediaType": "video",
        "category": "人像Vlog",
        "lighting": "晴天强光",
        "difficulty": "入门",
        "aliases": ["背影", "跟拍", "氛围感", "慢放", "走路背影", "帮对象拍", "男友视角", "女友视角"],
        "quickParams": {
            "mode": "普通录像",
            "resolution": "4K",
            "fps": 60,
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
            "filter": "无（或胶片滤镜）",
            "sharpness": "低",
            "audio": "降风噪",
            "exposurePreset": "无（默认）",
            "activeHdr": False,
            "facePriority": False,
            "underwaterMode": False,
            "clarityZoom": "无需开启",
            "extraSwitch": "后期在剪辑软件放慢至 0.5x（50%速度），丝滑如电影！"
        },
        "paramReasons": [
            "选 4K 60fps 专门用于后期 0.5 倍慢放！平常走路的发丝飘动、衣角摆动、突然回头微笑，一慢放氛围感瞬间封神",
            "因为主角不直面镜头（或偶尔回眸），EV -0.3 可把大片远景天空和风光拍得极富电影层次",
            "标准防抖配合低机位跟拍，脚步丝滑像上了电动稳定器"
        ],
        "menuSteps": [
            {"gesture": "mode", "label": "左右滑动切换模式", "action": "切至【普通录像】"},
            {"gesture": "swipe_up", "label": "底部上滑（拍摄规格）", "action": "选择 4K / 60fps（专供后期 0.5x 慢放）、16:9，防抖【标准】"},
            {"gesture": "swipe_left", "label": "右侧左滑（拍摄参数）", "action": "EV -0.3，锐度【低】，色彩【标准】"},
            {"gesture": "corner_fov", "label": "点击右下角视角图标", "action": "选【广角】同时囊括背影与两侧恢弘景致"}
        ],
        "pitfalls": [
            "跟拍时跟得太远人物缩成小黑点就没感觉了，保持在人物身后 1.5~2 米匀速同步走最舒服",
            "注意一代 Ace Pro 选 4K 60fps 时没有 Active HDR，如果正对极强太阳大逆光建议改用 4K 30fps"
        ],
        "framing": {
            "overlayDefault": "leading",
            "compositionTitle": "居中背影引导视觉 + 惊喜回眸瞬间",
            "tips": [
                "将人物背影稳稳锁定在画面正中央，两侧道路、海滩、古巷或树林自然向人物聚拢，代入感极强",
                "走到第 4 秒时喊一声名字，人物自然回头一笑并继续往前走，剪辑时在回头那半秒做 0.5x 慢动作绝杀！"
            ],
            "positionType": "low_angle",
            "positionDesc": "相机放低至腰部高度向前跟拍，能拍出身材修长感与前方开阔风景",
            "movementSteps": [
                "保持在同伴身后 1.5~2 米处，手握短自拍杆放低至腰际",
                "双膝微曲轻步匀速跟随向前走 5 秒，让背影始终稳在屏幕中央",
                "第 5 秒轻喊一声触发自然回眸一笑，继续稳跟 2 秒再停机"
            ],
            "gear": ["短手柄/迷你三脚架"],
            "postTip": "导进影石 App 或剪映，把整段速度调成 0.5x 再配一首温柔治愈 BGM，点赞率超高！"
        },
        "image": {
            "localPath": "assets/images/scenes/travel-back-view-walk.jpg",
            "alt": "旅行者背影漫步迈向绝美风景参考构图",
            "searchQuery": "traveler back view walking scenic path mountain beach",
            "fallbackQuery": "person walking away scenic road nature"
        }
    },
    {
        "id": "vertical-social-reels",
        "title": "抖音/小红书竖屏大片一机两用",
        "subtitle": "自由比例 4:3 先拍后裁，横屏竖屏全都要！",
        "mediaType": "video",
        "category": "人像Vlog",
        "lighting": "晴天强光",
        "difficulty": "入门",
        "aliases": ["竖屏", "抖音", "小红书", "朋友圈视频", "自由比例", "freeframe", "先拍后构图", "9:16", "发短视频"],
        "quickParams": {
            "mode": "自由比例录像 (FreeFrame)",
            "resolution": "4K",
            "fps": 60,
            "aspectRatio": "4:3",
            "fov": "默认（后期自由调整）",
            "stabilization": "后期自由调整 (FreeFrame)"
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
            "activeHdr": False,
            "facePriority": True,
            "underwaterMode": False,
            "clarityZoom": "不适用（后期直接调 FOV）",
            "extraSwitch": "导进影石 App 一键切 9:16 竖屏 / 16:9 横屏 + 360° 水平矫正"
        },
        "paramReasons": [
            "这是 Ace Pro 最省心的黑科技！不用买竖拍转接框，横着正常拿就能录下完整 4:3 超大画面",
            "回家导进手机影石 App，同一条视频既能导 9:16 满屏发抖音/小红书，又能导 16:9 发 B站/留电脑纪念",
            "支持后期免费开启【360° 水平矫正】并自由重选去畸变/自然广角/运动广角，容错率高达 100%"
        ],
        "menuSteps": [
            {"gesture": "mode", "label": "左右滑动切换模式", "action": "切至【自由比例录像 (FreeFrame)】"},
            {"gesture": "swipe_up", "label": "底部上滑（拍摄规格）", "action": "选 4K / 60fps（或省空间选 4K 30fps），画幅自动锁定 4:3"},
            {"gesture": "swipe_left", "label": "右侧左滑（拍摄参数）", "action": "EV -0.3，锐度【低】，拍人开【人脸优先测光】"},
            {"gesture": "swipe_down", "label": "顶部下滑（快捷菜单）", "action": "音频切【降风噪】，开启【网格线】助你把主角放中央"}
        ],
        "pitfalls": [
            "用自由比例拍摄时，相机屏幕看着是偏方的 4:3 画面，因为后期会左右裁掉一点变 9:16 竖屏，所以务必把【人或核心建筑留在屏幕中央 60% 区域】，千万别放最左最右边缘！",
            "自由比例视频文件需经过影石 App 或 Insta360 Studio 导出才会应用防抖和比例裁切，直接从内存卡拷贝原文件是没有防抖的"
        ],
        "framing": {
            "overlayDefault": "vertical_safe",
            "compositionTitle": "9:16 中央竖屏安全框构图（拍一次兼顾双端）",
            "tips": [
                "点击上方辅助线切换【9:16 竖屏框】感受一下：拍摄时只要确保主角和主体风景稳稳落在这个中央竖框内，后期怎么裁都不会切掉人物",
                "别站得离地标太近，多留一圈边缘余量给后期防抖和裁切"
            ],
            "positionType": "eye_level",
            "positionDesc": "常规横持相机即可（无需竖拍支架），略微退后半步留足四周裁切余量",
            "movementSteps": [
                "心理默记屏幕中间那块 9:16 竖屏安全区，把主角稳稳罩在正中",
                "无需担心轻微歪斜，平稳推进或跟拍 6~10 秒",
                "连上影石 App 一键选 9:16 比例 + 打开 FlowState 防抖和水平矫正导出！"
            ],
            "gear": ["迷你手柄/自拍杆"],
            "postTip": "自由比例模式文件稍大，建议配 128G 以上内存卡；不想每次都过影石 App 导出时，还是直接横拍普通录像更省事。"
        },
        "image": {
            "localPath": "assets/images/scenes/vertical-social-reels.jpg",
            "alt": "自由比例录像中央 9:16 竖屏安全框构图参考",
            "searchQuery": "scenic travel street tower centered composition",
            "fallbackQuery": "iconic landmark centered travel view"
        }
    },
    {
        "id": "beach-waves-play-video",
        "title": "海边沙滩戏水与踏浪",
        "subtitle": "4K 60帧飞溅浪花超清，裸机防水尽情玩水",
        "mediaType": "video",
        "category": "玩水冰雪",
        "lighting": "晴天强光",
        "difficulty": "入门",
        "aliases": ["海边", "沙滩", "踏浪", "浪花", "玩水", "海浪", "三亚海边", "踩水", "海岛"],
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
            "extraSwitch": "下水前 100% 确认电池盖与 USB 盖锁紧（不露橙色）！"
        },
        "paramReasons": [
            "海浪拍岸和溅起水花速度极快，4K 60fps 既流畅又能后期 0.5x 慢放看清每一滴晶莹水珠",
            "Ace Pro 裸机支持 10 米防水，可直接贴着浪花低角度拍摄，完全不用怕进水",
            "高防抖 + 降风噪完美应对海边大风和奔跑晃动"
        ],
        "menuSteps": [
            {"gesture": "hardware", "label": "防水安全锁检查", "action": "按紧电池盖和充电盖，确认橙色警示条完全隐藏！套上腕带"},
            {"gesture": "mode", "label": "左右滑动切换模式", "action": "切至【普通录像】"},
            {"gesture": "swipe_up", "label": "底部上滑（拍摄规格）", "action": "选 4K / 60fps、16:9，防抖选【高】"},
            {"gesture": "swipe_left", "label": "右侧左滑（拍摄参数）", "action": "EV -0.3，色彩【鲜艳】，开【人脸优先测光】"},
            {"gesture": "swipe_down", "label": "顶部下滑（快捷菜单）", "action": "音频必选【降风噪】"}
        ],
        "pitfalls": [
            "海水有强腐蚀性！海边玩水结束后，【在确认两处盖子紧闭的前提下】立刻用淡水冲洗机身缝隙和镜头并擦干，千万别带着海水直接开盖充电",
            "镜头沾上大水滴会拍出一块模糊圆斑，可以舔一下/沾满海水再快速甩干（水膜效应）或用干净布吸干"
        ],
        "framing": {
            "overlayDefault": "thirds",
            "compositionTitle": "贴近浪花极低机位 + 半入水跃出转场",
            "tips": [
                "把自拍杆倒拿，让相机离湿沙滩和白浪只有 15cm，海浪直接向镜头涌来的压迫感超酷",
                "玩转影石最经典转场：把镜头伸进清澈海水里 1 秒，再猛地提拉出水面拍蓝天海岛，无缝衔接惊艳全场！"
            ],
            "positionType": "low_angle",
            "positionDesc": "短浮力棒或腕带防丢，低角度贴近水线迎着白浪或跟拍踩水奔跑",
            "movementSteps": [
                "系好手腕防丢绳（海浪拍打极易把相机冲进深水找不回！）",
                "压低镜头贴近浅滩泡沫浪花，等待浪潮涌向人物脚踝时跟拍",
                "可尝试把镜头轻浸清水中 2 秒再顺畅向上拉出水面定格人物笑容"
            ],
            "gear": ["浮力手持棒（落水自动浮起！）", "防丢腕带", "淡水冲洗瓶"],
            "postTip": "浅水戏水不需要开水下模式（开了拍空气里的沙滩会偏色），只有完全潜入水中拍水下才开。"
        },
        "image": {
            "localPath": "assets/images/scenes/beach-waves-play-video.jpg",
            "alt": "海边沙滩白浪飞溅戏水参考构图",
            "searchQuery": "tropical beach turquoise ocean waves splash sunny",
            "fallbackQuery": "ocean waves sandy beach sunlight"
        }
    },
    {
        "id": "snorkeling-underwater-video",
        "title": "海岛浮潜拍珊瑚与热带鱼",
        "subtitle": "开启水下模式防畸变，后期还原通透玻璃海",
        "mediaType": "video",
        "category": "玩水冰雪",
        "lighting": "晴天强光",
        "difficulty": "进阶",
        "aliases": ["浮潜", "水下", "海里拍鱼", "珊瑚", "水底", "游泳池", "海底", "海龟", "潜水"],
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
            "audio": "无声/不适用",
            "exposurePreset": "无（默认）",
            "activeHdr": False,
            "facePriority": False,
            "underwaterMode": True,
            "clarityZoom": "无需开启",
            "extraSwitch": "顶部下滑打开【水下模式】+ 开启【锁屏】防止水流误触屏幕！"
        },
        "paramReasons": [
            "入水后一定要开启【水下模式】纠正水折射导致的视角缩小与边缘畸变",
            "水下身体和鱼群都在不停游动，4K 60fps + 高防抖让水下画面丝滑如探索频道纪录片，还能 0.5x 慢放看小鱼",
            "必须打开【锁屏】防误触（水压会疯狂乱点触摸屏），全程改用顶部物理快门键开关录制！"
        ],
        "menuSteps": [
            {"gesture": "hardware", "label": "下水安全准备", "action": "双盖锁紧无橙色；套上浮力棒（裸机限 10 米内浅浮潜，深潜必戴潜水壳）"},
            {"gesture": "mode", "label": "左右滑动切换模式", "action": "切至【普通录像】"},
            {"gesture": "swipe_up", "label": "底部上滑（拍摄规格）", "action": "选 4K / 60fps、16:9，防抖选【高】"},
            {"gesture": "swipe_left", "label": "右侧左滑（拍摄参数）", "action": "EV 调至 -0.3（防白沙和鱼鳞反光过曝）"},
            {"gesture": "swipe_down", "label": "顶部下滑（快捷菜单）", "action": "打开【水下模式】！入水前顺手点击【锁屏】防误触"}
        ],
        "pitfalls": [
            "水下触摸屏基本失灵或被水流乱点！一定要提前调好参数、锁死屏幕，下水后只按顶部实体录制键",
            "千万别忘记上岸后关掉【水下模式】，否则上岸拍地面画面畸变矫正会发怪",
            "尽量不要用双脚扑腾搅起海底泥沙，也严禁踩踏珊瑚！"
        ],
        "framing": {
            "overlayDefault": "thirds",
            "compositionTitle": "水平平拍甚至微仰拍（切忌一直垂直往下拍海底）",
            "tips": [
                "新手水下最大误区是浮在水面垂直向下拍海底，拍出来又平又暗！请把相机伸低与珊瑚/鱼群齐平甚至微微仰拍，把透光的海面波纹也收进来，绝美！",
                "顺着太阳照射方向游动拍摄，阳光打在珊瑚和鱼群身上色彩才会鲜艳"
            ],
            "positionType": "low_angle",
            "positionDesc": "手持浮力棒伸向水下与珊瑚齐平，贴近主体 50~80cm 距离减少浑浊水层",
            "movementSteps": [
                "在水面提前调好参数并锁屏，按顶部实体键开始录像再潜下观察",
                "双手稳持浮力棒，与热带鱼/珊瑚平齐缓慢平行游过（不要乱晃手腕）",
                "遇到海龟或鱼群时放慢漂浮，微仰把透进海水的丁达尔阳光柱一起拍进去"
            ],
            "gear": ["浮力手持棒（必带防沉海！）", "官方防水壳（超过 5~10 米必带）", "防雾片"],
            "postTip": "★ 核心秘籍：上岸连接手机影石 App，一键开启【AquaVision】水下色彩还原，发绿发蓝的水底瞬间变身艳丽马尔代夫！"
        },
        "image": {
            "localPath": "assets/images/scenes/snorkeling-underwater-video.jpg",
            "alt": "海岛浮潜清澈海水珊瑚与热带鱼参考构图",
            "searchQuery": "snorkeling coral reef tropical fish underwater sunlight",
            "fallbackQuery": "underwater coral reef fish blue ocean"
        }
    },
    {
        "id": "deep-diving-case-video",
        "title": "深潜水下探索（配潜水壳）",
        "subtitle": "60米安全防护，水下透光与沉船峭壁大片",
        "mediaType": "video",
        "category": "玩水冰雪",
        "lighting": "室内暗光",
        "difficulty": "进阶",
        "aliases": ["深潜", "水肺潜水", "潜水壳", "自由潜", "海底沉船", "水下摄影", "深海"],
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
            "ev": "0",
            "isoMax": "1600",
            "shutter": "自动",
            "whiteBalance": "自动",
            "colorProfile": "平直 / I-Log",
            "filter": "无",
            "sharpness": "低",
            "audio": "无声/不适用",
            "exposurePreset": "无（默认）",
            "activeHdr": False,
            "facePriority": False,
            "underwaterMode": True,
            "clarityZoom": "无需开启",
            "extraSwitch": "必须装入官方 60m 潜水壳 + 放入防雾插片！"
        },
        "paramReasons": [
            "一代 Ace Pro 裸机极限 10 米，水肺深潜/自由潜（10~60m）必须装配官方潜水壳确保绝对安全且水下光学平面成像更清晰",
            "10 米以下光线衰减明显，选【平直 / I-Log】保留最大色彩宽容度，后期配合 AquaVision 还原红黄色更自然（懒得调色选【标准】即可）",
            "开启水下模式 + 4K 60fps 兼顾丝滑游动和慢放细节"
        ],
        "menuSteps": [
            {"gesture": "hardware", "label": "装入潜水壳", "action": "清理壳内橡胶圈沙粒，塞入 2 片防雾片，锁死潜水壳卡扣，下水前先浅水试漏"},
            {"gesture": "mode", "label": "左右滑动切换模式", "action": "装壳前切至【普通录像】"},
            {"gesture": "swipe_up", "label": "底部上滑（拍摄规格）", "action": "选 4K / 60fps、16:9，防抖【高】"},
            {"gesture": "swipe_left", "label": "右侧左滑（拍摄参数）", "action": "色彩选【标准】（直出省心）或【平直 / I-Log】（进阶调色），ISO 上限 1600"},
            {"gesture": "swipe_down", "label": "顶部下滑（快捷菜单）", "action": "开启【水下模式】；装壳后全程使用顶部与侧面物理按键操作"}
        ],
        "pitfalls": [
            "潜水壳内部温差极易起雾把整潜视频毁掉！装壳前务必在干燥空调房装机并放入全新防雾片",
            "深水超过 15 米后红光几乎完全被吸收，有条件建议挂一支水下补光手电，或者贴近主体在 1 米内拍摄"
        ],
        "framing": {
            "overlayDefault": "leading",
            "compositionTitle": "潜伴剪影仰拍海面光柱 + 贴近礁壁巡航",
            "tips": [
                "拍潜伴时从斜下方仰拍，让潜伴悬停在上方透光的蔚蓝海面光柱前，构图极具史诗电影感",
                "呼吸器呼出气泡时稍微将相机伸向身体前侧方，避免大片气泡冲过镜头遮挡画面"
            ],
            "positionType": "low_angle",
            "positionDesc": "装在双手托架或浮力臂上，保持中性浮力稳定缓慢滑行，切忌手腕乱抖",
            "movementSteps": [
                "调整好中性浮力，呼气平稳后轻按潜水壳顶部快门键",
                "沿着珊瑚墙或潜伴身侧匀速慢移 8~10 秒，镜头朝向与潜伴眼神同向",
                "遇到海面光束时放低机身向上 45° 仰拍上升气泡与阳光"
            ],
            "gear": ["官方 60m 潜水壳（必须）", "防雾插片（必须）", "水下手绳/弹簧失手绳", "水下摄影灯（可选）"],
            "postTip": "潜水完立刻把潜水壳泡在淡水中按压几次按键冲掉盐结晶；视频导入影石 App 开启 AquaVision 还原色彩。"
        },
        "image": {
            "localPath": "assets/images/scenes/deep-diving-case-video.jpg",
            "alt": "水肺深潜海底光柱与潜水员剪影参考构图",
            "searchQuery": "scuba diver underwater deep blue ocean sunbeams",
            "fallbackQuery": "scuba diving blue ocean coral"
        }
    },
    {
        "id": "surfing-paddleboard-video",
        "title": "冲浪/桨板/皮划艇水上运动",
        "subtitle": "大广角乘风破浪，防抖锁死水平面超酷炫",
        "mediaType": "video",
        "category": "玩水冰雪",
        "lighting": "晴天强光",
        "difficulty": "入门",
        "aliases": ["冲浪", "桨板", "sup", "皮划艇", "漂流", "摩托艇", "帆船", "水上运动", "划船"],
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
            "colorProfile": "鲜艳",
            "filter": "无",
            "sharpness": "中",
            "audio": "降风噪",
            "exposurePreset": "抖动模糊改善",
            "activeHdr": False,
            "facePriority": True,
            "underwaterMode": False,
            "clarityZoom": "无需开启",
            "extraSwitch": "建议开启【45°水平矫正】防船板倾斜歪画面；锁死双防水盖！"
        },
        "paramReasons": [
            "【运动广角 (ActionView)】视野极宽，装在桨板板头或咬嘴支架上能同时拍到整个人体动作和扑面浪花",
            "4K 60fps + 高防抖 +【抖动模糊改善】在剧烈颠簸的浪尖和漂流激流中也能保持画面锐利稳如泰山",
            "强水面反光下 EV -0.3 + 色彩鲜艳让大海呈现果冻玻璃蓝"
        ],
        "menuSteps": [
            {"gesture": "hardware", "label": "安全防落水", "action": "确认双防水盖闭合；装在板头底座时必须加系浮力海绵或防丢安全绳"},
            {"gesture": "mode", "label": "左右滑动切换模式", "action": "切至【普通录像】"},
            {"gesture": "swipe_up", "label": "底部上滑（拍摄规格）", "action": "选 4K / 60fps、16:9，防抖选【高】"},
            {"gesture": "corner_fov", "label": "点击右下角视角图标", "action": "选【运动广角 (ActionView)】或【45°水平矫正】"},
            {"gesture": "swipe_left", "label": "右侧左滑（拍摄参数）", "action": "EV -0.3，曝光预设【抖动模糊改善】，顶滑音频选【降风噪】"}
        ],
        "pitfalls": [
            "桨板和冲浪板剧烈落水时，如果只靠粘胶底座不系安全绳，相机一掉进深水就再也捞不回来了！必须配浮力壳或安全绳",
            "漂流或大浪时别忘舔/沾水处理镜头防挂水珠，否则录了一整程满屏大水泡"
        ],
        "framing": {
            "overlayDefault": "diagonal",
            "compositionTitle": "板头朝向自己第三人称 + 船桨破水动感斜线",
            "tips": [
                "将相机固定在桨板/皮划艇最前端朝向自己，你划桨破浪的全身英姿和身后碧海蓝天一起入画，帅到爆！",
                "冲浪可使用咬嘴支架拍第一视角，站起来那一刻的冲刺感无可替代"
            ],
            "positionType": "low_angle",
            "positionDesc": "固定于桨板船头朝人低位仰拍，或佩戴咬嘴/胸带拍破浪第一视角",
            "movementSteps": [
                "上板前固定好机位并在岸边试拍 2 秒确认视角能完整看到全身和船头",
                "下水后按顶部实体录制键（可开启语音控制喊“开始录像”解放双手）",
                "划行中保持船桨切入水面靠近镜头一侧，水花掠过画面张力十足"
            ],
            "gear": ["浮力棒/橙色漂浮保护壳", "粘胶冲浪底座+安全绳", "防水擦镜布"],
            "postTip": "落水瞬间和起乘冲浪的 2 秒可以剪成 0.5x 慢动作，冲击力瞬间翻倍！"
        },
        "image": {
            "localPath": "assets/images/scenes/surfing-paddleboard-video.jpg",
            "alt": "海面冲浪与桨板水上运动大广角参考构图",
            "searchQuery": "surfing paddleboard ocean wave action sunny",
            "fallbackQuery": "paddleboarding turquoise sea sunny"
        }
    },
    {
        "id": "skiing-snowboard-pov",
        "title": "滑雪单板/双板第一视角",
        "subtitle": "速度感拉满不发灰，低温稳录粉雪飞扬",
        "mediaType": "video",
        "category": "玩水冰雪",
        "lighting": "晴天强光",
        "difficulty": "入门",
        "aliases": ["滑雪", "单板", "双板", "雪场", "崇礼", "新疆滑雪", "北海道滑雪", "滑冰", "粉雪"],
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
            "ev": "+0.3",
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
            "extraSwitch": "雪场零下低温：不滑时塞进内衣兜保温！语音控制戴手套直接喊拍"
        },
        "paramReasons": [
            "雪地大面积白反光必须加【EV +0.3】才不会把白雪拍成脏灰色",
            "4K 60fps +【运动广角 (ActionView)】+ 高防抖 +【抖动模糊改善】赋予滑行极限速度张力，压弯搓雪慢放超燃",
            "高速滑行呼啸风声极大，必开【降风噪】"
        ],
        "menuSteps": [
            {"gesture": "mode", "label": "左右滑动切换模式", "action": "切至【普通录像】（想要滑行自拍横竖通吃可切【自由比例 4K60】）"},
            {"gesture": "swipe_up", "label": "底部上滑（拍摄规格）", "action": "选 4K / 60fps、16:9，防抖选【高】"},
            {"gesture": "corner_fov", "label": "点击右下角视角图标", "action": "选【运动广角 (ActionView)】"},
            {"gesture": "swipe_left", "label": "右侧左滑（拍摄参数）", "action": "EV 调至 +0.3，曝光预设选【抖动模糊改善】"},
            {"gesture": "swipe_down", "label": "顶部下滑（快捷菜单）", "action": "音频选【降风噪】，开启【语音控制】免摘手套操作"}
        ],
        "pitfalls": [
            "零下 15~25°C 严寒下，哪怕是耐寒电池挂在头盔外面吹半小时也会掉电极快！坐缆车或休息时把相机摘下来塞进贴身保暖兜",
            "头盔第一视角如果角度压得太低，全程只能看见自己的雪板尖看不到远山，安装时把镜头比平视略微抬高 10°！"
        ],
        "framing": {
            "overlayDefault": "leading",
            "compositionTitle": "头盔/胸带速度第一视角 + 压低杆跟拍雪伴扬雪",
            "tips": [
                "帮朋友跟拍最帅机位：手持自拍杆贴近雪面低角度跟在朋友斜后方 2 米，朋友换刃刻滑时喷起漫天雪雾扑向镜头，直接炸裂朋友圈！",
                "第一视角装胸带比头盔更有贴地速度感，同时能把雪杖或雪板前端收入下边缘增加代入感"
            ],
            "positionType": "chest_pov",
            "positionDesc": "胸带/头盔第一视角（镜头微抬看远山），或手持隐形自拍杆贴雪面低角度跟拍",
            "movementSteps": [
                "出发前在雪道顶开机预检角度，确保雪道前方与远方山脉尽收眼底",
                "按一下物理快门（开启熄屏快拍一键直录更省电）",
                "滑行刻滑甩雪瞬间保持镜头朝向雪板或同伴，结束滑行及时关机回暖"
            ],
            "gear": ["头盔/胸带支架", "隐形自拍杆+防丢绳", "贴身暖宝宝+备用电池"],
            "postTip": "刻滑扬起大片粉雪的那 1.5 秒剪成 0.5x 慢动作再踩鼓点音乐，堪比红牛官方大片！"
        },
        "image": {
            "localPath": "assets/images/scenes/skiing-snowboard-pov.jpg",
            "alt": "滑雪单双板阳光雪道粉雪飞扬参考构图",
            "searchQuery": "skiing snowboarding powder snow mountain sunny slope",
            "fallbackQuery": "skiing mountain snow sunny winter"
        }
    }
]
