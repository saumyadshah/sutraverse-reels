"""Spoken-Gujarati pass for every voice take (Saumya, 17 Dec 2026: no English numbers or slips in the voice).
speak(text) turns digits (ASCII or Gujarati) into Gujarati words and applies lexicon.json (brand names, acronyms,
English words in Gujarati spelling). Only the text sent to TTS changes; subtitles keep what the script says.
Rules: 4-digit numbers 1100-2099 with no comma are read as years (1451 -> ચૌદસો એકાવન; 2026 -> બે હજાર છવ્વીસ);
'7.65 કરોડ' -> સાત કરોડ પાંસઠ લાખ; other decimals -> '<int> પોઈન્ટ <digits>'; Indian grouping (lakh, crore).
Run `python3 lexicon.py "text"` to test. `python3 lexicon.py --check script.json` lists what would change."""
import json, pathlib, re, sys
W = ("શૂન્ય એક બે ત્રણ ચાર પાંચ છ સાત આઠ નવ દસ અગિયાર બાર તેર ચૌદ પંદર સોળ સત્તર અઢાર ઓગણીસ વીસ એકવીસ બાવીસ "
     "ત્રેવીસ ચોવીસ પચ્ચીસ છવ્વીસ સત્તાવીસ અઠ્ઠાવીસ ઓગણત્રીસ ત્રીસ એકત્રીસ બત્રીસ તેત્રીસ ચોત્રીસ પાંત્રીસ છત્રીસ "
     "સાડત્રીસ આડત્રીસ ઓગણચાલીસ ચાલીસ એકતાલીસ બેતાલીસ તેતાલીસ ચુમ્માલીસ પિસ્તાલીસ છેતાલીસ સુડતાલીસ અડતાલીસ "
     "ઓગણપચાસ પચાસ એકાવન બાવન ત્રેપન ચોપન પંચાવન છપ્પન સત્તાવન અઠ્ઠાવન ઓગણસાઠ સાઠ એકસઠ બાસઠ ત્રેસઠ ચોસઠ "
     "પાંસઠ છાસઠ સડસઠ અડસઠ અગણોસિત્તેર સિત્તેર એકોતેર બોતેર તોંતેર ચુમોતેર પંચોતેર છોતેર સિત્યોતેર ઇઠ્યોતેર "
     "ઓગણએંસી એંસી એક્યાસી બ્યાસી ત્યાસી ચોર્યાસી પંચાસી છ્યાસી સિત્યાસી અઠ્ઠયાસી નેવ્યાસી નેવું એકાણું બાણું "
     "ત્રાણું ચોરાણું પંચાણું છન્નું સત્તાણું અઠ્ઠાણું નવ્વાણું").split()
assert len(W) == 100
GD = str.maketrans("૦૧૨૩૪૫૬૭૮૯", "0123456789")
LEX = {}
_lp = pathlib.Path(__file__).with_name("lexicon.json")
if _lp.exists():
    LEX = {k: v for k, v in json.loads(_lp.read_text()).items() if not k.startswith("_")}

def words(n: int) -> str:
    if n < 100: return W[n]
    out = []
    for size, name in ((10**7, "કરોડ"), (10**5, "લાખ"), (1000, "હજાર"), (100, "સો")):
        if n >= size:
            q, n = divmod(n, size)
            out.append((words(q) + " " + name) if size != 100 else (W[q] + "સો" if q > 1 else "સો"))
    if n: out.append(W[n])
    return " ".join(out)

def year(n: int) -> str:
    if 2000 <= n <= 2099: return words(n)
    hi, lo = divmod(n, 100)                      # 1451 -> ચૌદસો એકાવન ; 1900 -> ઓગણીસસો
    return W[hi] + "સો" + ((" " + W[lo]) if lo else "")

def speak(text: str) -> str:
    t = text.translate(GD)
    for k in sorted(LEX, key=len, reverse=True):
        t = re.sub(r"(?<![\w])" + re.escape(k) + r"(?![\w])", LEX[k], t)
    t = re.sub(r"(\d+)\.(\d{1,2})\s*કરોડ", lambda m: f"{words(int(m[1]))} કરોડ {words(int(m[2].ljust(2,'0')))} લાખ", t)
    t = re.sub(r"(\d+)\.(\d+)", lambda m: f"{words(int(m[1]))} પોઈન્ટ " + " ".join(W[int(c)] for c in m[2]), t)
    t = re.sub(r"\d{1,3}(?:,\d{2,3})+", lambda m: m[0].replace(",", ""), t)
    t = re.sub(r"(?<!\d)(1[1-9]\d\d|20\d\d)(?!\d)", lambda m: year(int(m[1])), t)
    t = re.sub(r"\d+", lambda m: words(int(m[0])), t)
    t = t.replace("%", " ટકા").replace("₹", "રૂપિયા ")
    return re.sub(r"  +", " ", t)

if __name__ == "__main__":
    if sys.argv[1] == "--check":
        for l in json.load(open(sys.argv[2]))["lines"]:
            s = speak(l["gu"])
            if s != l["gu"]: print(l.get("id"), "|", l["gu"], "\n   ->", s)
    else:
        print(speak(" ".join(sys.argv[1:])))
