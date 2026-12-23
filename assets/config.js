/*
 * تنظیمات اختصاصی هر دیتاست.
 * هنگام استفاده از این قالب، فقط همین فایل را برای نام، توضیحات،
 * مخزن، مسیر API و ظاهر پروژه تنظیم کنید.
 */
window.DATASET_CONFIG = {
  id: "pashto-dictionary",
  title: "قاموس پښتو",
  description: "یک API عمومی و رایگان از واژه‌های پشتو با نویسه‌گردانی لاتین، نوع دستوری، جنس و معنی دری و انگلیسی، همراه با منبع هر مدخل",
  repository: "https://github.com/Laal-Community/dataset-pashto-dictionary",
  publicBaseUrl: "https://laal-community.github.io",
  manifestUrl: "./api/manifest.json",
  dataUrl: "./api/pashto-dictionary",
  recordsKey: "entries",
  pageSize: 25,
  locale: "fa",
  direction: "rtl",
  theme: {
    background: "#f8f0e8",
    surface: "#ffffff",
    ink: "#2b1d12",
    muted: "#7f6a58",
    accent: "#b4531f",
    accentSoft: "#f6e2d3",
    line: "#e6d5c4",
    code: "#2a1c12"
  },
  fields: {
    id: { label: "شناسه", visible: true },
    word: { label: "واژهٔ پشتو", visible: true },
    roman: { label: "نویسه‌گردانی", visible: true },
    pos: { label: "نوع (کد)", visible: false },
    posFa: { label: "نوع دستوری", visible: true },
    gender: { label: "جنس", visible: true },
    meaning: { label: "معنی", visible: true },
    status: { label: "وضعیت", visible: false },
    sources: { label: "منابع", visible: false },
    url: { label: "نشانی منبع", visible: false }
  }
};
