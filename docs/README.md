# Documentation index

Index of the llama.cpp documentation, organized into guides, reference, architecture and support sections.

**Who it is for:** Anyone looking for a llama.cpp document or moving from an old documentation path.

**Prerequisites:** None.

## Where to start

| Goal | Page |
| --- | --- |
| Install a pre-built package | [Install pre-built version of llama.cpp](guides/install.md) |
| Build from source | [Build llama.cpp locally](guides/build.md) |
| Build with a GPU or accelerator | [Build llama.cpp with accelerated backends](guides/build-backends.md) |
| Prepare a GGUF model | [Obtaining and quantizing models](guides/models.md) |
| Add a new model architecture | [Add a new model architecture to `llama.cpp`](guides/add-model.md) |
| Fix slow token generation | [Token generation performance troubleshooting](guides/performance-troubleshooting.md) |
| Look up a feature or backend | [Multimodal](reference/multimodal.md) |
| Understand parser internals | [Architecture overview](architecture/overview.md) |
| Propose an architectural decision | [ADR template](adr/template.md) |
| Build a knowledge base for an agent | [LLM knowledge base](llm/llm-kb.md) |

## Directory intents

| Directory | Contains |
| --- | --- |
| `guides/` | How-to pages for building, installing and running llama.cpp. |
| `reference/` | Descriptive pages about features, backends and interfaces. |
| `architecture/` | Explanations of internals, mainly the chat output parsers. |
| `adr/` | Immutable architecture decision records. |
| `issues/` | Pointers to the upstream GitHub issue tracker. |
| `llm/` | Documentation rules and the knowledge base build. |

`docs/ops.md` and `docs/ops/*.csv` are generated from `scripts/create_ops_docs.py`. The workflow that regenerates them requires the file to remain byte-for-byte unchanged, so those files do not carry the standard page template.

## All pages

### Guides

Step-by-step instructions.

- [Add a new model architecture to `llama.cpp`](guides/add-model.md)
- [Android](guides/android.md)
- [Build llama.cpp with accelerated backends](guides/build-backends.md)
- [Build profiling](guides/build-profiling.md)
- [Build llama.cpp locally (for RISC-V SpacemiT)](guides/build-riscv64-spacemit.md)
- [Build llama.cpp locally (for s390x)](guides/build-s390x.md)
- [Build llama.cpp locally](guides/build.md)
- [Setting Up CUDA on Fedora](guides/cuda-fedora.md)
- [Debugging Tests Tips](guides/debugging-tests.md)
- [Docker](guides/docker.md)
- [Install pre-built version of llama.cpp](guides/install.md)
- [LLGuidance Support in llama.cpp](guides/llguidance.md)
- [Obtaining and quantizing models](guides/models.md)
- [MoE cache](guides/moe-cache.md)
- [Using multiple GPUs with llama.cpp](guides/multi-gpu.md)
- [Token generation performance troubleshooting](guides/performance-troubleshooting.md)
- [Release process](guides/release.md)
- [Snapdragon-based Linux devices](guides/snapdragon-linux.md)
- [Snapdragon-based Windows devices](guides/snapdragon-windows.md)
- [XCFramework](guides/xcframework.md)

### Reference

Descriptions of features, models and backends.

- [AMD AOCL-BLAS](reference/backend-aocl.md)
- [BLIS Installation Manual](reference/backend-blis.md)
- [llama.cpp for CANN](reference/backend-cann.md)
- [llama.cpp for ET](reference/backend-et.md)
- [llama.cpp for OpenCL](reference/backend-opencl.md)
- [OpenVINO Backend for llama.cpp](reference/backend-openvino.md)
- [Hexagon backend developer details](reference/backend-snapdragon-developer.md)
- [Snapdragon-based devices](reference/backend-snapdragon.md)
- [llama.cpp for SYCL](reference/backend-sycl.md)
- [GGML-VirtGPU Backend Configuration](reference/backend-virgpu-configuration.md)
- [Development and Testing](reference/backend-virgpu-development.md)
- [GGML-VirtGPU Backend](reference/backend-virgpu.md)
- [llama.cpp for IBM zDNN Accelerator](reference/backend-zdnn.md)
- [llama.cpp for AMD ZenDNN](reference/backend-zendnn.md)
- [Completions](reference/completions.md)
- [Function Calling](reference/function-calling.md)
- [Gemma 3 vision](reference/multimodal-gemma3.md)
- [GLMV-EDGE](reference/multimodal-glmedge.md)
- [Granite Vision](reference/multimodal-granite-vision.md)
- [LLaVA](reference/multimodal-llava.md)
- [MiniCPM-V and MiniCPM-o models](reference/multimodal-minicpm.md)
- [MobileVLM](reference/multimodal-mobilevlm.md)
- [Text-to-speech (TTS)](reference/multimodal-tts.md)
- [Multimodal](reference/multimodal.md)
- [llama.cpp INI Presets](reference/preset.md)
- [Speculative Decoding](reference/speculative-decoding.md)
- [TTS normalization patterns](reference/tts-norm-patterns.md)

