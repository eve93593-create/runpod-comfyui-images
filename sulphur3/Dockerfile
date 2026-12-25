# Sulphur-3 (MiniMax H3 uncensored fine-tune) baked-model image for RunPod Serverless
# Models >10GB are split into <10GB parts (GHCR layer cap); entrypoint reassembles.
FROM runpod/worker-comfyui:5.10.0-base
USER root
WORKDIR /comfyui
RUN git fetch --depth 1 origin master && git checkout -f FETCH_HEAD \
 && /opt/venv/bin/pip install -r requirements.txt || true
RUN mkdir -p models/diffusion_models models/text_encoders models/vae models/h3_correctors /model-parts custom_nodes
# Sulphur-3 W4A8 main model 11.43GB -> split
RUN wget -q -O /tmp/s3.safetensors https://huggingface.co/SulphurAI/Sulphur-3/resolve/main/quantized/s3_w4a8.safetensors \
 && split -b 6000M /tmp/s3.safetensors /model-parts/s3_w4a8.part- && rm /tmp/s3.safetensors
# Qwen3-VL encoder W4A8-int8down 19.3GB -> split
RUN wget -q -O /tmp/enc.safetensors https://huggingface.co/JoaoZaokk/10Eros-Max-beta6-W4A8-ConvRot/resolve/main/text_encoders/qwen3vl_32b_minimax_h3_w4a8_int8down.safetensors \
 && split -b 6000M /tmp/enc.safetensors /model-parts/encoder.part- && rm /tmp/enc.safetensors
RUN wget -q -O models/vae/minimax_h3_video_vae_fp16.safetensors https://huggingface.co/Comfy-Org/MiniMax-H3/resolve/main/vae/minimax_h3_video_vae_fp16.safetensors \
 && wget -q -O models/vae/minimax_h3_audio_vae_fp32.safetensors https://huggingface.co/Comfy-Org/MiniMax-H3/resolve/main/vae/minimax_h3_audio_vae_fp32.safetensors \
 && wget -q -O models/h3_correctors/s3_corrector.safetensors https://huggingface.co/SulphurAI/Sulphur-3/resolve/main/s3_corrector.safetensors \
 && wget -q -O /tmp/S3_ComfyUI.zip https://huggingface.co/SulphurAI/Sulphur-3/resolve/main/S3_ComfyUI.zip \
 && python3 -c "import zipfile;zipfile.ZipFile('/tmp/S3_ComfyUI.zip').extractall('custom_nodes')" && rm /tmp/S3_ComfyUI.zip
COPY entrypoint.sh /entrypoint.sh
RUN chmod +x /entrypoint.sh
CMD ["/entrypoint.sh"]
