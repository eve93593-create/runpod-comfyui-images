#!/bin/bash
set -euo pipefail
cd /comfyui
mkdir -p models/diffusion_models models/text_encoders models/vae models/loras
[ -s models/diffusion_models/minimax_h3_ref2va_pruned_int8_convrot.safetensors ] || cat /model-parts/ref2va.part-* > models/diffusion_models/minimax_h3_ref2va_pruned_int8_convrot.safetensors
[ -s models/text_encoders/qwen3vl_32b_minimax_h3_nvfp4_awq.safetensors ] || cat /model-parts/encoder.part-* > models/text_encoders/qwen3vl_32b_minimax_h3_nvfp4_awq.safetensors
exec /start.sh
