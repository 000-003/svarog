# MANIFEST DES MODÈLES — Multi-LLM Autonome

## Modèles recommandés (GGUF Q4_K_M)

| Modèle | Paramètres | Fichier GGUF | RAM | Rôle |
|---|---|---|---|---|
| **Phi-3-mini-4k** | 3.8B | `Phi-3-mini-4k-instruct.Q4_K_M.gguf` | ~2.2 GB | Raisonnement, planification |
| **DeepSeek-Coder-1.3B** | 1.3B | `deepseek-coder-1.3b-instruct.Q4_K_M.gguf` | ~0.8 GB | Code (primaire) |
| **Qwen2.5-Coder-1.5B** | 1.5B | `qwen2.5-coder-1.5b-instruct.Q4_K_M.gguf` | ~0.9 GB | Code (secondaire) |
| **TinyLlama-1.1B** | 1.1B | `tinyllama-1.1b-chat-v1.0.Q4_K_M.gguf` | ~0.7 GB | Fallback général |
| **SmolLM-360M** | 360M | `smollm-360m-instruct.Q4_K_M.gguf` | ~0.3 GB | Routage rapide |
| **all-MiniLM-L6-v2** | 22M | (ONNX/SentenceTransformer) | ~0.1 GB | Embeddings |

**Total estimé :** ~5.0 GB RAM, ~4.0 GB disque

## Liens de téléchargement (HuggingFace)

```bash
# Phi-3-mini-4k
wget https://huggingface.co/microsoft/Phi-3-mini-4k-instruct-gguf/resolve/main/Phi-3-mini-4k-instruct-q4.gguf

# DeepSeek-Coder-1.3B
wget https://huggingface.co/TheBloke/deepseek-coder-1.3b-instruct-GGUF/resolve/main/deepseek-coder-1.3b-instruct.Q4_K_M.gguf

# Qwen2.5-Coder-1.5B
wget https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct-GGUF/resolve/main/qwen2.5-coder-1.5b-instruct-q4_k_m.gguf

# TinyLlama-1.1B
wget https://huggingface.co/TheBloke/TinyLlama-1.1B-Chat-v1.0-GGUF/resolve/main/tinyllama-1.1b-chat-v1.0.Q4_K_M.gguf

# SmolLM-360M (format GGUF - TheBloke)
wget https://huggingface.co/TheBloke/SmolLM-360M-Instruct-GGUF/resolve/main/smollm-360m-instruct.Q4_K_M.gguf
```

## Alternatives si RAM limitée

| Configuration | RAM | Modèles |
|---|---|---|
| **Mini** | ~1.5 GB | TinyLlama + SmolLM + Embeddings |
| **Standard** | ~4 GB | Phi-3 + DeepSeek-Coder + TinyLlama + Embeddings |
| **Complet** | ~6 GB | Phi-3 + DeepSeek + Qwen-Coder + TinyLlama + SmolLM + Embeddings |

## Quantization Guide

| Quant | Taille/GByte | Qualité |
|---|---|---|
| Q2_K | ~0.4x | Faible (perte ~10%) |
| Q3_K_M | ~0.5x | Acceptable |
| Q4_K_M | ~0.6x | **Recommandé** (perte ~1%) |
| Q5_K_M | ~0.7x | Haute |
| Q8_0 | ~1.0x | Original (perte ~0.1%) |
| F16 | ~2.0x | Pleine précision |
