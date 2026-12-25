# Sulphur-3 (MiniMax H3 uncensored fine-tune) baked-model image for RunPod Serverless
# Each model part is its own layer (<10GB GHCR layer cap) via HTTP Range download,
# so no full-file + split duplication on the builder disk. Entrypoint reassembles.
FROM runpod/worker-comfyui:5.10.0-base
USER root
WORKDIR /comfyui
RUN git fetch --depth 1 origin master && git checkout -f FETCH_HEAD \
 && /opt/venv/bin/pip install -r requirements.txt || true
RUN mkdir -p models/diffusion_models models/text_encoders models/vae models/h3_correctors /model-parts custom_nodes
# Sulphur-3 W4A8 main model 11.43GB, 2 parts
RUN curl -fsSL -r 0-5999999999 -o /model-parts/s3_w4a8.part-aa https://huggingface.co/SulphurAI/Sulphur-3/resolve/main/quantized/s3_w4a8.safetensors
RUN curl -fsSL -r 6000000000-11433462055 -o /model-parts/s3_w4a8.part-ab https://huggingface.co/SulphurAI/Sulphur-3/resolve/main/quantized/s3_w4a8.safetensors
# Qwen3-VL encoder W4A8-int8down 19.34GB, 4 parts
RUN curl -fsSL -r 0-5999999999 -o /model-parts/encoder.part-aa https://huggingface.co/JoaoZaokk/10Eros-Max-beta6-W4A8-ConvRot/resolve/main/text_encoders/qwen3vl_32b_minimax_h3_w4a8_int8down.safetensors
RUN curl -fsSL -r 6000000000-11999999999 -o /model-parts/encoder.part-ab https://huggingface.co/JoaoZaokk/10Eros-Max-beta6-W4A8-ConvRot/resolve/main/text_encoders/qwen3vl_32b_minimax_h3_w4a8_int8down.safetensors
RUN curl -fsSL -r 12000000000-17999999999 -o /model-parts/encoder.part-ac https://huggingface.co/JoaoZaokk/10Eros-Max-beta6-W4A8-ConvRot/resolve/main/text_encoders/qwen3vl_32b_minimax_h3_w4a8_int8down.safetensors
RUN curl -fsSL -r 18000000000-19342626655 -o /model-parts/encoder.part-ad https://huggingface.co/JoaoZaokk/10Eros-Max-beta6-W4A8-ConvRot/resolve/main/text_encoders/qwen3vl_32b_minimax_h3_w4a8_int8down.safetensors
# VAE + corrector, one file per layer
RUN curl -fsSL -o models/vae/minimax_h3_video_vae_fp16.safetensors https://huggingface.co/Comfy-Org/MiniMax-H3/resolve/main/vae/minimax_h3_video_vae_fp16.safetensors
RUN curl -fsSL -o models/vae/minimax_h3_audio_vae_fp32.safetensors https://huggingface.co/Comfy-Org/MiniMax-H3/resolve/main/vae/minimax_h3_audio_vae_fp32.safetensors
RUN curl -fsSL -o models/h3_correctors/s3_corrector.safetensors https://huggingface.co/SulphurAI/Sulphur-3/resolve/main/s3_corrector.safetensors
RUN curl -fsSL -o /tmp/S3_ComfyUI.zip https://huggingface.co/SulphurAI/Sulphur-3/resolve/main/S3_ComfyUI.zip \
 && python3 -c "import zipfile;zipfile.ZipFile('/tmp/S3_ComfyUI.zip').extractall('custom_nodes')" && rm /tmp/S3_ComfyUI.zip
COPY entrypoint.sh /entrypoint.sh
RUN chmod +x /entrypoint.sh
CMD ["/entrypoint.sh"]
