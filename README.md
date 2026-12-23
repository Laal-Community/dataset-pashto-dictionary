# قاموس پښتو

<p align="center">
  <a href="README.md">دری</a> | <a href="README.ps.md">پښتو</a>
</p>

یک API عمومی و رایگان از **واژه‌های پشتو** با نویسه‌گردانی لاتین، نوع دستوری، جنس و معنی دری و انگلیسی، همراه با منبع هر مدخل.

این پروژه بخشی از مجموعه‌داده‌های آزاد [Laal Community](https://github.com/Laal-Community) است. داده‌ها به‌صورت فایل‌های ایستا روی GitHub Pages ارائه می‌شوند؛ بنابراین نیازی به کلید API، ثبت‌نام یا سرور اختصاصی نیست.

> **توجه:** این نسخهٔ ۰٫۲ با ۱۵۵۵ مدخل است. واژه‌ها، نویسه‌گردانی‌ها و معنی‌های انگلیسی از مدخل‌های پشتوی ویکی‌واژهٔ انگلیسی آمده‌اند. معنی‌های دری (`meaning.fa`) را لعل کامیونیتی از روی معنی انگلیسی ترجمه کرده و باید به‌دست گویشوران بومی بازبینی شوند.

## دسترسی به داده‌ها

- صفحهٔ جستجو و دریافت اطلاعات: <https://laal-community.github.io/dataset-pashto-dictionary/>
- API عمومی (JSON کامل): <https://laal-community.github.io/dataset-pashto-dictionary/api/pashto-dictionary>

```bash
curl -L "https://laal-community.github.io/dataset-pashto-dictionary/api/pashto-dictionary"
```

```js
const response = await fetch("https://laal-community.github.io/dataset-pashto-dictionary/api/pashto-dictionary");
const data = await response.json();
const verbs = data.entries.filter((e) => e.pos === "verb");
console.log(verbs.map((e) => `${e.word} (${e.roman}): ${e.meaning.fa}`));
```

## ساختار داده

فایل API یک شیء JSON است که مدخل‌ها در کلید `entries` و منابع در کلید `sources` قرار دارند.

| کلید | توضیح |
| --- | --- |
| `version` | نسخهٔ دیتاست |
| `updatedAt` | تاریخ آخرین به‌روزرسانی |
| `sourceNote` | یادداشت دربارهٔ منابع و محدودیت‌ها |
| `count` | شمار مدخل‌ها (۱۵۵۵) |
| `sources` | فهرست منابع با شناسه، عنوان، مجوز و نشانی |
| `entries` | مدخل‌های قاموس |

هر مدخل در `entries`:

| فیلد | توضیح |
| --- | --- |
| `id` | شناسه، مثل `psd-0001` |
| `word` | واژه به خط پشتو |
| `roman` | نویسه‌گردانی لاتین، همان‌گونه که در منبع آمده |
| `pos` | کد نوع دستوری (جدول پایین) |
| `posFa` | نام نوع دستوری به دری |
| `gender` | `masculine` (مذکر)، `feminine` (مؤنث)، یا خالی |
| `meaning.fa` | معنی دری، جداشده با `؛` (ترجمهٔ لعل کامیونیتی) |
| `meaning.en` | معنی‌های انگلیسی از منبع، جداشده با `;` |
| `status` | `sourced` (منبع‌دار) یا `needs-review` (نیازمند بازبینی) |
| `sources` | شناسهٔ منبع‌ها؛ با کلید `sources` در سطح بالا تطبیق دارد |
| `url` | نشانی مدخل در منبع |

شمار مدخل‌ها بر پایهٔ نوع دستوری (نسخهٔ ۰٫۲):

| `pos` | نوع | شمار |
| --- | --- | --- |
| `noun` | اسم | ۹۴۵ |
| `adj` | صفت | ۱۶۶ |
| `verb` | فعل | ۱۳۴ |
| `name` | اسم خاص | ۱۱۲ |
| `character` | حرف الفبا | ۴۸ |
| `adv` | قید | ۳۴ |
| `pron` | ضمیر | ۳۲ |
| `num` | عدد | ۳۱ |
| `suffix` | پسوند | ۱۶ |
| `intj` | صوت | ۱۲ |
| `postp`، `prep`، `circumpos` | حرف اضافه | ۱۳ |
| `conj`، `particle`، `prefix`، `det`، `phrase` | دیگر | ۱۲ |
| | **مجموع** | **۱۵۵۵** |

نمونه:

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

## محدودیت‌ها

- فقط مدخل‌های اصلی آمده‌اند؛ شکل‌های صرفی (جمع، حالت‌ها، صرف فعل) و املاهای جایگزین کنار گذاشته شده‌اند.
- نویسه‌گردانی‌ها همان‌هایی‌اند که در ویکی‌واژه آمده و یک استاندارد واحد ندارند.
- معنی‌های دری ترجمهٔ خودمان از معنی انگلیسی‌اند، نه از منبع؛ ممکن است برخی دقیق نباشند. برای نام علمی گیاهان، نام لاتین در پرانتز آمده است.
- برای ۵۵۹ مدخل جنس دستوری در منبع نیامده یا کاربرد ندارد.

## منابع

| شناسه | منبع | نقش |
| --- | --- | --- |
| `wiktionary` | ویکی‌واژهٔ انگلیسی، مدخل‌های پشتو: <https://en.wiktionary.org/wiki/Category:Pashto_lemmas> | منبع همهٔ واژه‌ها، نویسه‌گردانی‌ها و معنی‌ها. متن ویکی‌واژه با مجوز CC BY-SA 4.0 منتشر می‌شود؛ هنگام بازاستفاده آن را در نظر بگیرید. |
| `kaikki` | نسخهٔ ماشین‌خوان ویکی‌واژه (wiktextract): <https://kaikki.org/dictionary/Pashto/> | ابزار استخراج؛ داده همان داده‌های ویکی‌واژه است. |

همین فهرست به‌صورت ماشین‌خوان در کلید `sources` فایل API هم هست.

## مشارکت

هر مدخل تازه باید **منبع** داشته باشد. اگر گویشور پشتو هستید و غلطی دیدید یا واژه‌ای را می‌شناسید، یک Issue باز کنید یا Pull Request بفرستید. از کپی‌کردن قاموس‌ها و کتاب‌های دارای حق‌نشر خودداری کنید. پیش از فرستادن تغییر، `python3 scripts/validate.py` را اجرا کنید. راهنمای کامل در [CONTRIBUTING.md](CONTRIBUTING.md)، گزارش مشکل امنیتی در [SECURITY.md](SECURITY.md) و پشتیبانی در [SUPPORT.md](SUPPORT.md) آمده است.

## مجوز

شرایط استفاده در فایل [LICENSE.md](LICENSE.md) آمده است. داده‌های برگرفته از ویکی‌واژه تابع مجوز CC BY-SA 4.0 نیز هستند.
