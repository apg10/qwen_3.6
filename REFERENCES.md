# Referencias

- Qwen: https://huggingface.co/Qwen/Qwen3.6-35B-A3B (sampling, thinking, visión, vídeo).
- llama.cpp servidor: https://github.com/ggml-org/llama.cpp/blob/master/tools/server/README.md
- Decodificación especulativa: https://github.com/ggml-org/llama.cpp/blob/master/docs/speculative.md
- Implementación: https://github.com/ggml-org/llama.cpp/blob/master/common/speculative.cpp
- Conversión Qwen: https://github.com/ggml-org/llama.cpp/blob/master/conversion/qwen.py
- DFlash original: https://huggingface.co/z-lab/Qwen3.6-35B-A3B-DFlash
- DFlash GGUF: https://huggingface.co/williamliao/Qwen3.6-35B-A3B-DFlash-GGUF
- DFlash código: https://github.com/z-lab/dflash
- Bonsai: https://huggingface.co/prism-ml/Ternary-Bonsai-2-27B-gguf
- OpenCode configuración: https://opencode.ai/docs/config/

Las URLs master cambian. El binario de llama.cpp usado localmente se identificó como0.4.1-dev, commit161755f29; el binario PrismML como b10777-e3de71522. Las referencias upstream no sustituyen la identificación de la versión local. La procedencia y commit exactos de Strata no quedaron completos en los informes; limitación de reproducción.

## Actualización Qwen 4 (2026-12-11)

- Modelo oficial: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Runtime usado: https://github.com/ggml-org/llama.cpp/releases/tag/b12973
- Caché MoE (documentación mutable): https://github.com/ggml-org/llama.cpp/blob/master/docs/moe-cache.md
- Identidades fijadas y hashes: [manifiesto Qwen 4](results/qwen4-2026-12-11/model-manifest.json).
