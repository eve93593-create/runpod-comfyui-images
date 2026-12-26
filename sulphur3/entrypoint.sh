#!/bin/bash
set -euo pipefail
cd /comfyui
mkdir -p models/diffusion_models models/text_encoders models/h3_correctors
# Reassemble split models (container disk, ~1-2 min) if not present.
# Part names sort lexicographically (aa, ab, ac, ad) = original order.
[ -s models/diffusion_models/s3_w4a8.safetensors ] || cat /model-parts/s3_w4a8.part-* > models/diffusion_models/s3_w4a8.safetensors
[ -s models/text_encoders/qwen3vl_32b_minimax_h3_w4a8_int8down.safetensors ] || cat /model-parts/encoder.part-* > models/text_encoders/qwen3vl_32b_minimax_h3_w4a8_int8down.safetensors
[ -s models/h3_correctors/s3_corrector.safetensors ] || cat /model-parts/corrector.part-* > models/h3_correctors/s3_corrector.safetensors
exec /start.sh
