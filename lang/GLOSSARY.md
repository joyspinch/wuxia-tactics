# 江湖残局 · 术语表 / Glossary

> **AI-translated, needs native-speaker review before launch.**
> 除简体中文（源语言）外，9 种译文均为 AI 翻译，上架前必须请母语译者审校，尤其是武侠术语和人名。

源文件：`lang/zh-Hans.json`（底本）。占位符 `{0}{1}…`、`{a}{b}{start}` 等必须原样保留。检查：`python3 -I ../common/platform/tools/loc.py check lang`。

## 总原则

1. **武侠味优先，规则清楚其次，两者冲突时规则清楚优先。** 招式名、心法名、门派名要有"武功"的味道；规则说明（伤害、击退、内力消耗）必须一眼看懂、术语前后一致。
2. **同一个游戏概念在所有文本里只用一个词。** 例如"架势"在英文里永远是 *Guard*，不能有的地方写 Stance、有的地方写 Block。
3. **简短。** 界面很挤：技能卡、敌情面板、地图节点圆圈都只有几十像素。能用短词就别用长词。
4. **人名音译，绰号/称号意译。** 门派、地名、敌人、招式、心法、兵器意译（取其意象）。
5. **书法印章保留汉字**：标题旁的「残局」、结局的「大胜/败」、成就的「得」「成就」是美术装饰（印章），所有语言都不翻译、不进语言包。窗口标题固定为原名「江湖残局」（窗口在读设置之前创建）。
6. **数字和单位**：伤害、气血等数值照写；"两"（银两单位）在西文里用 *silver*（"40 silver"）。

## 核心术语

| 中文 | zh-Hant | en | ja | ko | ru | de | fr | es | pt-BR |
|---|---|---|---|---|---|---|---|---|---|
| 江湖 | 江湖 | Jianghu | 江湖 | 강호 | Цзянху | Jianghu | Jianghu | Jianghu | Jianghu |
| 江湖残局（游戏名） | 江湖殘局 | Jianghu Endgame | 江湖残局 | 강호잔국 | Цзянху: Эндшпиль | Jianghu: Endspiel | Jianghu : Fin de partie | Jianghu: Final de partida | Jianghu: Final de Jogo |
| 侠客 | 俠客 | hero / wanderer | 侠客 | 협객 | странник | Recke | héros | héroe | herói |
| 门派 | 門派 | sect | 門派 | 문파 | школа | Schule | école | escuela | escola |
| 气血（生命） | 氣血 | HP | 気血 | 기혈 | ОЗ | LP | PV | PV | PV |
| 内力（资源） | 內力 | Qi | 内力 | 내공 | Ци | Qi | Qi | Qi | Qi |
| 架势（护甲，先扣） | 架勢 | Guard | 構え | 자세 | Стойка | Deckung | Garde | Guardia | Guarda |
| 守势（招式：加架势） | 守勢 | Brace | 守勢 | 수세 | Оборона | Abwehr | Parade | Defensa | Defesa |
| 招式 / 招 | 招式 | technique | 技 | 초식 | приём | Technik | technique | técnica | técnica |
| 秘籍（可学招式物件） | 秘笈 | Scroll | 秘伝書 | 비급 | Свиток | Schriftrolle | Parchemin | Pergamino | Pergaminho |
| 兵器 | 兵器 | Weapon | 武器 | 병기 | Оружие | Waffe | Arme | Arma | Arma |
| 心法（被动） | 心法 | Art | 心法 | 심법 | Искусство | Lehre | Art | Arte | Arte |
| 收招（结束回合） | 收招 | End Turn | 手番終了 | 턴 종료 | Конец хода | Zug beenden | Fin du tour | Fin del turno | Fim do turno |
| 出招 | 出招 | act / strike | 出手 | 출수 | ход / удар | Zug | action | acción | ação |
| 夹击 | 夾擊 | Flank | 挟撃 | 협공 | Фланг | Flanke | Prise en tenaille | Flanqueo | Flanco |
| 合击（相邻同伴加成） | 合擊 | Combo | 連携 | 합격 | Связка | Kombo | Combo | Combo | Combo |
| 击退 / 拉近 | 擊退 / 拉近 | Push / Pull | 吹き飛ばし / 引き寄せ | 밀쳐내기 / 끌어당기기 | Отбросить / Притянуть | Stoß / Zug | Repousse / Attire | Empuje / Atrae | Empurra / Puxa |
| 撞击（撞墙撞人伤害） | 撞擊 | Impact | 衝突 | 충돌 | Удар о преграду | Aufprall | Impact | Impacto | Impacto |
| 眩晕（取消出招） | 眩暈 | Stun | 気絶 | 기절 | Оглушение | Betäubung | Étourdi | Aturdido | Atordoado |
| 中毒 / 毒 | 中毒 / 毒 | Poison | 毒 | 중독 | Яд | Gift | Poison | Veneno | Veneno |
| 援军（落点可截） | 援軍 | Reinforcements | 援軍 | 원군 | Подкрепление | Verstärkung | Renforts | Refuerzos | Reforços |
| 久战力竭 | 久戰力竭 | Exhaustion | 疲弊 | 탈진 | Изнурение | Erschöpfung | Épuisement | Agotamiento | Exaustão |
| 喘息（破绽回合） | 喘息 | Catch Breath | 息切れ | 숨 고르기 | Передышка | Verschnaufen | Souffle | Respiro | Fôlego |
| 银两 / 两 | 銀兩 / 兩 | silver | 銀 / 両 | 은자 / 냥 | серебро | Silber | argent | plata | prata |
| 声望 | 聲望 | Renown | 名声 | 명성 | Слава | Ruhm | Renommée | Renombre | Renome |
| 修炼 | 修煉 | Train | 修練 | 수련 | Тренировка | Training | Entraînement | Entrenar | Treinar |
| 遭遇战 / 精英 / 首领 | 遭遇戰 / 精英 / 首領 | Fight / Elite / Boss | 遭遇戦 / 精鋭 / 頭目 | 조우전 / 정예 / 두목 | Бой / Элита / Босс | Kampf / Elite / Boss | Combat / Élite / Boss | Combate / Élite / Jefe | Combate / Elite / Chefe |
| 奇遇 / 集市 / 客栈 | 奇遇 / 集市 / 客棧 | Encounter / Market / Inn | 奇遇 / 市場 / 宿 | 기연 / 시장 / 객잔 | Встреча / Рынок / Постоялый двор | Begegnung / Markt / Herberge | Rencontre / Marché / Auberge | Encuentro / Mercado / Posada | Encontro / Mercado / Estalagem |

