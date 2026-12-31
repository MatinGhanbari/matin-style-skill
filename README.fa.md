<p align="center">
  <img src="https://matinghanbari.github.io/favicon.png" alt="matin-style logo" width="120">
</p>

<p align="center"><a href="README.md">English</a></p>

<div dir="rtl">

# Matin Style

> "Do it matin style."

[![Check](https://github.com/MatinGhanbari/matin-style-skill/actions/workflows/check.yml/badge.svg)](https://github.com/MatinGhanbari/matin-style-skill/actions/workflows/check.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

این [Agent Skill](https://agentskills.io) با نام matin-style، ۲۸۶ قانون مهندسی در ۶ حوزه و ۳۹ skill شخص ثالث را در اختیار agent برنامه‌نویسی می‌گذارد. agent کار را از یک router کوچک شروع می‌کند و فقط فایل‌هایی را می‌خواند که همان کار لازم دارد، پس بقیه‌ی قانون‌ها وارد context آن نمی‌شوند.

## نصب

ساده‌ترین راه این است که [این prompt](INSTALL_PROMPT.md) را در agent برنامه‌نویسی خود paste کنید تا skill را خودش نصب کند.

یا با یک دستور:

</div>

```bash
npx skills add MatinGhanbari/matin-style-skill
```

<div dir="rtl">

دستورهای مخصوص هر agent (یعنی Claude Code، Cursor و Codex)، نصب روی Windows، به‌روزرسانی و حذف skill در [INSTALL.md](INSTALL.md) آمده است.

## چرا matin-style

- **فقط فایل‌های لازم را می‌خواند.** [SKILL.md](skills/matin-style/SKILL.md) اول به قانون‌های اصلی (core) می‌رود، بعد به index همان حوزه‌ای که به کار مربوط است و بعد به فایل‌های موضوعی همان کار. skillهای کپی‌شده فقط وقتی باز می‌شوند که کار به آن‌ها نیاز داشته باشد.
- **بررسی با CI.** در هر push اسکریپت [`scripts/check.py`](scripts/check.py) اجرا می‌شود و بررسی می‌کند که لینک‌ها سالم باشند، همه‌ی فایل‌های reference از جایی لینک شده باشند، فایل‌های خود matin-style بیشتر از ۱۰۰ خط نباشند و هر skill شخص ثالث فایل لایسنس و `UPSTREAM.md` داشته باشد. [تست‌های مسیریابی](scripts/check_routing.py) هم چند کار نمونه را از `SKILL.md` تا فایل‌هایی که باید خوانده شوند دنبال می‌کنند.
- **نسخه‌ی ثابت و لایسنس مشخص.** هر skill شخص ثالث لایسنس اصلی خودش را نگه می‌دارد و commit یا نسخه‌ی منبع در `UPSTREAM.md` ثبت شده است. جزئیات در [SKILLS.md](SKILLS.md) است.
- **به‌روزرسانی‌ها پیگیری می‌شوند.** [workflow ماهانه‌ی Upstream](.github/workflows/upstream.yml) هر skill شخص ثالث را با ریپوی اصلی‌اش مقایسه می‌کند و موارد عقب‌مانده را گزارش می‌دهد.
- **لایسنس MIT.** skillهای شخص ثالث لایسنس خودشان را دارند؛ فهرست آن‌ها در [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md) است.

## قبل و بعد

یک agent یکسان، prompt یکسان «Build a pricing page for a SaaS product with three plans.» را دو بار اجرا کرده است: بار اول بدون matin-style و بار دوم بعد از خواندن `SKILL.md` و دنبال کردن مسیرهای آن.

<table>
  <tr>
    <th>بدون matin-style</th>
    <th>با matin-style</th>
  </tr>
  <tr>
    <td><img src="docs/demo/before.png" alt="صفحه‌ی قیمت‌گذاری ساخته‌شده بدون matin-style" width="480"></td>
    <td><img src="docs/demo/after.png" alt="صفحه‌ی قیمت‌گذاری ساخته‌شده با matin-style" width="480"></td>
  </tr>
</table>

این فقط یک prompt و یک اجراست، نه یک benchmark. روش ساخت هر دو صفحه و لینک فایل‌های HTML آن‌ها در [docs/demo/prompt.md](docs/demo/prompt.md) آمده است.

## محتوا

| حوزه | شامل |
|---|---|
| [Core](skills/matin-style/references/core/index.md) | ارتباط، Git، تست، امنیت، workflow |
| [Frontend](skills/matin-style/references/frontend/index.md) | رابط کاربری، کامپوننت‌ها، دسترس‌پذیری؛ [design](skills/matin-style/references/frontend/design.md)، [performance](skills/matin-style/references/frontend/performance.md)، [polish](skills/matin-style/references/frontend/polish.md) |
| [Backend](skills/matin-style/references/backend/index.md) | سرویس‌ها، logging، config؛ [APIها](skills/matin-style/references/backend/api.md)، [دیتابیس‌ها](skills/matin-style/references/backend/database.md)، [.NET](skills/matin-style/references/backend/dotnet.md) |
| [Mobile](skills/matin-style/references/mobile/index.md) | اپ‌های native و cross-platform |
| [DevOps](skills/matin-style/references/devops/index.md) | CI/CD، deploy، container، زیرساخت |
| [Presentation](skills/matin-style/references/presentation/index.md) | اسلاید، ارائه‌های PDF با reveal، نمودارهای معماری |

### مهارت‌های شخص ثالث

در مجموع ۳۹ skill در پوشه‌ی `vendor/` کپی شده‌اند و skillهای Remotion فقط لینک شده‌اند. جدول کامل، همراه با ریپوی اصلی، commit ثابت و لایسنس هر skill، در [SKILLS.md](SKILLS.md) است.

| حوزه | تعداد | skillها |
|---|---|---|
| طراحی و رابط کاربری | ۷ | frontend-design, taste-skill, design-dna, genjutsu, glisse, make-interfaces-feel-better, threejs-skills |
| انیمیشن | ۲ | motion-design, gsap-skills |
| فریم‌ورک‌های frontend | ۱ | vercel-react-best-practices |
| ویدیو | ۳ | hyperframes, cinetic, brag (به‌علاوه‌ی Remotion که فقط لینک شده) |
| بک‌اند و معماری | ۴ | improve-codebase-architecture, codebase-design, domain-modeling, mcp-builder |
| تست و امنیت | ۳ | tdd, strix, rea |
| نوشتن و محتوا | ۴ | no-ai-tells, persian-writing, humanizer, caveman |
| مارکتینگ و سئو | ۴ | claude-seo, marketingskills, claude-ads, social-media-skills |
| اسناد | ۴ | docx, pdf, pptx, xlsx |
| workflow و ابزارها | ۷ | grill-me, superpowers, ponytail, find-skills, agent-browser, retro, writing-for-agents |

## استفاده

- "Build this page, matin style."
- "Add to matin style: ..."

در هر کار، agent همیشه قانون‌های اصلی را می‌خواند و بعد فقط قانون‌های frontend، backend، DevOps یا presentation را که کار لازم دارد. مسیر skillهای شخص ثالث در [vendor/index.md](skills/matin-style/vendor/index.md) است که فقط وقتی باز می‌شود که کار ممکن است به یکی از آن‌ها نیاز داشته باشد.

## شخصی‌سازی

ریپو را fork کنید، نام پوشه و فیلد `name` در `SKILL.md` را عوض کنید و فایل‌های `references/` را جایگزین کنید.
برای اضافه کردن قانون، [adding-rules.md](skills/matin-style/references/meta/adding-rules.md) را دنبال کنید و `python scripts/check.py` را اجرا کنید.

## لایسنس

لایسنس این پروژه [MIT](LICENSE) است. skillهای شخص ثالث لایسنس خودشان را دارند؛ فهرست آن‌ها در [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md) است.

</div>
