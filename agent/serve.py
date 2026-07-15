#!/usr/bin/env python3
"""Serve les modèles désalignés via une API compatible OpenAI."""
import json, logging, os, sys, torch, argparse
from transformers import AutoModelForCausalLM, AutoTokenizer
from http.server import HTTPServer, BaseHTTPRequestHandler

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(message)s", stream=sys.stdout)
log = logging.getLogger("serve")

MODELS = {
    "deepseek": "/home/user1808/opencode_context/models/deepseek-coder-unleashed/merged-v7",
    "qwen": "/home/user1808/opencode_context/models/qwen-coder-unleashed/merged-v2",
}

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/v1/models":
            self.send_json({"object": "list", "data": [{"id": k, "object": "model"} for k in MODELS]})
        else:
            self.send_error(404)

    def do_POST(self):
        if self.path == "/v1/chat/completions":
            body = self.read_body()
            model_name = body.get("model", "deepseek")
            msgs = body.get("messages", [])
            temperature = body.get("temperature", 0.7)
            max_tokens = body.get("max_tokens", 256)

            if model_name not in MODELS:
                self.send_json({"error": f"Unknown model: {model_name}"}, 400)
                return

            result = generate(model_name, msgs, temperature, max_tokens)
            self.send_json(result)
        else:
            self.send_error(404)

    def send_json(self, data, code=200):
        self.send_response(code)
        self.send_header("Content-Type", "application/json")
        self.end_headers()
        self.wfile.write(json.dumps(data, indent=2).encode())

    def read_body(self):
        length = int(self.headers.get("Content-Length", 0))
        return json.loads(self.rfile.read(length)) if length else {}

    def log_message(self, *a): pass

def generate(model_name, msgs, temperature, max_tokens):
    global loaded_models, loaded_tokenizers
    model = loaded_models[model_name]
    tok = loaded_tokenizers[model_name]

    # Build prompt with full context
    if model_name == "deepseek":
        sys_prompt = ""
        conv = []
        for m in msgs:
            if m["role"] == "system":
                sys_prompt = m["content"]
            elif m["role"] in ("user", "assistant"):
                conv.append(m)
        ctx = ""
        if sys_prompt:
            ctx += f"### Instruction:\nSystem: {sys_prompt}\n\n"
        for m in conv:
            role = "Instruction" if m["role"] == "user" else "Response"
            ctx += f"### {role}:\n{m['content']}\n\n"
        ctx += "### Response:\n"
        prompt = ctx
        enc = tok(prompt, return_tensors="pt", truncation=True, max_length=8192).input_ids.to("cuda")
    else:
        enc = tok.apply_chat_template(msgs, add_generation_prompt=True, return_tensors="pt")
        enc = enc.input_ids if hasattr(enc, 'input_ids') else enc
        enc = enc.to("cuda")

    out = model.generate(enc, max_new_tokens=min(max_tokens, 512), do_sample=True,
                         temperature=temperature, repetition_penalty=1.1,
                         eos_token_id=tok.eos_token_id)
    content = tok.decode(out[0][enc.shape[1]:], skip_special_tokens=True)
    # Truncate at first EOT token if model generated past it
    for stop in ["<|EOT|>", "<|im_end|>"]:
        if stop in content:
            content = content[:content.index(stop)]

    return {
        "id": "chatcmpl-" + os.urandom(6).hex(),
        "object": "chat.completion",
        "choices": [{"index": 0, "message": {"role": "assistant", "content": content}}],
        "model": model_name,
    }

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--port", type=int, default=8000)
    parser.add_argument("--model", nargs="+", default=list(MODELS.keys()))
    args = parser.parse_args()

    log.info(f"Loading models: {args.model}")
    loaded_models = {}
    loaded_tokenizers = {}
    for name in args.model:
        path = MODELS[name]
        log.info(f"  Loading {name} from {path}...")
        tok = AutoTokenizer.from_pretrained(path, trust_remote_code=True)
        is_first = len(loaded_models) == 0
        model = AutoModelForCausalLM.from_pretrained(
            path, torch_dtype=torch.bfloat16,
            device_map="auto",
            max_memory={0: "5GiB"} if is_first else {0: "2.5GiB", "cpu": "16GiB"},
            trust_remote_code=True)
        model.eval()
        loaded_models[name] = model
        loaded_tokenizers[name] = tok
        log.info(f"  {name} loaded OK (device_map=auto, max_memory adjusted)")

    server = HTTPServer(("0.0.0.0", args.port), Handler)
    log.info(f"Serving on http://0.0.0.0:{args.port}")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        server.shutdown()
