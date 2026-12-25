#!/bin/bash
set -euo pipefail
cd /comfyui
# Reassemble split models (container disk, ~1-2 min) if not present
[ -s models/diffusion_models/s3_w4a8.safetensors ] || cat /model-parts/s3_w4a8.part-* > models/diffusion_models/s3_w4a8.safetensors
[ -s models/text_encoders/qwen3vl_32b_minimax_h3_w4a8_int8down.safetensors ] || cat /model-parts/encoder.part-* > models/text_encoders/qwen3vl_32b_minimax_h3_w4a8_int8down.safetensors
exec /start.sh