### 地图节点缩写（圆圈里，**最多 2 个字符**；西文用大写缩写）

| 中文 | zh-Hant | en | ja | ko | ru | de | fr | es | pt-BR |
|---|---|---|---|---|---|---|---|---|---|
| 战 精 奇 商 憩 首 | 戰 精 奇 商 憩 首 | F E ? $ Z B | 戦 精 奇 商 宿 頭 | 전 정 기 상 휴 두 | Б Э ? ₽ О Г | K E ? $ R B | C É ? $ A B | C É ? $ P J | C E ? $ D C |

（`?` = 奇遇，`$` = 集市；俄文集市用 `₽`，其余见上表。）

## 门派与地名

| 中文 | zh-Hant | en | ja | ko | ru | de | fr | es | pt-BR |
|---|---|---|---|---|---|---|---|---|---|
| 青崖剑派 | 青崖劍派 | Azure Cliff Sword Sect | 青崖剣派 | 청애검파 | Школа меча Лазурного утёса | Schwertschule der Azurklippe | École de l'épée de la Falaise d'azur | Escuela de la Espada del Risco Celeste | Escola da Espada do Penhasco Celeste |
| 铁衣门 | 鐵衣門 | Iron Mantle School | 鉄衣門 | 철의문 | Школа Железного плаща | Schule des Eisernen Mantels | École du Manteau de fer | Escuela del Manto de Hierro | Escola do Manto de Ferro |
| 百草谷 | 百草谷 | Hundred Herb Valley | 百草谷 | 백초곡 | Долина Ста трав | Tal der Hundert Kräuter | Vallée des Cent Herbes | Valle de las Cien Hierbas | Vale das Cem Ervas |
| 散人 | 散人 | Unaffiliated | 無所属 | 무소속 | Вольный | Ungebunden | Sans école | Sin escuela | Sem escola |
| 黑风岭 | 黑風嶺 | Black Wind Ridge | 黒風嶺 | 흑풍령 | Хребет Чёрного ветра | Schwarzwindgrat | Crête du Vent noir | Cresta del Viento Negro | Serra do Vento Negro |
| 黑风寨主 | 黑風寨主 | Black Wind Chief | 黒風寨主 | 흑풍채주 | Атаман Чёрного ветра | Schwarzwind-Häuptling | Chef du Vent noir | Jefe del Viento Negro | Chefe do Vento Negro |
| 悦来客栈 | 悅來客棧 | Welcome Inn | 悦来客桟 | 열래객잔 | Постоялый двор «Радушие» | Herberge zur Einkehr | Auberge du Bon Accueil | Posada Bienvenida | Estalagem Boas-Vindas |

