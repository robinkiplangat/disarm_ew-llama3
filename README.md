## Readme Documentation

This section provides detailed documentation about the finetuning process, including the methodology, data used, training parameters, and potential evaluation methods.

### Methodology

The process involved finetuning a pre-trained language model, specifically `unsloth/Meta-Llama-3.1-8B`, using the Unsloth library for efficient LoRA (Low-Rank Adaptation) training. LoRA was chosen to reduce memory usage and speed up training by only updating a small percentage of the model's parameters. The finetuning objective was to adapt the model to the task of classifying content according to the DISARM Framework techniques and meta-narratives.

### Data

The dataset used for training was a combination of JSON files from different sources, including Disarm, Twitter, TikTok, and Telegram. These files were located in the `/content/drive/MyDrive/ColabNotebooks/EleWa/v02/_converted/` directory.

A data preprocessing step was performed to harmonize the schema of these JSON files. This involved identifying a unified set of keys present across all files and adding missing keys with default values to ensure a consistent structure. The harmonized files were saved to a new directory: `/content/drive/MyDrive/ColabNotebooks/EleWa/v02/_converted_harmonized/`.

The harmonized data was then loaded and formatted into a dataset suitable for training with the Hugging Face `datasets` library. The `alpaca_prompt` format was applied to each example, combining the instruction, input, and output into a single text field, with an End-of-Sequence (EOS) token appended.

### Training

The model was trained using Huggingface TRL's `SFTTrainer`. The training was conducted on a free Tesla T4 Google Colab instance.

The key training parameters used were:

- **Base Model:** `unsloth/Meta-Llama-3.1-8B`
- **Maximum Sequence Length:** 2048
- **Quantization:** 4-bit quantization (`load_in_4bit=True`) was used to reduce memory consumption.
- **LoRA Parameters:**
    - `r = 16`
    - `target_modules = ["q_proj", "k_proj", "v_proj", "o_proj", "gate_proj", "up_proj", "down_proj",]`
    - `lora_alpha = 16`
    - `lora_dropout = 0`
    - `bias = "none"`
- **Gradient Checkpointing:** "unsloth" was used for memory efficiency.
- **Optimizer:** `adamw_8bit`
- **Learning Rate:** 2e-4
- **Batch Size:** `per_device_train_batch_size = 2`, with `gradient_accumulation_steps = 4`, resulting in a total effective batch size of 8.
- **Training Steps:** The model was trained for 60 steps for demonstration purposes. For a full training run, `num_train_epochs=1` should be set and `max_steps` to `None`.
- **Random Seed:** 3407

The training process took approximately 7.9 minutes for 60 steps, utilizing about 7.625 GB of GPU memory.

### Weights and Adapters

After training, the LoRA adapters were saved locally to the directory "disarm_ew-llama3_lora_model" and also pushed to the Hugging Face Hub repository "ArapCheruiyot/disarm_ew-llama3_lora_model". These adapters contain the learned weights and can be used with the base model for inference.

The notebook also demonstrates how to merge the LoRA adapters with the base model to create a single model in `float16` and `int4` formats, which were also pushed to the Hugging Face Hub. Additionally, the process for converting the model to the GGUF format for use with `llama.cpp` and other compatible interfaces is outlined.

### Potential Evaluations

To evaluate the performance of the finetuned model, the following approaches can be considered:

- **Qualitative Evaluation:** Manually inspect the model's output on a diverse set of unseen examples. Assess the accuracy and relevance of the generated classifications according to the DISARM Framework.
- **Quantitative Evaluation:** If a separate test set with ground truth labels is available, standard classification metrics such as precision, recall, F1-score, and accuracy can be computed to quantify the model's performance.
- **Human Evaluation:** Have human annotators evaluate the model's output for quality, correctness, and adherence to the classification guidelines.
- **Comparison with Baselines:** Compare the performance of the finetuned model against a baseline model (e.g., the original pre-trained model without finetuning) or other relevant models for this task.

