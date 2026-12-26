#!/bin/bash
set -euo pipefail
cd /comfyui
mkdir -p models/diffusion_models models/text_encoders models/vae models/loras
[ -s models/diffusion_models/z_image_turbo_bf16.safetensors ] || cat /model-parts/z_image_turbo_bf16.part-* > models/diffusion_models/z_image_turbo_bf16.safetensors
[ -s models/text_encoders/qwen_3_4b.safetensors ] || cat /model-parts/qwen_3_4b.part-* > models/text_encoders/qwen_3_4b.safetensors
exec /start.sh
