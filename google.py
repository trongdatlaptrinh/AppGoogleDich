import googletrans
from googletrans import Translator

t = Translator()
a = t.translate("Xin chao",src = "vi",dest = "en")
b = a.text
print(b)
