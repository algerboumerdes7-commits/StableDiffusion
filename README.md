---
title: Stable Diffusion 1.5 Arabic Studio
emoji: 🎨
colorFrom: purple
colorTo: pink
sdk: gradio
sdk_version: 5.29.1
app_file: app.py
pinned: false
---

# Stable Diffusion 1.5 — استوديو توليد الصور

واجهة عربية لتوليد الصور من الوصف النصي باستخدام Stable Diffusion 1.5 وDiffusers.

## التشغيل على Hugging Face Spaces
1. أنشئ Space جديداً واختر Gradio.
2. ارفع ملفات هذا المشروع أو اربط Space بمستودع GitHub.
3. اختر GPU مناسباً من إعدادات Hardware. تشغيل CPU ممكن لكنه بطيء جداً.
4. سيُحمّل التطبيق أوزان النموذج تلقائياً عند أول توليد.

النموذج: https://huggingface.co/stable-diffusion-v1-5/stable-diffusion-v1-5

## الملفات
- `app.py`: واجهة التوليد.
- `requirements.txt`: المكتبات المطلوبة.
- `.gitignore`: الملفات المحلية المستثناة.

## ملاحظات
- GitHub يستضيف الكود ولا يشغّل النموذج ولا يوفر GPU.
- أوزان النموذج كبيرة؛ لذلك لا تُرفع إلى GitHub، بل تُحمّل من Hugging Face عند التشغيل.
- موارد GPU على منصات الاستضافة قد تكون مدفوعة أو محدودة.
- راجع بطاقة النموذج وترخيص CreativeML OpenRAIL-M قبل الاستخدام أو إعادة التوزيع.
- فاحص السلامة الافتراضي في Diffusers متروك مفعّلاً.
