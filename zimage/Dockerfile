# Z-Image Turbo baked-model image, single-stage multi-connection build.
# Each part is its own layer (<6.1GB, under 10GB GHCR cap); entrypoint reassembles.
# syntax=docker/dockerfile:1
FROM runpod/worker-comfyui:5.10.0-base
USER root
WORKDIR /comfyui
RUN git fetch --depth 1 origin master && git checkout -f FETCH_HEAD \
 && /opt/venv/bin/pip install -r requirements.txt || true
COPY download.py /download.py
RUN mkdir -p models/diffusion_models models/text_encoders models/vae models/loras /model-parts custom_nodes
# z_image_turbo_bf16 12309866400 bytes
RUN python3 /download.py --connections 8 https://huggingface.co/Comfy-Org/z_image_turbo/resolve/main/split_files/diffusion_models/z_image_turbo_bf16.safetensors 0 5999999999 /model-parts/z_image_turbo_bf16.part-aa
RUN python3 /download.py --connections 8 https://huggingface.co/Comfy-Org/z_image_turbo/resolve/main/split_files/diffusion_models/z_image_turbo_bf16.safetensors 6000000000 11999999999 /model-parts/z_image_turbo_bf16.part-bb
RUN python3 /download.py --connections 8 https://huggingface.co/Comfy-Org/z_image_turbo/resolve/main/split_files/diffusion_models/z_image_turbo_bf16.safetensors 12000000000 12309866399 /model-parts/z_image_turbo_bf16.part-cc
# qwen_3_4b 8044982048 bytes
RUN python3 /download.py --connections 8 https://huggingface.co/Comfy-Org/z_image_turbo/resolve/main/split_files/text_encoders/qwen_3_4b.safetensors 0 5999999999 /model-parts/qwen_3_4b.part-aa
RUN python3 /download.py --connections 8 https://huggingface.co/Comfy-Org/z_image_turbo/resolve/main/split_files/text_encoders/qwen_3_4b.safetensors 6000000000 8044982047 /model-parts/qwen_3_4b.part-bb
# ae 335304388 bytes
RUN python3 /download.py --connections 8 https://huggingface.co/Comfy-Org/z_image_turbo/resolve/main/split_files/vae/ae.safetensors 0 335304387 models/vae/ae.safetensors
COPY entrypoint.sh /entrypoint.sh
RUN chmod +x /entrypoint.sh
CMD ["/entrypoint.sh"]
