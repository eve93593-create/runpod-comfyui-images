# Sulphur-3 baked-model image, FALLBACK optimized build (single stage).
# Same layout as the original Dockerfile, but each part downloads with
# 8 parallel connections + resume/retry (download.py). No stage/final
# duplication, so peak builder disk stays ~base + 44.6GB. Use this if the
# multi-stage Dockerfile risks running out of runner disk.
# Each part is its own layer (<6.1GB, under the 10GB GHCR layer cap).
# syntax=docker/dockerfile:1
FROM runpod/worker-comfyui:5.10.0-base
USER root
WORKDIR /comfyui
RUN git fetch --depth 1 origin master && git checkout -f FETCH_HEAD \
 && /opt/venv/bin/pip install -r requirements.txt || true
COPY download.py /download.py
RUN mkdir -p models/diffusion_models models/text_encoders models/vae models/h3_correctors /model-parts custom_nodes
# Sulphur-3 W4A8 main model 11.43GB, 2 parts
RUN python3 /download.py --connections 8 https://huggingface.co/SulphurAI/Sulphur-3/resolve/main/quantized/s3_w4a8.safetensors 0 5999999999 /model-parts/s3_w4a8.part-aa
RUN python3 /download.py --connections 8 https://huggingface.co/SulphurAI/Sulphur-3/resolve/main/quantized/s3_w4a8.safetensors 6000000000 11433462055 /model-parts/s3_w4a8.part-ab
# Qwen3-VL encoder W4A8-int8down 19.34GB, 4 parts
RUN python3 /download.py --connections 8 https://huggingface.co/JoaoZaokk/10Eros-Max-beta6-W4A8-ConvRot/resolve/main/text_encoders/qwen3vl_32b_minimax_h3_w4a8_int8down.safetensors 0 5999999999 /model-parts/encoder.part-aa
RUN python3 /download.py --connections 8 https://huggingface.co/JoaoZaokk/10Eros-Max-beta6-W4A8-ConvRot/resolve/main/text_encoders/qwen3vl_32b_minimax_h3_w4a8_int8down.safetensors 6000000000 11999999999 /model-parts/encoder.part-ab
RUN python3 /download.py --connections 8 https://huggingface.co/JoaoZaokk/10Eros-Max-beta6-W4A8-ConvRot/resolve/main/text_encoders/qwen3vl_32b_minimax_h3_w4a8_int8down.safetensors 12000000000 17999999999 /model-parts/encoder.part-ac
RUN python3 /download.py --connections 8 https://huggingface.co/JoaoZaokk/10Eros-Max-beta6-W4A8-ConvRot/resolve/main/text_encoders/qwen3vl_32b_minimax_h3_w4a8_int8down.safetensors 18000000000 19342626655 /model-parts/encoder.part-ad
# VAE + corrector (corrector 7.99GB split in 2, layers <6.1GB)
RUN python3 /download.py --connections 8 https://huggingface.co/Comfy-Org/MiniMax-H3/resolve/main/vae/minimax_h3_video_vae_fp16.safetensors 0 5207808495 models/vae/minimax_h3_video_vae_fp16.safetensors
RUN python3 /download.py --connections 8 https://huggingface.co/Comfy-Org/MiniMax-H3/resolve/main/vae/minimax_h3_audio_vae_fp32.safetensors 0 605254807 models/vae/minimax_h3_audio_vae_fp32.safetensors
RUN python3 /download.py --connections 8 https://huggingface.co/SulphurAI/Sulphur-3/resolve/main/s3_corrector.safetensors 0 3999999999 /model-parts/corrector.part-aa
RUN python3 /download.py --connections 8 https://huggingface.co/SulphurAI/Sulphur-3/resolve/main/s3_corrector.safetensors 4000000000 7988398519 /model-parts/corrector.part-ab
RUN python3 /download.py https://huggingface.co/SulphurAI/Sulphur-3/resolve/main/S3_ComfyUI.zip 0 -1 /tmp/S3_ComfyUI.zip \
 && python3 -c "import zipfile;zipfile.ZipFile('/tmp/S3_ComfyUI.zip').extractall('custom_nodes')" && rm /tmp/S3_ComfyUI.zip
COPY entrypoint.sh /entrypoint.sh
RUN chmod +x /entrypoint.sh
CMD ["/entrypoint.sh"]
