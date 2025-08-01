import comfy.utils
from comfy.sd import load_checkpoint_guess_config
import nodes


class PresetTextSelector:
    presets = {
        "动漫作品独特风格": {
            "成人 Swim 怪诞实验风格": "In the style of Adult Swim animation",
            "法国动画电影 奇幻手绘风格": "In the style of French animated films",
            "宫崎骏风格": "In the style of Hayao Miyazaki",
            "井上雄彦风格": "in the style of Inoue Takehiko",
            "鸟山明《龙珠》风格": "in the style of Akira Toriyama's 'Dragon Ball', iconic characters, high - energy battles",
            "尾田荣一郎《海贼王》风格": "in the style of Eiichiro Oda's 'One Piece', vast world, charming characters",
            "岸本齐史《火影忍者》风格": "in the style of Masashi Kishimoto's 'Naruto', ninja - themed, character - driven",
            "青山刚昌《名侦探柯南》风格": "in the style of Gosho Aoyama's 'Detective Conan', mystery, intelligent characters",
            "荒木飞吕彦《JOJO的奇妙冒险》风格": "Hirohiko Araki's 'JoJo's Bizarre Adventure' style, flamboyant characters, unique powers",
            "谏山创《进击的巨人》风格": "in the style of Hajime Isayama's 'Attack on Titan', dark post - apocalypse, complex characters",
            "许先哲《镖人》风格": "in the style of Xu Xianzhe's 'Blade of the Immortal', detailed history, bold characters",
            "汤浅政明动画风格": "In the style of Masaaki Yuasa's animation",
            "新海诚动画风格": "in the style of Makoto Shinkai, detailed anime",
            "今敏动画风格": "in the style of Satoshi Kon, surreal anime",
            "大友克洋《阿基拉》风格": "in the style of Katsuhiro Otomo, Akira",
            "吉卜力工作室动画风格": "in the style of Studio Ghibli, Hayao Miyazaki anime"
        },
        "游戏风格": {
            "《艾尔登法环》 黑暗幻想艺术风格": "In the style of 'Elden Ring'",
            "《哈迪斯》 流畅手绘卡通风格": "In the style of 'Hades'",
            "《星露谷物语》 温馨像素复古风格": "In the style of 'Stardew Valley'",
            "《空洞骑士》 哥特式手绘风格": "In the style of 'Hollow Knight'",
            "《蔚蓝（Celeste）》 清新像素叙事风格": "In the style of 'Celeste'",
            "《只狼：影逝二度》游戏风格": "In the style of 'Sekiro: Shadows Die Twice' game",
            "《原神》游戏风格": "In the style of 'Genshin Impact' game",
            "《侠盗猎车手》游戏艺术": "in the style of Grand Theft Auto (GTA) game art",
            "《最终幻想》游戏艺术": "in the style of Final Fantasy game art",
            "《塞尔达传说》游戏艺术": "in the style of The Legend of Zelda game art",
            "《我的世界》体素艺术": "in the style of Minecraft, voxel art",
            "《辐射》复古未来主义": "in the style of Fallout, retrofuturism",
            "《生化奇兵》装饰艺术": "in the style of BioShock, Art Deco",
            "《赛博朋克2077》游戏艺术": "in the style of Cyberpunk 2077 game art",
            "《守望先锋》游戏艺术": "in the style of Overwatch game art",
            "《英雄联盟》游戏艺术": "in the style of League of Legends game art"
        },
        "绘画艺术流派风格": {
            "康定斯基抽象风格": "In the style of Kandinsky's abstraction",
            "蒙德里安冷抽象风格": "In the style of Mondrian's cold abstraction",
            "马蒂斯野兽派风格": "In the style of Matisse's Fauvism",
            "夏加尔梦幻风格": "In the style of Chagall",
            "勃鲁盖尔风俗画风格": "In the style of Bruegel's genre paintings",
            "波洛克行动绘画风格": "In the style of Pollock's action painting",
            "罗斯科色域绘画风格": "In the style of Rothko's color field painting",
            "欧普艺术风格": "In the style of Op Art",
            "梵高风格": "in the style of Vincent van Gogh",
            "毕加索立体主义": "in the style of Picasso's cubism",
            "达芬奇风格": "in the style of Leonardo da Vinci",
            "莫奈印象派": "in the style of Monet's impressionism",
            "达利超现实主义": "in the style of Salvador Dalí's surrealism",
            "安迪·沃霍尔波普艺术": "in the style of Andy Warhol's pop art",
            "草间弥生风格": "in the style of Yayoi Kusama, polka dots",
            "葛饰北斋浮世绘": "in the style of Hokusai's ukiyo - e",
            "伦勃朗光影": "in the style of Rembrandt",
            "卡拉瓦乔明暗对照法": "in the style of Caravaggio, chiaroscuro",
            "维米尔风格": "in the style of Vermeer",
            "弗里达·卡罗风格": "in the style of Frida Kahlo",
            "爱德华·蒙克表现主义": "in the style of Edvard Munch's expressionism",
            "古斯塔夫·克里姆特风格": "in the style of Gustav Klimt, golden",
            "杰克逊·波洛克滴画": "in the style of Jackson Pollock's drip painting",
            "马克·罗斯科色域绘画": "in the style of Mark Rothko's color field painting",
            "野兽派": "Fauvism",
            "点画派": "Pointillism",
            "象征主义": "Symbolism",
            "拉斐尔前派": "Pre - Raphaelite style",
            "古典主义": "Classicism",
            "新古典主义": "Neoclassicism",
            "浪漫主义": "Romanticism",
            "现实主义": "Realism",
            "自然主义": "Naturalism",
            "抽象表现主义": "abstract expressionism",
            "未来主义": "futurism",
            "构成主义": "constructivism",
            "至上主义": "suprematism",
            "达达主义": "Dadaism"
        },
        "传统绘画风格与技法": {
            "中国古风民间故事插画风格": "Ancient - style Chinese folk - story illustrations, bright colors, folk - tale scenes, folk - art features",
            "工笔画": "in the style of Chinese gongbi painting",
            "黑白水墨风格": "Black and White Ink Wash Style",
            "彩铅风格": "Colored Pencil Style",
            "水彩画": "watercolor painting",
            "油画": "oil painting",
            "丙烯画": "acrylic painting",
            "版画": "woodblock print",
            "铅笔素描": "pencil sketch",
            "炭笔画": "charcoal drawing",
            "钢笔画": "ink drawing"
        },
        "东方艺术风格": {
            "林风眠风格": "in the style of Lin Fengmian, blend of Chinese and Western art",
            "傅抱石风格": "in the style of Fu Baoshi, free - flowing ink landscapes",
            "潘天寿风格": "in the style of Pan Tianshou, strong compositions, bold ink",
            "东山魁夷风格": "in the style of Higashiyama Kaii, serene Japanese nature paintings",
            "横山大观风格": "in the style of Yokoyama Taikan, innovative Nihonga techniques",
            "竹久梦二风格": "in the style of Takehisa Yumeji, romantic women and landscapes",
            "黑神话：悟空风格": "In the style of 'Black Myth: Wukong', featuring magnificent and detailed Chinese - style fantasy landscapes, powerful and dynamic action - oriented character designs, and strong visual impacts inspired by traditional Chinese mythology"
        },
        "其他艺术与设计风格": {
            "阿尔丰斯·穆夏装饰风格": "In the style of Alphonse Mucha's decorative art",
            "威廉·莫里斯工艺美术风格": "In the style of William Morris' Arts and Crafts",
            "雷·布拉德伯里科幻风格": "In the style of Ray Bradbury's science fiction",
            "未来主义运动风格": "In the style of the Futurist movement",
            "墨西哥弗里达·卡罗风格": "In the style of Frida Kahlo from Mexico",
            "非洲部落艺术风格": "In the style of African tribal art",
            "孟菲斯设计风格": "In the style of Memphis design",
            "新中式风格": "In the style of new Chinese design",
            "北欧极简设计风格": "In the style of Nordic minimalist design",
            "朋克风格": "Punk Style",
            "蒸汽朋克": "steampunk style",
            "柴油朋克": "dieselpunk style",
            "原子朋克": "atompunk style",
            "太阳朋克": "solarpunk style",
            "生物朋克": "biopunk style",
            "洛可可风格": "Rococo style",
            "巴洛克风格": "Baroque style",
            "哥特艺术": "Gothic art style",
            "装饰艺术": "Art Deco style",
            "新艺术运动": "Art Nouveau style",
            "包豪斯": "Bauhaus style",
            "极简主义": "minimalism style",
            "迷幻艺术": "psychedelic art",
            "低多边形艺术": "low poly art",
            "故障艺术": "glitch art",
            "蒸汽波": "vaporwave aesthetic",
            "ASCII艺术": "ASCII art"
        },
        "手工与艺术工艺风格": {
            "黏土动画风格": "Claymation Style",
            "剪纸艺术": "paper cut art",
            "折纸艺术": "origami style",
            "雕塑": "sculpture style",
            "马赛克艺术": "mosaic art",
            "彩色玻璃": "stained glass window style",
            "纹身艺术": "tattoo art style"
        },
        "漫画风格": {
            "黑白漫画": "black and white manga style",
            "少女漫画": "shoujo manga style",
            "少年漫画": "shonen manga style",
            "美国漫画(黄金时代)": "American comic book style (Golden Age)",
            "美国漫画(现代)": "modern American comic book style",
            "欧洲漫画(丁丁历险记)": "bande dessinée style (e.g., The Adventures of Tintin)"
        },
        "街头与公共艺术风格": {
            "涂鸦艺术": "graffiti art, street art",
            "壁画": "mural art"
        },
        "平面设计风格": {
            "宣传海报": "propaganda poster style",
            "复古广告": "vintage advertisement style"
        },
        "专业绘图风格": {
            "技术蓝图": "technical blueprint style",
            "建筑草图": "architectural sketch style"
        },
        "儿童艺术风格": {
            "儿童画": "child's drawing style",
            "蜡笔画": "crayon drawing style"
        }
    }

    @classmethod
    def INPUT_TYPES(s):
        all_styles = []
        for category, styles in s.presets.items():
            for style in styles.keys():
                all_styles.append(f"{category}: {style}")
        return {
            "required": {
                "preset_selection": (all_styles,)
            }
        }

    RETURN_TYPES = ("STRING",)
    FUNCTION = "select_text"

    def select_text(self, preset_selection):
        category, style = preset_selection.split(': ', 1)
        return (self.presets[category][style],)


NODE_CLASS_MAPPINGS = {
    "PresetTextSelector": PresetTextSelector
}

NODE_DISPLAY_NAME_MAPPINGS = {
    "PresetTextSelector": "预设文本选择器（绘画风格）"
}