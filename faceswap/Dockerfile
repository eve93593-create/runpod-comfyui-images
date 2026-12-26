# MiniMax H3 REF2VA FaceSwap baked-model image, single-stage multi-connection build.
# Each part is its own layer (<6.1GB, under 10GB GHCR cap); entrypoint reassembles.
# syntax=docker/dockerfile:1
FROM runpod/worker-comfyui:5.10.0-base
USER root
WORKDIR /comfyui
RUN git fetch --depth 1 origin master && git checkout -f FETCH_HEAD \
 && /opt/venv/bin/pip install -r requirements.txt || true
COPY download.py /download.py
RUN mkdir -p models/diffusion_models models/text_encoders models/vae models/loras /model-parts custom_nodes
# ref2va 20970379616 bytes
RUN python3 /download.py --connections 8 https://huggingface.co/Comfy-Org/MiniMax-H3/resolve/main/diffusion_models/minimax_h3_ref2va_pruned_int8_convrot.safetensors 0 5999999999 /model-parts/ref2va.part-aa
RUN python3 /download.py --connections 8 https://huggingface.co/Comfy-Org/MiniMax-H3/resolve/main/diffusion_models/minimax_h3_ref2va_pruned_int8_convrot.safetensors 6000000000 11999999999 /model-parts/ref2va.part-bb
RUN python3 /download.py --connections 8 https://huggingface.co/Comfy-Org/MiniMax-H3/resolve/main/diffusion_models/minimax_h3_ref2va_pruned_int8_convrot.safetensors 12000000000 17999999999 /model-parts/ref2va.part-cc
RUN python3 /download.py --connections 8 https://huggingface.co/Comfy-Org/MiniMax-H3/resolve/main/diffusion_models/minimax_h3_ref2va_pruned_int8_convrot.safetensors 18000000000 20970379615 /model-parts/ref2va.part-dd
# encoder 15687142551 bytes
RUN python3 /download.py --connections 8 https://huggingface.co/Comfy-Org/MiniMax-H3/resolve/main/text_encoders/qwen3vl_32b_minimax_h3_nvfp4_awq.safetensors 0 5999999999 /model-parts/encoder.part-aa
RUN python3 /download.py --connections 8 https://huggingface.co/Comfy-Org/MiniMax-H3/resolve/main/text_encoders/qwen3vl_32b_minimax_h3_nvfp4_awq.safetensors 6000000000 11999999999 /model-parts/encoder.part-bb
RUN python3 /download.py --connections 8 https://huggingface.co/Comfy-Org/MiniMax-H3/resolve/main/text_encoders/qwen3vl_32b_minimax_h3_nvfp4_awq.safetensors 12000000000 15687142550 /model-parts/encoder.part-cc
# video_vae 5207808496 bytes
RUN python3 /download.py --connections 8 https://huggingface.co/Comfy-Org/MiniMax-H3/resolve/main/vae/minimax_h3_video_vae_fp16.safetensors 0 5207808495 models/vae/minimax_h3_video_vae_fp16.safetensors
# audio_vae 605254808 bytes
RUN python3 /download.py --connections 8 https://huggingface.co/Comfy-Org/MiniMax-H3/resolve/main/vae/minimax_h3_audio_vae_fp32.safetensors 0 605254807 models/vae/minimax_h3_audio_vae_fp32.safetensors
# turbo_lora 1956193000 bytes
RUN python3 /download.py --connections 8 https://huggingface.co/lightx2v/Minimax-h3-Turbo/resolve/main/minimax_h3_ref2v_turbo_8step_v1.0_768p_comfyui_bf16.safetensors 0 1956192999 models/loras/minimax_h3_ref2v_turbo_8step_v1.0_768p_comfyui_bf16.safetensors
# faceswap_lora 65623904 bytes
RUN python3 /download.py --connections 8 https://huggingface.co/UntMods/FaceSwap_MiniMaxH3_REF2VA/resolve/main/SS_FaceSwap_MiniMax_H3_REF2VA.safetensors 0 65623903 models/loras/SS_FaceSwap_MiniMax_H3_REF2VA.safetensors
RUN git clone --depth 1 https://github.com/ostris/ComfyUI-AIToolkit-MiniMaxH3 custom_nodes/ComfyUI-AIToolkit-MiniMaxH3
COPY entrypoint.sh /entrypoint.sh
RUN chmod +x /entrypoint.sh
CMD ["/entrypoint.sh"]