## 人名（音译策略）

- **zh-Hant**：繁体字原名。**ja**：日本新字体的原名汉字（读音不标注）。**ko**：汉字的韩语音读，写成韩文。
- **en / de / fr / es / pt-BR**：汉语拼音，不带声调，姓在前，名首字母大写（Lin Shuang）。
- **ru**：俄文用巴拉第（Палладий）转写体系。
- 「无名」是游侠的自称（"没有名字"），在所有语言里都当人名处理，西文写 *Wu Ming*，不意译。
- 职业（role）意译，用短词。

| 中文 | 职业 | zh-Hant | ja | ko | 拼音（en/de/fr/es/pt-BR） | ru |
|---|---|---|---|---|---|---|
| 林霜 | 剑客 | 林霜 | 林霜 | 임상 | Lin Shuang | Линь Шуан |
| 秦岳 | 枪客 | 秦嶽 | 秦岳 | 진악 | Qin Yue | Цинь Юэ |
| 苏蝉 | 暗器 | 蘇蟬 | 蘇蝉 | 소선 | Su Chan | Су Чань |
| 铁牛 | 拳师 | 鐵牛 | 鉄牛 | 철우 | Tie Niu | Те Ню |
| 韩烈 | 刀客 | 韓烈 | 韓烈 | 한열 | Han Lie | Хань Ле |
| 了尘 | 棍僧 | 了塵 | 了塵 | 요진 | Liao Chen | Ляо Чэнь |
| 白芷 | 医者 | 白芷 | 白芷 | 백지 | Bai Zhi | Бай Чжи |
| 蓝鸢 | 毒师 | 藍鳶 | 藍鳶 | 남연 | Lan Yuan | Лань Юань |
| 云裳 | 琴师 | 雲裳 | 雲裳 | 운상 | Yun Shang | Юнь Шан |
| 无名 | 游侠 | 無名 | 無名 | 무명 | Wu Ming | У Мин |

职业的英文：Swordsman · Spearman · Dart Thrower · Brawler · Blademaster · Staff Monk · Healer · Poisoner · Zither Player · Wanderer。其他语言按此意思译。

## 招式 / 心法 / 兵器 / 敌人

- **招式名**：意译，2–3 个词以内，保留动作意象（"铁山靠" → en *Iron Mountain Shoulder*，"凌空掌" → *Void Palm*）。著名武功名（金钟罩、狮吼功、点穴手、千斤坠）按各语言武侠圈已有的通行译法：en *Golden Bell Shield / Lion's Roar / Pressure-Point Strike / Thousand-Pound Drop*。
- **心法名**：四字成语式，意译为短语（"借力打力" → *Borrowed Force*，"以静制动" → *Stillness Over Motion*）。
- **兵器**：材质 + 器物（"青钢剑" → *Blue Steel Sword*，"判官笔" → *Judge's Brush*）。
- **敌人**：通俗职业名（山贼 *Bandit*、刀匪 *Saber Thug*、弓手 *Archer*、枪兵 *Pikeman*、盾卫 *Shieldguard*、野狼 *Wolf*、火药手 *Powder Thrower*、刺客 *Assassin*、妖道 *Rogue Taoist*、鼓手 *Drummer*、力士 *Brute*、双刀客 *Twin Blades*、铁塔 *Iron Tower*、毒娘子 *Poison Widow*、神射手 *Marksman*、黑风寨主 *Black Wind Chief*）。

## 界面长度限制（必须遵守）

| 键 | 限制 |
|---|---|
| `node.*.short` | 最多 2 个字符（见上表） |
| `battle.wave_mark`、`battle.stun_mark`、`fx.blocked`、`fx.impact`、`fx.cliff` | 1–4 个字符的标记 |
| `fx.*`、`preview.kill`、`preview.guard_break` | 飘字，1–2 个词 |
| `skill.*.name`、`art.*.name`、`weapon.*.name`、`enemy.*.name` | 尽量 ≤ 18 个拉丁字母 |
| `menu.start`、`common.*`、`battle.undo`、`battle.next_hero` | 按钮，1–2 个词 |
| `skill.*.desc` | 技能卡只有两行（约 2×30 个拉丁字母），能省则省 |

`loc.py check` 的超长警告（显示宽度超过中文的 2.5 倍）要尽量清零。
