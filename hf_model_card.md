---
language:
- en
license: mit
library_name: mlx-lm
tags:
- disinformation
- election-security
- content-moderation
- nlp
- llm
- fine-tuned
- lora
- disarm-framework
- election-watch
- misinformation-detection
- social-media-analysis
- nigerian-elections
- meta-narratives
- conspiracy-theories
- electoral-integrity
datasets:
- ArapCheruiyot/disarm-election-watch-dataset
metrics:
- training_loss: 1.064
- validation_loss: 1.354
- training_iterations: 600
- training_examples: 6019
- validation_examples: 601
- test_examples: 603
pipeline_tag: text-generation
---

# DISARM Election Watch - Fine-tuned Llama-3.1 Model

## Model Description

This is a fine-tuned version of the Llama-3.1 model specifically optimized for DISARM Framework analysis of election-related content. The model has been trained on a comprehensive dataset of Nigerian election content from multiple platforms to identify and classify disinformation, misinformation, and coordinated influence operations.

### Model Details

- **Base Model**: [ArapCheruiyot/disarm_ew-llama3](https://huggingface.co/ArapCheruiyot/disarm_ew-llama3)
- **Fine-tuning Method**: LoRA (Low-Rank Adaptation)
- **Optimization**: Apple Silicon (M1 Max) optimized
- **Training Data**: 6,019 examples from multiple sources
- **Task**: DISARM Framework classification and narrative analysis
- **Language**: English
- **License**: MIT

### Training Configuration

- **LoRA Rank**: 16
- **Batch Size**: 1
- **Learning Rate**: 3e-4
- **Sequence Length**: 2048
- **Training Iterations**: 600
- **Final Training Loss**: 1.064
- **Final Validation Loss**: 1.354
- **Framework**: MLX-LM
- **Hardware**: Apple M1 Max (64GB RAM)

## Quick Start

### Using the Model

```python
from transformers import AutoTokenizer, AutoModelForCausalLM
import torch

# Load model and tokenizer
model_name = "ArapCheruiyot/disarm-ew-llama3-finetuned"
tokenizer = AutoTokenizer.from_pretrained(model_name)
model = AutoModelForCausalLM.from_pretrained(model_name)

# Example prompt
prompt = """### Instruction:
Classify the following content according to DISARM Framework techniques and meta-narratives:

### Input:
A viral WhatsApp broadcast claims that the BVAS machines have been pre-loaded with votes by INEC in favour of the incumbent party.

### Response:"""

# Generate response
inputs = tokenizer(prompt, return_tensors="pt")
outputs = model.generate(**inputs, max_length=512, temperature=0.1)
response = tokenizer.decode(outputs[0], skip_special_tokens=True)
print(response)
```

### Using with Ollama

```bash
# Create Ollama model
ollama create disarm-ew-llama3-finetuned -f Modelfile

# Run the model
ollama run disarm-ew-llama3-finetuned "Your prompt here"
```

## Intended Uses

### Primary Use Cases

1. **Election Security**: Detect and classify disinformation campaigns targeting electoral processes
2. **Content Moderation**: Identify harmful content that undermines electoral integrity
3. **Research**: Academic research on disinformation patterns and meta-narratives
4. **Policy Analysis**: Support policy development for election security measures

### Target Applications

- Social media monitoring platforms
- Election security organizations
- Fact-checking organizations
- Academic research institutions
- Government agencies
- Civil society organizations

## Training Data

The model was trained on the [DISARM Election Watch Dataset](https://huggingface.co/datasets/ArapCheruiyot/disarm-election-watch-dataset), which contains:

### Data Sources
- **Telegram**: 3,632 examples (60.3%)
- **X/Twitter**: 2,038 examples (33.9%)
- **TikTok**: 248 examples (4.1%)
- **DISARM**: 101 examples (1.7%)

### Task Types
- **DISARM Classification**: 101 examples
- **Content Analysis**: 5,770 examples
- **Narrative Analysis**: 148 examples

### Data Split
- **Training**: 4,815 examples (80%)
- **Validation**: 601 examples (10%)
- **Test**: 603 examples (10%)

## Performance

### Training Performance
- **Training Loss**: 1.064
- **Validation Loss**: 1.354
- **Training Speed**: ~1.16 iterations/second
- **Memory Usage**: 19.161 GB peak during training

### Inference Performance
- **Inference Speed**: ~20 tokens/second
- **Memory Usage**: 16.149 GB during inference
- **Model Size**: 16GB (fused), 1.7MB (LoRA adapters)

### Hardware Optimization
- **Apple Silicon**: Optimized for M1 Max
- **Metal GPU**: Accelerated inference
- **Memory Management**: 16GB wired memory optimization

## Example Output

```json
{
  "meta_narrative": "Compromised Election Technology",
  "primary_disarm_technique": "T0022.002: Develop Original Conspiracy Theory Narratives",
  "confidence_score": 0.95,
  "key_indicators": [
    "BVAS",
    "INEC", 
    "pre-loaded",
    "rigged",
    "incumbent"
  ],
  "platform": "WhatsApp",
  "language": "en",
  "category": "Undermining Electoral Institutions"
}
```

## Limitations and Biases

### Known Limitations
1. **Language**: Trained primarily on English content
2. **Geographic Focus**: Primarily Nigerian election context
3. **Platform Bias**: Limited to specific social media platforms
4. **Temporal Context**: Training data from specific election periods

### Potential Biases
1. **Cultural Context**: May not generalize to other cultural contexts
2. **Platform-Specific**: May not capture platform-specific nuances
3. **Evolving Tactics**: May not capture new disinformation techniques

### Ethical Considerations
1. **Privacy**: Ensure compliance with data protection regulations
2. **Transparency**: Use responsibly with clear disclosure of AI involvement
3. **Bias Mitigation**: Regular evaluation for unintended biases
4. **Human Oversight**: Always maintain human oversight in critical applications

## Model Files

### Fused Model (Complete)
- **Size**: 16GB
- **Format**: MLX-LM safetensors
- **Files**: 4 model weight files + configuration

### LoRA Adapters (Lightweight)
- **Size**: 1.7MB
- **Format**: safetensors
- **Files**: Final adapters + training checkpoints

### Training Checkpoints
- **Frequency**: Every 100 iterations
- **Purpose**: Model evaluation and recovery
- **Format**: safetensors

## Citation

If you use this model, please cite:

```bibtex
@misc{disarm_election_watch_2024,
  title={DISARM Election Watch: Fine-tuned Llama-3.1 for Election Disinformation Detection},
  author={ArapCheruiyot},
  year={2024},
  url={https://huggingface.co/ArapCheruiyot/disarm-ew-llama3-finetuned}
}
```

## License

This model is licensed under the MIT License. See the [LICENSE](LICENSE) file for details.

## Acknowledgments

- **DISARM Framework**: For the classification methodology
- **MLX-LM**: For the fine-tuning framework
- **Apple**: For Apple Silicon optimization
- **Hugging Face**: For model hosting and distribution

## Contact

For questions, issues, or collaboration opportunities:
- **Model Repository**: [ArapCheruiyot/disarm-ew-llama3-finetuned](https://huggingface.co/ArapCheruiyot/disarm-ew-llama3-finetuned)
- **Dataset Repository**: [ArapCheruiyot/disarm-election-watch-dataset](https://huggingface.co/datasets/ArapCheruiyot/disarm-election-watch-dataset)

## Version History

- **v1.0.0**: Initial release with 600 training iterations
- **Training Data**: 6,019 examples from multiple platforms
- **Framework**: MLX-LM with Apple Silicon optimization
