# 往各语言包补 key.<ID>（KeyNames.Display 的动态键）。用法：python3 keys.py lang_dir
import json, sys, os, collections
d = sys.argv[1]
named = ["Backspace","Tab","Enter","Shift","Ctrl","Alt","CapsLock","Escape","Space","PageUp","PageDown","End","Home",
 "Left","Up","Right","Down","Insert","Delete","NumMultiply","NumPlus","NumMinus","NumDecimal","NumDivide",
 "Semicolon","Equals","Comma","Minus","Period","Slash","Backquote","LeftBracket","Backslash","RightBracket","Quote"]
T = {
 "zh-Hans": dict(Backspace="退格",Enter="回车",CapsLock="大写锁定",Escape="Esc",Space="空格",PageUp="上翻页",PageDown="下翻页",Home="Home",End="End",Left="←",Up="↑",Right="→",Down="↓",Insert="Insert",Delete="Delete",NumMultiply="小键盘 *",NumPlus="小键盘 +",NumMinus="小键盘 -",NumDecimal="小键盘 .",NumDivide="小键盘 /"),
 "zh-Hant": dict(Backspace="退格",Enter="Enter",CapsLock="大寫鎖定",Escape="Esc",Space="空白鍵",PageUp="Page Up",PageDown="Page Down",Left="←",Up="↑",Right="→",Down="↓",NumMultiply="數字鍵 *",NumPlus="數字鍵 +",NumMinus="數字鍵 -",NumDecimal="數字鍵 .",NumDivide="數字鍵 /"),
 "en": dict(CapsLock="Caps Lock",Escape="Esc",PageUp="Page Up",PageDown="Page Down",Left="←",Up="↑",Right="→",Down="↓",NumMultiply="Num *",NumPlus="Num +",NumMinus="Num -",NumDecimal="Num .",NumDivide="Num /"),
 "ja": dict(Backspace="BackSpace",Enter="Enter",CapsLock="CapsLock",Escape="Esc",Space="スペース",PageUp="PageUp",PageDown="PageDown",Left="←",Up="↑",Right="→",Down="↓",NumMultiply="テンキー *",NumPlus="テンキー +",NumMinus="テンキー -",NumDecimal="テンキー .",NumDivide="テンキー /"),
 "ko": dict(Backspace="백스페이스",Enter="엔터",CapsLock="Caps Lock",Escape="Esc",Space="스페이스",PageUp="Page Up",PageDown="Page Down",Left="←",Up="↑",Right="→",Down="↓",NumMultiply="숫자패드 *",NumPlus="숫자패드 +",NumMinus="숫자패드 -",NumDecimal="숫자패드 .",NumDivide="숫자패드 /"),
 "ru": dict(Backspace="Backspace",Enter="Enter",Escape="Esc",Space="Пробел",Left="←",Up="↑",Right="→",Down="↓",NumMultiply="Num *",NumPlus="Num +",NumMinus="Num -",NumDecimal="Num .",NumDivide="Num /"),
 "de": dict(Backspace="Rücktaste",Enter="Eingabe",Shift="Umschalt",Ctrl="Strg",CapsLock="Feststell",Escape="Esc",Space="Leertaste",PageUp="Bild ↑",PageDown="Bild ↓",Home="Pos1",End="Ende",Insert="Einfg",Delete="Entf",Left="←",Up="↑",Right="→",Down="↓",NumMultiply="Num *",NumPlus="Num +",NumMinus="Num -",NumDecimal="Num ,",NumDivide="Num /"),
 "fr": dict(Backspace="Retour arr.",Enter="Entrée",Shift="Maj",CapsLock="Verr. Maj",Escape="Échap",Space="Espace",PageUp="Page préc.",PageDown="Page suiv.",Home="Début",End="Fin",Insert="Inser",Delete="Suppr",Left="←",Up="↑",Right="→",Down="↓",NumMultiply="Pavé *",NumPlus="Pavé +",NumMinus="Pavé -",NumDecimal="Pavé .",NumDivide="Pavé /"),
 "es": dict(Backspace="Retroceso",Enter="Intro",Shift="Mayús",Ctrl="Ctrl",CapsLock="Bloq Mayús",Escape="Esc",Space="Espacio",PageUp="Re Pág",PageDown="Av Pág",Home="Inicio",End="Fin",Insert="Insert",Delete="Supr",Left="←",Up="↑",Right="→",Down="↓",NumMultiply="Num *",NumPlus="Num +",NumMinus="Num -",NumDecimal="Num .",NumDivide="Num /"),
 "pt-BR": dict(Backspace="Backspace",Enter="Enter",CapsLock="Caps Lock",Escape="Esc",Space="Espaço",PageUp="Page Up",PageDown="Page Down",Left="←",Up="↑",Right="→",Down="↓",NumMultiply="Num *",NumPlus="Num +",NumMinus="Num -",NumDecimal="Num .",NumDivide="Num /"),
}
sym = dict(Semicolon=";",Equals="=",Comma=",",Minus="-",Period=".",Slash="/",Backquote="`",LeftBracket="[",Backslash="\\",RightBracket="]",Quote="'")
ids = named + [chr(65+i) for i in range(26)] + [str(i) for i in range(10)] + ["Num"+str(i) for i in range(10)] + ["F"+str(i) for i in range(1,25)]
for code, tr in T.items():
    p = os.path.join(d, code + ".json")
    if not os.path.exists(p): continue
    j = json.load(open(p, encoding="utf-8"), object_pairs_hook=collections.OrderedDict)
    for i in ids:
        v = tr.get(i) or sym.get(i) or (("Num " + i[3:]) if i.startswith("Num") and len(i) == 4 else i)
        j["key." + i] = v
    j = collections.OrderedDict(sorted(j.items()))
    open(p, "w", encoding="utf-8").write(json.dumps(j, ensure_ascii=False, indent=2) + "\n")
    print(code, len(j))
