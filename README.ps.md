# پښتو قاموس

<p align="center">
  <a href="README.md">دری</a> | <a href="README.ps.md">پښتو</a>
</p>

یو عام او وړیا API د **پښتو کلمو**، د لاتیني لیکدود، ګرامري ډول، جنس دري او انګلیسي مانا سره، او د هرې کلمې سرچینه.

دا پروژه د [لعل کمیونټي (Laal Community)](https://github.com/Laal-Community) د خلاصو معلوماتو برخه ده. معلومات د ثابتو فایلونو په توګه د GitHub Pages له لارې وړاندې کېږي؛ نو د API کلیدي، نوملیکنې یا ځانګړي سرور اړتیا نشته.

> **یادونه:** دا ۰٫۲ نسخه ۱۵۵۵ کلمې لري. کلمې، لاتیني لیکدود او انګلیسي مانا د انګلیسي ویکي‌سیند (Wiktionary) له پښتو برخې راغلي دي. دري مانا (`meaning.fa`) لعل کمیونټي له انګلیسي مانا ژباړلې ده او باید د ویونکو لخوا بیا وکتل شي.

## معلوماتو ته لاسرسی

- د لټون او معلوماتو د ترلاسه کولو پاڼه: <https://laal-community.github.io/dataset-pashto-dictionary/>
- عام API (بشپړ JSON): <https://laal-community.github.io/dataset-pashto-dictionary/api/pashto-dictionary>

```bash
curl -L "https://laal-community.github.io/dataset-pashto-dictionary/api/pashto-dictionary"
```

## د معلوماتو جوړښت

هره کلمه په `entries` کې دا برخې لري: `id`، `word` (پښتو کلمه)، `roman` (لاتیني لیکدود)، `pos` (ګرامري ډول)، `posFa`، `gender` (`masculine` نارینه، `feminine` ښځینه)، `meaning.fa` (دري مانا)، `meaning.en` (انګلیسي مانا)، `status`، `sources` او `url`. سرچینې په `sources` کې دي.

بېلګه:

```json
{
  "id": "psd-1475",
  "word": "کور",
  "roman": "kor",
  "pos": "noun",
  "posFa": "اسم",
  "gender": "masculine",
  "meaning": { "fa": "خانه", "en": "house" },
  "status": "sourced",
  "sources": ["wiktionary"],
  "url": "https://en.wiktionary.org/wiki/%DA%A9%D9%88%D8%B1#Pashto"
}
```

## سرچینې

- `wiktionary`: انګلیسي ویکي‌سیند، پښتو کلمې: <https://en.wiktionary.org/wiki/Category:Pashto_lemmas> (CC BY-SA 4.0)
- `kaikki`: د ویکي‌سیند ماشین‌لوستونکې بڼه: <https://kaikki.org/dictionary/Pashto/>

## ونډه

هره نوې کلمه باید **سرچینه** ولري. که پښتو ویونکی یاست او تېروتنه مو ولیده، Issue پرانیزئ یا Pull Request ولېږئ. د بدلون تر لېږلو مخکې `python3 scripts/validate.py` وچلوئ.

## جواز

د کارونې شرایط په [LICENSE.md](LICENSE.md) کې دي. له ویکي‌سیند اخیستل شوي معلومات د CC BY-SA 4.0 تابع هم دي.