### Architecture

Parser and design explanations.

- [Auto-Parser Architecture](architecture/auto-parser.md)
- [Architecture overview](architecture/overview.md)
- [Parsing Model Output](architecture/parsing.md)

### ADR

Decision records and their template.

- [Architecture decision records](adr/index.md)
- [ADR template](adr/template.md)

### LLM

Agent-facing rules and bundle documentation.

- [Documentation rules for agents](llm/docs-rules.md)
- [LLM knowledge base](llm/llm-kb.md)

### Issues

Where to report bugs and requests.

- [Issues index](issues/README.md)
- [Generated operations reference](ops.md)

## Old paths

Every moved page keeps a redirect stub at its old path. The stubs are excluded from the page template and from the generated knowledge base.

| Old path | New path |
| --- | --- |
| `docs/android.md` | [docs/guides/android.md](guides/android.md) |
| `docs/autoparser.md` | [docs/architecture/auto-parser.md](architecture/auto-parser.md) |
| `docs/backend/AOCL.md` | [docs/reference/backend-aocl.md](reference/backend-aocl.md) |
| `docs/backend/BLIS.md` | [docs/reference/backend-blis.md](reference/backend-blis.md) |
| `docs/backend/CANN.md` | [docs/reference/backend-cann.md](reference/backend-cann.md) |
| `docs/backend/CUDA-FEDORA.md` | [docs/guides/cuda-fedora.md](guides/cuda-fedora.md) |
| `docs/backend/ET.md` | [docs/reference/backend-et.md](reference/backend-et.md) |
| `docs/backend/OPENCL.md` | [docs/reference/backend-opencl.md](reference/backend-opencl.md) |
| `docs/backend/OPENVINO.md` | [docs/reference/backend-openvino.md](reference/backend-openvino.md) |
| `docs/backend/SYCL.md` | [docs/reference/backend-sycl.md](reference/backend-sycl.md) |
| `docs/backend/VirtGPU.md` | [docs/reference/backend-virgpu.md](reference/backend-virgpu.md) |
| `docs/backend/VirtGPU/configuration.md` | [docs/reference/backend-virgpu-configuration.md](reference/backend-virgpu-configuration.md) |
| `docs/backend/VirtGPU/development.md` | [docs/reference/backend-virgpu-development.md](reference/backend-virgpu-development.md) |
| `docs/backend/ZenDNN.md` | [docs/reference/backend-zendnn.md](reference/backend-zendnn.md) |
| `docs/backend/snapdragon/README.md` | [docs/reference/backend-snapdragon.md](reference/backend-snapdragon.md) |
| `docs/backend/snapdragon/developer.md` | [docs/reference/backend-snapdragon-developer.md](reference/backend-snapdragon-developer.md) |
| `docs/backend/snapdragon/linux.md` | [docs/guides/snapdragon-linux.md](guides/snapdragon-linux.md) |
| `docs/backend/snapdragon/windows.md` | [docs/guides/snapdragon-windows.md](guides/snapdragon-windows.md) |
| `docs/backend/zDNN.md` | [docs/reference/backend-zdnn.md](reference/backend-zdnn.md) |
| `docs/build-profiling.md` | [docs/guides/build-profiling.md](guides/build-profiling.md) |
| `docs/build-riscv64-spacemit.md` | [docs/guides/build-riscv64-spacemit.md](guides/build-riscv64-spacemit.md) |
| `docs/build-s390x.md` | [docs/guides/build-s390x.md](guides/build-s390x.md) |
| `docs/build.md` | [docs/guides/build.md](guides/build.md) |
| `docs/completions.md` | [docs/reference/completions.md](reference/completions.md) |
| `docs/development/HOWTO-add-model.md` | [docs/guides/add-model.md](guides/add-model.md) |
| `docs/development/debugging-tests.md` | [docs/guides/debugging-tests.md](guides/debugging-tests.md) |
| `docs/development/parsing.md` | [docs/architecture/parsing.md](architecture/parsing.md) |
| `docs/development/token_generation_performance_tips.md` | [docs/guides/performance-troubleshooting.md](guides/performance-troubleshooting.md) |
| `docs/docker.md` | [docs/guides/docker.md](guides/docker.md) |
| `docs/function-calling.md` | [docs/reference/function-calling.md](reference/function-calling.md) |
| `docs/install.md` | [docs/guides/install.md](guides/install.md) |
| `docs/llguidance.md` | [docs/guides/llguidance.md](guides/llguidance.md) |
| `docs/models.md` | [docs/guides/models.md](guides/models.md) |
| `docs/moe-cache.md` | [docs/guides/moe-cache.md](guides/moe-cache.md) |
| `docs/multi-gpu.md` | [docs/guides/multi-gpu.md](guides/multi-gpu.md) |
| `docs/multimodal.md` | [docs/reference/multimodal.md](reference/multimodal.md) |
| `docs/multimodal/MobileVLM.md` | [docs/reference/multimodal-mobilevlm.md](reference/multimodal-mobilevlm.md) |
| `docs/multimodal/gemma3.md` | [docs/reference/multimodal-gemma3.md](reference/multimodal-gemma3.md) |
| `docs/multimodal/glmedge.md` | [docs/reference/multimodal-glmedge.md](reference/multimodal-glmedge.md) |
| `docs/multimodal/granitevision.md` | [docs/reference/multimodal-granite-vision.md](reference/multimodal-granite-vision.md) |
| `docs/multimodal/llava.md` | [docs/reference/multimodal-llava.md](reference/multimodal-llava.md) |
| `docs/multimodal/minicpmo2.6.md` | [docs/reference/multimodal-minicpm.md](reference/multimodal-minicpm.md) |
| `docs/multimodal/minicpmo4.0.md` | [docs/reference/multimodal-minicpm.md](reference/multimodal-minicpm.md) |
| `docs/multimodal/minicpmv2.5.md` | [docs/reference/multimodal-minicpm.md](reference/multimodal-minicpm.md) |
| `docs/multimodal/minicpmv2.6.md` | [docs/reference/multimodal-minicpm.md](reference/multimodal-minicpm.md) |
| `docs/multimodal/minicpmv4.0.md` | [docs/reference/multimodal-minicpm.md](reference/multimodal-minicpm.md) |
| `docs/multimodal/minicpmv4.5.md` | [docs/reference/multimodal-minicpm.md](reference/multimodal-minicpm.md) |
| `docs/multimodal/minicpmv4.6.md` | [docs/reference/multimodal-minicpm.md](reference/multimodal-minicpm.md) |
| `docs/multimodal/minicpmv4.7.md` | [docs/reference/multimodal-minicpm.md](reference/multimodal-minicpm.md) |
| `docs/multimodal/tts.md` | [docs/reference/multimodal-tts.md](reference/multimodal-tts.md) |
| `docs/preset.md` | [docs/reference/preset.md](reference/preset.md) |
| `docs/release.md` | [docs/guides/release.md](guides/release.md) |
| `docs/speculative.md` | [docs/reference/speculative-decoding.md](reference/speculative-decoding.md) |
| `docs/tts-norm-patterns.md` | [docs/reference/tts-norm-patterns.md](reference/tts-norm-patterns.md) |
| `docs/xcframework.md` | [docs/guides/xcframework.md](guides/xcframework.md) |

## Related pages

- [Project README](../README.md)
- [Documentation rules](llm/docs-rules.md)
- [Knowledge base build](llm/llm-kb.md)
