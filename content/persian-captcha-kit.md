# Persian Captcha Kit

کتابخانهٔ سبک، بدون وابستگی باینری و ایمن از نظر رمزنگاری برای تولید و اعتبارسنجی **کپچای فارسی (SVG)** در برنامه‌های **Node.js**، **Next.js** و **React**؛ مجهز به پشتیبانی از **Redis Cluster** برای استقرارهای مقیاس‌پذیر و توزیع‌شده.

اگر این پروژه برایتان مفید بوده، با حمایتتان کمک کنید توسعه و نگهداری ابزارهای متن‌باز ادامه پیدا کند. ❤️  
[حمایت از پروژه](/support/)

`TypeScript` · `Node.js >= 22` · `Next.js` · `React` · `Redis Cluster` · `MIT`

[مشاهده مخزن در گیت‌هاب](https://github.com/alirostami01/persian-captcha-kit) · [صفحه پکیج در npm](https://www.npmjs.com/package/persian-captcha-kit)

## 📖 معرفی

**Persian Captcha Kit** (`persian-captcha-kit`) یک کیت کامل و آمادهٔ استفاده برای افزودن کپچای فارسی مبتنی بر **SVG** به وب‌اپلیکیشن‌های مدرن JavaScript و TypeScript است. بسیاری از کتابخانه‌های کپچا به وابستگی‌های سنگین بومی (مانند `canvas`، `Cairo` یا بایندینگ‌های Python) نیاز دارند که نصب و استقرار آن‌ها در Docker، سرورلس و محیط‌های CI/CD دردسرساز می‌شود. این پروژه تمام تولید تصویر، امضای رمزنگاری و اعتبارسنجی را به‌صورت بومی و تنها با ماژول استاندارد `node:crypto` انجام می‌دهد.

علاوه بر این، توکن‌ها با **امضای دوگانهٔ HMAC** محافظت می‌شوند، بنابراین اعتبار و انقضای پاکت توکن *پیش از* ثبت تلاش در ذخیره‌ساز بررسی می‌شود تا مهاجم نتواند با ارسال توکن‌های جعلی حافظه یا Redis شما را پر کند.

## 🚀 مزایای استفاده

- **بدون وابستگی باینری و نصب بی‌دردسر:** روی هر محیط Node.js 22 به بالا بدون نیاز به نصب پکیج‌های سیستم‌عامل، کامپایل بومی یا کتابخانه‌های گرافیکی سنگین اجرا می‌شود.
- **مناسب برای محیط‌های توزیع‌شده و کلاستر:** با رابط `CaptchaStore` و اسکریپت اتمیک Lua، به‌راحتی با Redis Cluster هماهنگ می‌شود و در چند نمونه (multi-instance) از حملات هم‌زمان و بازپخش (Replay) جلوگیری می‌کند.
- **مقاومت بالا در برابر حملات رایج:** اعتبارسنجی با `crypto.timingSafeEqual` (مقاوم در برابر حملات زمانی)، محدودیت پیش‌فرض ۳ تلاش، و سوزاندن خودکار توکن پس از اتمام سهمیه یا مصرف موفق.
- **تجربهٔ کاربری مناسب برای کاربران فارسی‌زبان:** تبدیل خودکار و یکپارچهٔ ارقام فارسی (`۰-۹`)، عربی (`٠-٩`) و انگلیسی (`0-9`) در ورودی کاربر.
- **امنیت در لایهٔ فرانت‌اند:** کامپوننت آمادهٔ React تصویر SVG را از طریق `<img>` و Data URI نمایش می‌دهد تا از ریسک تزریق DOM/HTML جلوگیری شود و با `AbortController` وضعیت‌های مسابقه (race condition) را مدیریت می‌کند.
- **پشتیبانی دوگانه و تایپ‌سیف:** خروجی هم‌زمان **ESM**، **CommonJS** و فایل‌های کامل تعریف نوع **TypeScript** با سه مسیر ورودی تمیز (`/server`، `/react` و `/next`).

## ✨ قابلیت‌ها

- **تولید SVG با نویز پویا:** منحنی‌های Bézier تصادفی، نقاط پراکنده و شناسه‌های گرادیان یکتا برای هر تصویر.
- **امضای دوگانهٔ HMAC:** بررسی اصالت پاکت توکن (شناسه و بازهٔ انقضا) پیش از دست‌رسی به Store برای جلوگیری از تخلیهٔ منابع با توکن‌های جعلی.
- **محافظت در برابر Brute-Force و Replay:** تعداد تلاش قابل تنظیم (`maxAttempts` با پیش‌فرض ۳) و سوزاندن فوری توکن پس از مصرف یا رسیدن به سقف تلاش.
- **ذخیره‌ساز ضدبازپخش قابل تعویض (`CaptchaStore`):** شامل حافظهٔ داخلی غیرحذف‌شونده (non-evicting) برای توسعه و قابلیت اتصال به Redis یا هر ذخیره‌ساز توزیع‌شده در محیط پروداکشن.
- **مقایسهٔ ایمن زمانی (`timingSafeEqual`):** جلوگیری از استخراج تدریجی اطلاعات از طریق زمان پاسخ‌گویی.
- **پشتیبانی کامل از Next.js App Router:** هندلر آمادهٔ `createCaptchaHandler` با کمترین کد.
- **کدهای خطای دقیق و شفاف:** برگرداندن خطاهای مشخص مانند `INVALID_CODE`، `TOO_MANY_ATTEMPTS`، `ALREADY_USED`، `EXPIRED`، `INVALID_FORMAT`، `INVALID_TOKEN` و `STORE_ERROR`.
- **Session Binding اختیاری:** امکان گره‌زدن توکن کپچا به نشست کاربر (Session) برای مسیرهای با امنیت بالا.

## 📦 نصب

```bash
npm install persian-captcha-kit
```

| مشخصه | مقدار |
|---|---|
| نام پکیج | `persian-captcha-kit` |
| نسخهٔ فعلی | `1.0.0` |
| پیش‌نیاز Node.js | `>= 22.0.0` |
| فرمت خروجی | ESM, CommonJS, TypeScript (`.d.ts`) |
| مسیرهای خروجی | `.`, `./server`, `./react`, `./next` |
| وابستگی‌های باینری | هیچ (صفر) |
| مجوز | MIT |

## ⚡ شروع سریع

### ۱. سمت سرور (Node.js / Express / Fastify)

برای تولید کپچا به یک کلید مخفی (`secret`) با حداقل ۳۲ بایت نیاز دارید:

```typescript
import { generateCaptcha, verifyCaptchaToken } from 'persian-captcha-kit/server';

// ۱. تولید کپچا
const captcha = generateCaptcha({
  secret: process.env.CAPTCHA_SECRET,
  width: 200,
  height: 54,
  ttlSeconds: 180,
  charCount: 6,
});

// خروجی:
// {
//   token: '4a1b...29.1711234567.8f3a....c92e...',
//   svg: '<svg ...>...</svg>',
//   code: '482910',
//   expiresIn: 180
// }

// ۲. اعتبارسنجی پاسخ کاربر
const result = await verifyCaptchaToken(tokenFromClient, userInputCode, {
  secret: process.env.CAPTCHA_SECRET,
  maxAttempts: 3, // پیش‌فرض: ۳ تلاش
});

if (result.valid) {
  // کپچا با موفقیت تأیید شد
} else {
  console.log(result.error);
  // 'INVALID_CODE'       -> کد اشتباه (بررسی result.attemptsRemaining)
  // 'TOO_MANY_ATTEMPTS'  -> اتمام سهمیه تلاش
  // 'ALREADY_USED'       -> توکن قبلاً مصرف شده است
  // 'EXPIRED'            -> توکن منقضی شده است
  // 'INVALID_FORMAT'     -> فرمت یا طول ارقام نامعتبر است
  // 'INVALID_TOKEN'      -> توکن جعلی یا خراب است
  // 'STORE_ERROR'        -> خطای زیرساخت یا تکمیل ظرفیت ذخیره‌ساز
}
```

### ۲. ذخیره‌ساز توزیع‌شده با Redis Cluster (اسکریپت اتمیک Lua)

در استقرارهای چندنمونه‌ای (Clustered / Multi-instance)، می‌توانید `CaptchaStore` را با یک اسکریپت اتمیک Lua پیاده‌سازی کنید. استفاده از تگ هش `{id}` تضمین می‌کند هر دو کلید در یک Hash Slot در Redis Cluster قرار بگیرند:

```typescript
import { verifyCaptchaToken, CaptchaStore, StoreResult } from 'persian-captcha-kit/server';
import Redis from 'ioredis';

const redis = new Redis(process.env.REDIS_URL);

const RECORD_ATTEMPT_LUA = `
local attemptKey = KEYS[1]
local consumedKey = KEYS[2]
local maxAttempts = tonumber(ARGV[1])
local ttl = tonumber(ARGV[2])

if redis.call("EXISTS", consumedKey) == 1 then
  return {0, 0, 1}
end

local count = redis.call("INCR", attemptKey)
if count == 1 then
  redis.call("EXPIRE", attemptKey, ttl)
end

if count >= maxAttempts then
  redis.call("SET", consumedKey, "1", "EX", ttl)
end

if count > maxAttempts then
  return {0, 0, 0}
end

local remaining = maxAttempts - count
return {1, remaining, 0}
`;

const redisStore: CaptchaStore = {
  async recordAttempt(id: string, maxAttempts: number, ttlSeconds: number): Promise<StoreResult> {
    const attemptKey = `captcha:{${id}}:attempt`;
    const consumedKey = `captcha:{${id}}:consumed`;

    const [allowed, remaining, consumed] = (await redis.eval(
      RECORD_ATTEMPT_LUA,
      2,
      attemptKey,
      consumedKey,
      maxAttempts,
      ttlSeconds
    )) as [number, number, number];

    return {
      allowed: allowed === 1,
      attemptsRemaining: remaining,
      consumed: consumed === 1,
    };
  },

  async markConsumed(id: string, ttlSeconds: number): Promise<boolean> {
    const consumedKey = `captcha:{${id}}:consumed`;
    const res = await redis.set(consumedKey, '1', 'EX', ttlSeconds, 'NX');
    return res === 'OK';
  },
};

const result = await verifyCaptchaToken(token, userInput, {
  secret: process.env.CAPTCHA_SECRET,
  store: redisStore,
  maxAttempts: 3,
});
```

> ℹ️ مجموعه تست یکپارچه‌سازی خودکار پروژه، رفتار کلاستر را روی یک Redis Cluster چندگره‌ای واقعی بررسی می‌کند. تست توپولوژی نیازمند Redis 4.0+ است و روی Redis 7.0+ به‌صورت خودکار از `CLUSTER SHARDS` استفاده می‌کند.

### ۳. Next.js App Router (`app/api/captcha/route.ts`)

```typescript
import { createCaptchaHandler } from 'persian-captcha-kit/next';

export const runtime = 'nodejs';
export const dynamic = 'force-dynamic';

export const { GET } = createCaptchaHandler({
  secret: process.env.CAPTCHA_SECRET,
  ttlSeconds: 180,
  charCount: 6,
});
```

### ۴. سمت کلاینت (React / Next.js)

```tsx
'use client';

import React, { useState } from 'react';
import { PersianCaptcha } from 'persian-captcha-kit/react';

export default function LoginForm() {
  const [token, setToken] = useState('');
  const [code, setCode] = useState('');
  const [error, setError] = useState<string | null>(null);

  return (
    <form>
      <PersianCaptcha
        token={token}
        onTokenChange={setToken}
        code={code}
        onCodeChange={setCode}
        apiEndpoint="/api/captcha"
        error={error}
      />
    </form>
  );
}
```

## 🔢 توابع کمکی تبدیل ارقام

```typescript
import { toEnglishDigits, toPersianDigits } from 'persian-captcha-kit';

toEnglishDigits('۱۲۳۴۵۶'); // '123456'
toPersianDigits('123456'); // '۱۲۳۴۵۶'
```

## 🛡️ معماری و نکات امنیتی

### محدودهٔ کاربرد کپچا

**Persian Captcha Kit** برای تشخیص کاربر انسانی از اسکریپت‌های خودکار طراحی شده است، اما جایگزین محدودسازی نرخ درخواست در سطح شبکه (Rate Limiting مانند Cloudflare یا محدودیت بر اساس IP) و سیاست‌های قفل حساب کاربری نیست. در مسیرهای حساس، همیشه کپچا را در کنار Rate Limiting مناسب به کار ببرید.

### گره‌زدن به نشست کاربر (Session Binding)

به‌صورت پیش‌فرض، توکن‌های کپچا مستقل و stateless هستند. اگر مدل تهدید برنامهٔ شما نیازمند جلوگیری از انتقال توکن بین کلاینت‌های مختلف است، می‌توانید یک کلید اختصاصی از روی نشست سمت سرور مشتق کنید:

```typescript
import { createHmac } from 'node:crypto';
import { generateCaptcha, verifyCaptchaToken } from 'persian-captcha-kit/server';

function deriveSessionSecret(masterSecret: string, sessionId: string): string {
  return createHmac('sha256', masterSecret)
    .update(`persian-captcha-session:${sessionId}`)
    .digest('hex');
}

const sessionSecret = deriveSessionSecret(process.env.CAPTCHA_SECRET!, req.session.id);
const captcha = generateCaptcha({ secret: sessionSecret });

const verifySecret = deriveSessionSecret(process.env.CAPTCHA_SECRET!, req.session.id);
const result = await verifyCaptchaToken(token, code, { secret: verifySecret });
```

## 📜 مجوز و مشارکت

این پروژه با مجوز متن‌باز **MIT** منتشر شده است. برای مشاهدهٔ کد منبع، گزارش باگ یا مشارکت در توسعه، به [مخزن گیت‌هاب Persian Captcha Kit](https://github.com/alirostami01/persian-captcha-kit) سر بزنید.
