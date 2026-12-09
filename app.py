import random
from functools import lru_cache

import gradio as gr
import torch
from diffusers import StableDiffusionPipeline

MODEL_ID = "stable-diffusion-v1-5/stable-diffusion-v1-5"


@lru_cache(maxsize=1)
def load_pipeline():
    device = "cuda" if torch.cuda.is_available() else "cpu"
    dtype = torch.float16 if device == "cuda" else torch.float32
    pipe = StableDiffusionPipeline.from_pretrained(
        MODEL_ID,
        torch_dtype=dtype,
        use_safetensors=True,
    )
    pipe = pipe.to(device)
    pipe.enable_attention_slicing()
    if hasattr(pipe, "enable_vae_slicing"):
        pipe.enable_vae_slicing()
    return pipe, device


def generate(prompt, negative_prompt, steps, guidance, seed):
    prompt = (prompt or "").strip()
    if not prompt:
        raise gr.Error("اكتب وصفاً للصورة أولاً.")
    if len(prompt) > 1500:
        raise gr.Error("الوصف طويل جداً. اختصره إلى 1500 حرف.")
    try:
        pipe, device = load_pipeline()
        actual_seed = random.randint(0, 2**31 - 1) if int(seed) < 0 else int(seed)
        generator = torch.Generator(device=device).manual_seed(actual_seed)
        result = pipe(
            prompt=prompt,
            negative_prompt=(negative_prompt or "").strip() or None,
            num_inference_steps=int(steps),
            guidance_scale=float(guidance),
            width=512,
            height=512,
            generator=generator,
        )
        return result.images[0], f"اكتمل التوليد — Seed: {actual_seed} — الجهاز: {device}"
    except gr.Error:
        raise
    except Exception as exc:
        raise gr.Error(f"تعذر توليد الصورة: {type(exc).__name__}: {exc}")


with gr.Blocks(title="Stable Diffusion 1.5") as demo:
    gr.Markdown(
        """
        # 🎨 استوديو Stable Diffusion 1.5
        اكتب وصفاً للصورة باللغة الإنجليزية للحصول عادةً على نتائج أفضل، ثم اضغط «توليد الصورة».
        النموذج يُحمّل عند أول طلب، وقد يستغرق ذلك عدة دقائق.
        """
    )
    with gr.Row():
        with gr.Column():
            prompt = gr.Textbox(
                label="وصف الصورة",
                placeholder="A cinematic photo of an old city at sunset, highly detailed...",
                lines=5,
            )
            negative = gr.Textbox(
                label="ما الذي تريد تجنّبه؟",
                placeholder="blurry, low quality, distorted...",
                lines=2,
            )
            with gr.Row():
                steps = gr.Slider(10, 40, value=25, step=1, label="خطوات التوليد")
                guidance = gr.Slider(1, 12, value=7.5, step=0.5, label="قوة الالتزام بالوصف")
            seed = gr.Number(value=-1, precision=0, label="Seed (-1 لاختيار عشوائي)")
            run = gr.Button("✨ توليد الصورة", variant="primary")
        with gr.Column():
            output = gr.Image(label="الصورة الناتجة", type="pil")
            status = gr.Textbox(label="الحالة", interactive=False)
    run.click(
        fn=generate,
        inputs=[prompt, negative, steps, guidance, seed],
        outputs=[output, status],
    )
    gr.Markdown(
        "ملاحظة: يلزم GPU للحصول على سرعة مناسبة. تشغيل CPU مدعوم لكنه بطيء جداً. "
        "يظل فاحص السلامة الافتراضي في Diffusers مفعّلاً."
    )

if __name__ == "__main__":
    demo.queue().launch()
