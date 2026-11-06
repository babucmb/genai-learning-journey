# Generative AI – Learning Journey & Hands-on Practice

This repository contains my hands-on learning, experiments, implementations, and projects in **Generative AI**. I use this repository to understand how different AI models work, experiment with existing models, build applications, and improve my practical knowledge.

My learning covers Generative AI fundamentals, Large Language Models (LLMs), text-to-image generation, text-to-speech, image understanding, Hugging Face, fine-tuning, model evaluation, and AI-powered applications.

I am continuously updating this repository as I learn and experiment with new technologies.

---

## Repository Structure

```text
GenAI-Learning/
│
├── 01_genai_basics/
│
├── 02_text_to_image/
│
├── 05_image_to_text/
│
├── 06_Fine-Tuning/
│
├── 07_PathAI_Coach/
│
├── openai_bot/
│
├── Huggingface Model Using/
│
├── Tryinng with Other Model in image creations/
│
├── Text to image and text to speech/
│
├── Image to text knowledge/
│
├── Working with model for Evaluation/
│
└── README.md
```

*Note: The folder numbers reflect my current repository organization. The missing number 03 and other folder names are retained as they appear in my repository.*

---

# 1. Generative AI Basics

Folder: `01_genai_basics/`

### What is Artificial Intelligence?

Artificial Intelligence (AI) is a field of computer science that focuses on developing systems capable of performing tasks that normally require human intelligence.

Examples:
- Understanding language
- Recognizing images
- Making predictions
- Solving problems
- Learning from data

### What is Machine Learning?

Machine Learning (ML) is a subset of AI in which systems learn patterns from data and use those patterns to make predictions or decisions.

Main types:

| Type | Explanation | Example |
|---|---|---|
| Supervised Learning | Learns from labeled data | Spam detection |
| Unsupervised Learning | Finds patterns in unlabeled data | Customer clustering |
| Reinforcement Learning | Learns through rewards and penalties | Game-playing agents |

### What is Deep Learning?

Deep Learning is a subset of Machine Learning that uses neural networks with multiple layers to learn complex patterns.

Examples:
- Image recognition
- Speech recognition
- Natural Language Processing
- Generative AI

### What is Generative AI?

Generative AI is a branch of AI that creates new content based on patterns learned from training data.

It can generate:
- Text
- Images
- Audio
- Video
- Code

Examples of applications include ChatGPT, image generation systems, voice generation systems, and coding assistants.

### Traditional AI vs Generative AI

| Traditional AI | Generative AI |
|---|---|
| Mainly predicts or classifies | Generates new content |
| Often produces labels or scores | Produces text, images, audio, etc. |
| Example: Spam detection | Example: Email generation |
| Example: Fraud prediction | Example: Image generation |

### Important Generative AI Terms

**Model:** A trained mathematical system that learns patterns from data.

**Training:** The process of adjusting model parameters using data.

**Inference:** Using a trained model to generate predictions or outputs.

**Parameters:** Values learned by a model during training.

**Tokens:** Units of text processed by language models. A token can be a word, part of a word, or punctuation.

**Context Window:** The maximum amount of input and output tokens a model can handle in a particular interaction.

**Prompt:** Instructions or input provided to an AI model.

**Hallucination:** When an AI model generates information that sounds correct but is inaccurate or unsupported.

**Temperature:** A generation setting that influences the randomness of model outputs. Higher values generally allow more variation.

### Important Interview Questions

1. What is Generative AI?
2. What is the difference between AI, ML, and Deep Learning?
3. How does Generative AI differ from traditional AI?
4. What is a foundation model?
5. What are parameters in an LLM?
6. What is inference?
7. What are tokens?
8. What is a context window?
9. What is hallucination?
10. What is the difference between training and inference?

---

# 2. Large Language Models (LLMs)

### What is an LLM?

A Large Language Model is a deep learning model trained on large amounts of text data to understand and generate human-like language.

LLMs can perform:
- Text generation
- Question answering
- Summarization
- Translation
- Code generation
- Information extraction
- Conversational tasks

Examples:
- GPT models
- Llama
- Gemma
- Mistral
- Qwen
- Claude models

### How does an LLM work?

A simplified LLM workflow:

```text
User Input
    |
    v
Tokenization
    |
    v
Token Embeddings
    |
    v
Transformer Architecture
    |
    v
Attention Mechanism
    |
    v
Next Token Prediction
    |
    v
Generated Response
```

### What is Tokenization?

Tokenization converts text into smaller units called tokens.

Example:

```text
Input: Generative AI is interesting.

Tokens:
["Generative", " AI", " is", " interesting", "."]
```

Actual tokenization depends on the tokenizer used by the model.

### What are Embeddings?

Embeddings are numerical representations of text, images, or other data.

They help models represent semantic relationships between different pieces of information.

For example:
- King and Queen have related meanings.
- Python and Programming have related meanings.
- Car and Vehicle have related meanings.

### What is the Transformer Architecture?

The Transformer is a neural network architecture introduced in the paper *Attention Is All You Need*.

It uses attention mechanisms to understand relationships between different tokens in a sequence.

Important components:
- Input embeddings
- Positional encoding
- Self-attention
- Multi-head attention
- Feed-forward networks
- Normalization
- Output layers

### What is Self-Attention?

Self-attention helps a model understand how different words in a sentence relate to each other.

Example:

```text
The student submitted his assignment
because he completed it.
```

The model uses contextual relationships to understand which words are connected.

### What are Query, Key, and Value?

The attention mechanism uses three representations:

- Query (Q): What information is being searched for?
- Key (K): What information is available for matching?
- Value (V): What information is passed forward?

Simplified attention equation:

```text
Attention(Q,K,V) =
softmax(QK^T / sqrt(dk)) V
```

### What is a GPT Model?

GPT stands for Generative Pre-trained Transformer.

It is an autoregressive language model that generates text by predicting the next token based on previously processed tokens.

### Important Interview Questions

1. What is an LLM?
2. How does an LLM generate text?
3. What is the Transformer architecture?
4. What is self-attention?
5. What are Query, Key, and Value?
6. What is tokenization?
7. What are embeddings?
8. What is the difference between GPT and BERT?
9. What is an autoregressive model?
10. What is the difference between an LLM and a traditional NLP model?

---

# 3. Prompt Engineering

### What is Prompt Engineering?

Prompt Engineering is the process of designing effective instructions and inputs to guide an AI model toward useful and relevant outputs.

### Important Prompting Techniques

**1. Zero-shot prompting**

Asking a model to perform a task without giving examples.

```text
Prompt:
Explain what Generative AI is in simple language.
```

**2. One-shot prompting**

Providing one example before asking the model to perform a task.

```text
Example:
Input: Happy
Output: Positive

Now classify:
Input: I am disappointed.
```

**3. Few-shot prompting**

Providing multiple examples to demonstrate the expected output format.

**4. Chain-of-thought prompting**

Encouraging a model to work through a problem in logical steps. The exact reasoning exposed by a model may vary.

**5. Role-based prompting**

Assigning a role to guide the model's response.

```text
Act as a Python programming tutor.
Explain Python functions with simple examples.
```

**6. Structured prompting**

Specifying the expected response format.

```text
Return the result in JSON format with:
- topic
- explanation
- example
```

### Elements of a Good Prompt

- Role
- Context
- Task
- Constraints
- Output format
- Examples, when required

### Important Interview Questions

1. What is Prompt Engineering?
2. What is the difference between zero-shot and few-shot prompting?
3. What is role-based prompting?
4. What is structured output?
5. How can you reduce hallucinations through prompting?
6. What is the difference between a system prompt and a user prompt?
7. Why is prompt clarity important?

---

# 4. Text-to-Image Generation

Folders:
- `02_text_to_image/`
- `Tryinng with Other Model in image creations/`
- `Text to image and text to speech/`

### What is Text-to-Image Generation?

Text-to-Image Generation is a Generative AI technique that converts natural-language descriptions into images.

Example:

```text
Prompt:
A futuristic city with flying cars,
beautiful sunset, realistic photography.

Output:
An AI-generated image.
```

### How does Text-to-Image Generation work?

A simplified workflow:

```text
Text Prompt
    |
    v
Text Encoder
    |
    v
Text Embeddings
    |
    v
Image Generation Model
    |
    v
Generated Image
```

### What is Diffusion?

Diffusion models are generative models that learn to create data by reversing a gradual noise-adding process.

Simplified process:

1. During training, noise is progressively added to training images.
2. The model learns to reverse the noise process.
3. During generation, it starts with noise.
4. It gradually removes noise to produce an image.
5. The text prompt guides the generated image.

### Stable Diffusion

Stable Diffusion is a family of text-to-image diffusion models.

Important components include:
- Text encoder
- U-Net or denoising network in traditional Stable Diffusion architectures
- VAE (Variational Autoencoder)
- Scheduler
- Latent representation

### What is a VAE?

A Variational Autoencoder is a generative model that learns a compressed latent representation of data.

In latent diffusion systems, the VAE helps encode images into latent representations and decode generated latents back into images.

### Important Generation Parameters

| Parameter | Purpose |
|---|---|
| Prompt | Describes the desired image |
| Negative Prompt | Describes unwanted image characteristics |
| Steps | Number of denoising steps |
| Guidance Scale | Controls how strongly generation follows the prompt |
| Seed | Helps reproduce a generation |
| Resolution | Controls output image dimensions |

### Important Interview Questions

1. What is text-to-image generation?
2. What is a diffusion model?
3. How does Stable Diffusion work?
4. What is latent space?
5. What is a VAE?
6. What is a text encoder?
7. What is a negative prompt?
8. What is a seed in image generation?
9. What is the role of the scheduler?
10. What is the difference between GANs and diffusion models?

---

# 5. Text-to-Speech (TTS)

Folder: `Text to image and text to speech/`

### What is Text-to-Speech?

Text-to-Speech is a technology that converts written text into spoken audio using AI models.

Example:

```text
Input:
Hello, welcome to my application.

Output:
An audio file containing spoken words.
```

### Basic TTS Workflow

```text
Text Input
    |
    v
Text Processing
    |
    v
Text / Phoneme Representation
    |
    v
Speech Generation Model
    |
    v
Audio Output
```

### Important Concepts

**Phonemes:** Small sound units used to represent spoken language.

**Spectrogram:** A visual representation of the frequencies present in an audio signal over time.

**Mel Spectrogram:** A spectrogram that uses the Mel scale to represent frequencies in a way related to human hearing.

**Vocoder:** A model or system that converts acoustic representations into audio waveforms.

**Waveform:** A representation of how an audio signal changes over time.

### Applications

- Voice assistants
- Accessibility tools
- Audiobooks
- Virtual assistants
- Conversational AI
- Automated announcements

### Important Interview Questions

1. What is Text-to-Speech?
2. How does a TTS system work?
3. What is a phoneme?
4. What is a spectrogram?
5. What is a vocoder?
6. What is the difference between TTS and Speech-to-Text?
7. What are the applications of TTS?

---

# 6. Image-to-Text and Image Understanding

Folders:
- `05_image_to_text/`
- `Image to text knowledge/`

### What is Image-to-Text?

Image-to-Text is the process of extracting meaningful textual information from an image.

Depending on the task, it can include:
- OCR
- Image captioning
- Visual question answering
- Object recognition
- Image understanding

### What is OCR?

OCR stands for Optical Character Recognition.

It extracts text from images, scanned documents, screenshots, and other visual sources.

Example:

```text
Image:
A photograph containing an invoice.

OCR Output:
Invoice Number: 101
Amount: 5000
Date: 10-10-2026
```

### Image Captioning

Image captioning generates a natural-language description of an image.

Example:

```text
Input:
An image of a person playing cricket.

Output:
A person is playing cricket on a field.
```

### Vision-Language Models (VLMs)

Vision-Language Models process visual information and connect it with natural language.

They can perform:
- Image question answering
- Image descriptions
- Visual reasoning
- Document understanding
- Image-text matching

### Important Models

**CLIP:** Connects image and text representations in a shared embedding space.

**BLIP:** A family of vision-language models used for tasks such as image captioning and visual question answering.

**BLIP-2:** Connects a frozen image encoder and a frozen language model through a Querying Transformer.

**Vision Transformer (ViT):** Applies Transformer architecture to image patches.

### Basic Image Understanding Workflow

```text
Input Image
    |
    v
Image Preprocessing
    |
    v
Vision Encoder
    |
    v
Feature / Embedding Extraction
    |
    v
Vision-Language Model
    |
    v
Text Response
```

### Important Interview Questions

1. What is Image-to-Text?
2. What is OCR?
3. What is image captioning?
4. What is a Vision-Language Model?
5. What is CLIP?
6. What is BLIP-2?
7. What is a Vision Transformer?
8. What is the difference between image classification and image captioning?
9. What is visual question answering?
10. How can an LLM understand an image?

---

# 7. Hugging Face and Pre-trained Models

Folder: `Huggingface Model Using/`

### What is Hugging Face?

Hugging Face is an AI platform and ecosystem that provides tools, libraries, models, datasets, and applications for Machine Learning and Generative AI.

Important libraries:
- Transformers
- Diffusers
- Datasets
- Tokenizers
- Accelerate
- PEFT

### What is a Pre-trained Model?

A pre-trained model is a model that has already learned patterns from a large dataset and can be used for inference or adapted to a specific task.

Benefits:
- Reduces training time
- Saves computational resources
- Makes experimentation easier
- Allows transfer learning

### What is the Hugging Face Model Hub?

The Model Hub is a platform where developers can find and share trained models.

Models are available for:
- Text generation
- Text classification
- Image generation
- Speech recognition
- Image understanding
- Embeddings
- Translation

### Important Transformers Concepts

**Tokenizer:** Converts input text into token IDs.

**Model:** Performs the required neural network computation.

**Pipeline:** Provides a convenient high-level interface for common AI tasks.

**AutoTokenizer:** Loads a tokenizer based on a model identifier.

**AutoModel:** Loads a model architecture and its weights.

### Basic Hugging Face Example

```python
from transformers import pipeline

generator = pipeline(
    "text-generation",
    model="gpt2"
)

result = generator(
    "Artificial Intelligence is",
    max_new_tokens=50
)

print(result)
```

### Image Generation with Diffusers

```python
import torch
from diffusers import StableDiffusionPipeline

model_id = "stable-diffusion-v1-5/stable-diffusion-v1-5"

pipe = StableDiffusionPipeline.from_pretrained(
    model_id,
    torch_dtype=torch.float32
)

prompt = "A beautiful mountain landscape"

image = pipe(prompt).images[0]

image.save("generated_image.png")
```

Model availability, hardware requirements, and access permissions may vary.

### Important Interview Questions

1. What is Hugging Face?
2. What is the Model Hub?
3. What are Transformers?
4. What is a pre-trained model?
5. What is the difference between a model and a tokenizer?
6. What is a Hugging Face pipeline?
7. What is the Diffusers library?
8. What is transfer learning?
9. Why do developers use pre-trained models?
10. How do you load a pre-trained model?

---

# 8. Fine-Tuning

Folder: `06_Fine-Tuning/`

### What is Fine-Tuning?

Fine-tuning is the process of taking an already pre-trained model and training it further on a specific dataset to improve its performance on a particular task.

Example:

A general language model can be adapted to:
- Customer support
- Medical text classification
- Domain-specific question answering
- Code generation

### Pre-training vs Fine-Tuning

| Pre-training | Fine-Tuning |
|---|---|
| Learns general patterns | Adapts an existing model |
| Usually requires large datasets | Can use a smaller task-specific dataset |
| Computationally expensive | Often less expensive |
| Builds the initial model | Modifies an existing model |

### Types of Fine-Tuning

**1. Full Fine-Tuning**

Updates all or most model parameters.

Advantages:
- Allows extensive adaptation.

Disadvantages:
- Requires more memory and computation.
- Can be expensive.

**2. Parameter-Efficient Fine-Tuning (PEFT)**

Updates only a small portion of parameters or adds trainable components.

Advantages:
- Lower memory usage.
- Less computational cost.
- Easier to experiment with.

**3. LoRA**

LoRA stands for Low-Rank Adaptation.

It introduces trainable low-rank matrices into selected model layers while keeping the original model weights frozen.

**4. QLoRA**

QLoRA combines quantization with LoRA to reduce memory requirements during fine-tuning.

### Important Fine-Tuning Terms

**Dataset:** Collection of examples used for model training.

**Epoch:** One complete pass through the training dataset.

**Batch Size:** Number of samples processed together during an update.

**Learning Rate:** Controls the size of parameter updates.

**Loss Function:** Measures the difference between model predictions and target outputs.

**Optimizer:** Updates model parameters to reduce the loss.

**Overfitting:** When a model performs well on training data but poorly on unseen data.

**Underfitting:** When a model fails to learn sufficient patterns from training data.

### Basic Fine-Tuning Workflow

```text
Select Pre-trained Model
        |
        v
Prepare Dataset
        |
        v
Clean and Format Data
        |
        v
Choose Fine-Tuning Method
        |
        v
Configure Training Parameters
        |
        v
Train Model
        |
        v
Evaluate Model
        |
        v
Save and Use Model
```

### Important Interview Questions

1. What is fine-tuning?
2. What is the difference between pre-training and fine-tuning?
3. What is LoRA?
4. What is QLoRA?
5. What is PEFT?
6. What is quantization?
7. What is an epoch?
8. What is batch size?
9. What is a learning rate?
10. What is overfitting?
11. Why is fine-tuning required?
12. When would you use RAG instead of fine-tuning?

---

# 9. Model Evaluation

Folder: `Working with model for Evaluation/`

### What is Model Evaluation?

Model Evaluation is the process of measuring how well a trained or pre-trained model performs on a particular task.

Evaluation helps us understand:
- Model accuracy
- Output quality
- Reliability
- Response relevance
- Limitations
- Performance on unseen data

### Evaluation Metrics for Classification

**Accuracy**

Measures the proportion of correct predictions.

```text
Accuracy = Correct Predictions / Total Predictions
```

**Precision**

Measures how many predicted positive cases are actually positive.

```text
Precision = TP / (TP + FP)
```

**Recall**

Measures how many actual positive cases were correctly identified.

```text
Recall = TP / (TP + FN)
```

**F1 Score**

Harmonic mean of precision and recall.

```text
F1 = 2 * (Precision * Recall) /
     (Precision + Recall)
```

### Evaluation of Generative AI Models

For Generative AI, evaluation depends on the task.

Important considerations:
- Relevance
- Factual correctness
- Coherence
- Fluency
- Context understanding
- Hallucination rate
- Response latency
- Cost
- Safety

### Common Evaluation Approaches

**Human Evaluation:** People review model outputs and judge quality.

**Automated Evaluation:** Metrics or another model are used to assess outputs.

**Benchmark Evaluation:** Models are tested using standardized datasets.

### Common LLM Evaluation Metrics and Frameworks

| Metric / Tool | Purpose |
|---|---|
| BLEU | Measures n-gram overlap, commonly for translation |
| ROUGE | Measures overlap with reference text, often summarization |
| Perplexity | Measures how well a language model predicts text |
| BERTScore | Compares contextual text representations |
| Exact Match | Checks exact answer matches |
| RAGAS | Evaluates RAG-related quality dimensions |
| Human Evaluation | Assesses quality using human judgment |

No single metric can fully measure the quality of every Generative AI application.

### Important Interview Questions

1. Why is model evaluation important?
2. What is accuracy?
3. What is precision?
4. What is recall?
5. What is the F1 score?
6. What is perplexity?
7. What is BLEU?
8. What is ROUGE?
9. How do you evaluate an LLM?
10. How do you identify hallucinations?
11. What is the difference between automated and human evaluation?
12. Why should we test a model on unseen data?

---

# 10. OpenAI API and OpenAI Bot

Folder: `openai_bot/`

### What is the OpenAI API?

The OpenAI API allows developers to integrate OpenAI models into applications using programmatic requests.

Applications can use it for:
- Text generation
- Question answering
- Summarization
- Structured outputs
- Tool calling
- Multimodal tasks supported by the selected model

### Basic API Workflow

```text
User
 |
 v
Application
 |
 v
API Request
 |
 v
AI Model
 |
 v
API Response
 |
 v
Display Result
```

### Basic Python Example

```python
from openai import OpenAI

client = OpenAI()

response = client.responses.create(
    model="gpt-4.1-mini",
    input="Explain Generative AI in simple words."
)

print(response.output_text)
```

This is an illustrative example. The available model and API features depend on your account and API access.

### What is an API?

API stands for Application Programming Interface.

It allows two software systems to communicate with each other through defined requests and responses.

### Important API Concepts

**API Key:** A credential used to authenticate API requests.

**Endpoint:** The URL where an API request is sent.

**Request:** Information sent from a client to a server.

**Response:** Information returned by the server.

**JSON:** A commonly used data format for API communication.

**HTTP Methods:**
- GET: Retrieve information.
- POST: Send information or create a resource.
- PUT: Replace a resource.
- PATCH: Partially update a resource.
- DELETE: Remove a resource.

### What is a Chatbot?

A chatbot is an application that interacts with users through conversational messages.

A basic LLM chatbot can use this workflow:

```text
User Message
    |
    v
Application Backend
    |
    v
LLM API
    |
    v
Generated Response
    |
    v
User Interface
```

### Important Interview Questions

1. What is the OpenAI API?
2. How do you connect an LLM to Python?
3. What is an API key?
4. What is an API endpoint?
5. What is JSON?
6. What is the difference between GET and POST?
7. What is a chatbot?
8. How do you maintain conversation history?
9. How should API keys be stored?
10. What happens when an API request fails?

---

# 11. PathAI Coach – Generative AI Application

Folder: `07_PathAI_Coach/`

PathAI Coach is one of my practical application development areas. It represents my work in applying AI concepts to a user-facing application.

The goal is to understand how AI models can be integrated into an application workflow instead of only experimenting with individual models.

### Concepts to Understand

**AI Application:** A software application that uses AI models to provide intelligent features.

**Backend Integration:** Connecting the frontend application with backend services and AI model APIs.

**Prompt Management:** Preparing instructions and context for model requests.

**Model Response Handling:** Processing and presenting model-generated outputs.

**Error Handling:** Managing failures such as API errors, invalid input, and network issues.

**User Experience:** Making AI-generated results understandable and useful to the user.

### Typical AI Application Architecture

```text
User
 |
 v
Frontend
 |
 v
Backend API
 |
 v
Application Logic
 |
 v
LLM / AI Model
 |
 v
Response Processing
 |
 v
Frontend Display
```

### Technical Areas to Revise

- Frontend and backend communication
- API integration
- Request and response handling
- Prompt engineering
- LLM integration
- Input validation
- Error handling
- Environment variables
- Application testing
- Deployment fundamentals

### Important Interview Questions

1. How do you integrate an AI model into an application?
2. Why do we need a backend for an AI application?
3. What is the role of an API?
4. How do you handle model response errors?
5. How do you protect API credentials?
6. How do you validate user input?
7. How can you improve the response time of an AI application?
8. How do you test an AI-powered application?

*Project-specific architecture, libraries, and implemented features should be documented based on the actual code in this folder.*

---

# 12. Retrieval-Augmented Generation (RAG)

RAG is an important GenAI concept to understand for interviews and practical applications.

### What is RAG?

Retrieval-Augmented Generation combines information retrieval with a Generative AI model.

Instead of relying only on information learned during training, an LLM retrieves relevant information from an external knowledge source and uses it to generate an answer.

### Why is RAG needed?

An LLM may:
- Not know private company information.
- Have outdated knowledge.
- Generate unsupported answers.
- Lack access to a user's documents.

RAG helps provide relevant external context during generation.

### RAG Architecture

```text
          DOCUMENTS
              |
              v
        Document Loading
              |
              v
        Text Extraction
              |
              v
          Chunking
              |
              v
        Embedding Model
              |
              v
       Vector Database
              |
              |
USER QUESTION
      |
      v
Query Embedding
      |
      v
Similarity Search
      |
      v
Retrieve Relevant Chunks
      |
      v
Build Prompt with Context
      |
      v
          LLM
      |
      v
    Final Answer
```

### Main Components of RAG

**1. Document Loading**

Loads information from PDFs, text files, websites, or other supported sources.

**2. Chunking**

Splits large documents into smaller pieces for easier retrieval.

**3. Embeddings**

Converts text into numerical vectors.

**4. Vector Database**

Stores embeddings and associated information for retrieval.

Examples:
- FAISS
- Chroma
- Pinecone
- Weaviate

**5. Similarity Search**

Finds information that is semantically similar to the user's query.

**6. Context Injection**

Adds retrieved information to the LLM prompt.

**7. Generation**

The LLM generates a response using the provided context.

### What is Cosine Similarity?

Cosine similarity measures how similar two vectors are based on their angle.

```text
Cosine Similarity =
(A . B) / (||A|| * ||B||)
```

### What is Chunk Overlap?

Chunk overlap means retaining some text from one chunk in the next chunk.

It helps preserve context across chunk boundaries.

### RAG vs Fine-Tuning

| RAG | Fine-Tuning |
|---|---|
| Retrieves external information | Updates model parameters |
| Knowledge can be updated through the data source | Requires further training to update learned behavior |
| Useful for document question answering | Useful for adapting model behavior |
| Uses retrieval at inference time | Uses trained model weights |

### Important Interview Questions

1. What is RAG?
2. Why do we use RAG?
3. What is an embedding?
4. What is a vector database?
5. What is chunking?
6. What is chunk overlap?
7. What is semantic search?
8. What is cosine similarity?
9. What is the difference between keyword search and vector search?
10. What is the difference between RAG and fine-tuning?
11. How do you improve RAG retrieval quality?
12. What is hallucination in RAG?
13. How do you evaluate a RAG system?

---

# 13. AI Agents and Agentic AI

### What is an AI Agent?

An AI Agent is a system that uses an AI model to understand a task, decide what action to take, and interact with tools or external systems.

### What is Agentic AI?

Agentic AI refers to AI systems that can perform multi-step tasks with varying degrees of autonomy by planning, using tools, observing results, and taking further actions.

### Basic AI Agent Workflow

```text
User Goal
    |
    v
AI Model
    |
    v
Understand Task
    |
    v
Plan Next Action
    |
    v
Select Tool
    |
    v
Execute Tool
    |
    v
Observe Result
    |
    v
Continue or Finish
    |
    v
Final Response
```

### Important Agent Concepts

**Tool Calling:** Allows an AI model to request the execution of an external function or tool.

**Function Calling:** A structured way for a model to request a function with defined arguments.

**Memory:** Stores useful information to maintain context across interactions.

**Planning:** Breaks a complex task into smaller steps.

**Reflection:** Reviews an action or result to determine whether another step is required.

**Orchestration:** Coordinates multiple tools, models, or agents.

**Multi-Agent System:** A system where multiple agents collaborate on different tasks.

### AI Agent vs Traditional Chatbot

| Traditional Chatbot | AI Agent |
|---|---|
| Mainly responds to user messages | Can perform actions using tools |
| Often follows predefined conversation logic | Can select actions based on context |
| Usually focuses on conversation | Can complete multi-step tasks |
| May have limited external access | Can interact with external systems when permitted |

### Important Interview Questions

1. What is an AI Agent?
2. What is Agentic AI?
3. What is the difference between an AI agent and a chatbot?
4. What is tool calling?
5. What is function calling?
6. Why do agents need memory?
7. What is agent orchestration?
8. What is a multi-agent system?
9. What are the limitations of AI agents?
10. How can we prevent an agent from taking unwanted actions?

---

# 14. Important GenAI Libraries and Frameworks

| Library / Framework | Main Purpose |
|---|---|
| OpenAI SDK | Access OpenAI models through APIs |
| Hugging Face Transformers | Work with pre-trained Transformer models |
| Hugging Face Diffusers | Work with diffusion models |
| LangChain | Build LLM-powered applications and workflows |
| LlamaIndex | Connect LLMs with external data |
| CrewAI | Build and coordinate role-based AI agents |
| Google ADK | Develop AI agents using Google's Agent Development Kit |
| FAISS | Similarity search over vector embeddings |
| PyTorch | Deep learning framework |
| TensorFlow | Machine Learning and deep learning framework |
| Scikit-learn | Traditional Machine Learning |
| OpenCV | Image processing and computer vision |
| FastAPI | Build Python backend APIs |
| Streamlit | Build interactive Python applications |

*These are technologies relevant to my learning areas; their presence in this list does not mean every library is implemented in every repository project.*

---

# 15. Important Differences for Technical Interviews

| Concepts | Main Difference |
|---|---|
| AI vs ML | AI is the broader field; ML is a subset |
| ML vs Deep Learning | Deep Learning uses multi-layer neural networks |
| NLP vs LLM | NLP is a broader field; LLMs are large language models |
| Generative AI vs Discriminative AI | Generative models create data; discriminative models distinguish or predict classes |
| GPT vs BERT | GPT is generally autoregressive; BERT uses bidirectional Transformer representations |
| RAG vs Fine-Tuning | RAG retrieves external knowledge; fine-tuning adapts model weights |
| Embedding vs Token | Embedding is a vector representation; token is an input unit |
| Vector Search vs Keyword Search | Semantic vector similarity vs lexical matching |
| TTS vs STT | Text-to-Speech vs Speech-to-Text |
| OCR vs Image Captioning | Text extraction vs natural-language image description |
| LLM vs AI Agent | Language model vs a system that can use a model to take actions |
| LoRA vs Full Fine-Tuning | Small trainable adaptations vs updating the full model |
| Training vs Inference | Learning model parameters vs using a trained model |

---

# 16. Common Technical Problems in GenAI

### 1. Hallucination

Problem: The model generates incorrect or unsupported information.

Possible improvements:
- Provide relevant context.
- Improve prompts.
- Use RAG where appropriate.
- Validate generated information.
- Use reliable source documents.

### 2. High API Cost

Problem: Large prompts and repeated model calls increase costs.

Possible improvements:
- Reduce unnecessary context.
- Select an appropriate model.
- Cache repeated responses.
- Monitor token usage.
- Optimize retrieval.

### 3. Slow Response Time

Problem: Model inference and external API calls take time.

Possible improvements:
- Use smaller models when appropriate.
- Reduce unnecessary processing.
- Stream responses when supported.
- Optimize network requests.

### 4. Poor RAG Retrieval

Problem: The system retrieves irrelevant chunks.

Possible improvements:
- Improve document chunking.
- Use suitable embedding models.
- Tune retrieval parameters.
- Add metadata filters.
- Consider hybrid search and reranking.

### 5. Fine-Tuning Overfitting

Problem: The model performs well on training data but poorly on unseen data.

Possible improvements:
- Use validation data.
- Tune learning rate.
- Improve dataset quality.
- Apply regularization where appropriate.
- Monitor training and validation loss.

---

# 17. Python Concepts Used in Generative AI

Python is widely used for building, testing, and integrating Generative AI applications.

Important Python concepts to revise:

- Variables and data types
- Lists, tuples, dictionaries, and sets
- Conditional statements
- Loops
- Functions
- Lambda functions
- OOP
- Exception handling
- File handling
- Modules and packages
- Virtual environments
- API requests
- JSON processing
- Async programming
- Working with CSV and JSON datasets

Important libraries:

```python
import numpy as np
import pandas as pd
import requests
import json
```

For AI development:

```python
import torch
import transformers
```

For API development:

```python
from fastapi import FastAPI
```

---

# 18. Security and Responsible Generative AI

Important points when building AI applications:

- Never expose private API keys in public GitHub repositories.
- Store secrets in environment variables or a secure secrets manager.
- Validate user inputs.
- Apply authentication and authorization.
- Avoid sending sensitive information unnecessarily to external models.
- Check generated responses before using them for important decisions.
- Protect against prompt injection.
- Consider harmful or biased outputs.
- Respect model licenses and dataset permissions.
- Monitor application usage and API costs.

---

# 19. Technical Interview Preparation – Questions to Practice

These are important questions I should be able to explain in my own words.

### Generative AI Fundamentals

1. Explain Generative AI with a real-world example.
2. How does an LLM generate a response?
3. Explain the Transformer architecture.
4. What is self-attention?
5. What is tokenization?
6. What are embeddings?
7. What is hallucination?
8. What is temperature?
9. What is a context window?
10. What is prompt engineering?

### Models and Hugging Face

11. What is Hugging Face?
12. What is a pre-trained model?
13. What is a tokenizer?
14. What is the difference between GPT and BERT?
15. What is a diffusion model?
16. Explain Stable Diffusion.
17. What is CLIP?
18. What is BLIP-2?
19. What is a Vision Transformer?
20. What is transfer learning?

### Fine-Tuning and Evaluation

21. Explain fine-tuning.
22. What is LoRA?
23. What is QLoRA?
24. What is PEFT?
25. What is quantization?
26. What is overfitting?
27. How do you evaluate a model?
28. What are precision and recall?
29. What is perplexity?
30. What is the difference between BLEU and ROUGE?

### Applications and APIs

31. How do you integrate an LLM into Python?
32. What is an API?
33. What is an API endpoint?
34. How do you secure API keys?
35. How does a chatbot work?
36. How do you maintain chat history?
37. What is text-to-image generation?
38. How does text-to-speech work?
39. What is OCR?
40. What is image captioning?

### RAG and Agents

41. Explain RAG architecture.
42. Why is chunking required?
43. What are vector databases?
44. What is cosine similarity?
45. What is semantic search?
46. RAG vs fine-tuning?
47. What is an AI agent?
48. What is Agentic AI?
49. What is tool calling?
50. What is a multi-agent system?

---

# 20. How I Should Explain My Learning in an Interview

### Question: Tell me about your Generative AI learning experience.

**Sample answer:**

"I have been learning Generative AI through hands-on practice and projects. I started with the fundamentals of Generative AI and Large Language Models, and then explored different types of AI models.

I worked on text-to-image generation, text-to-speech, and image-to-text concepts. I also experimented with pre-trained models using Hugging Face and learned about fine-tuning and model evaluation.

Along with individual model experiments, I worked on AI application development, including my PathAI Coach project and OpenAI Bot.

Through these experiments, I gained practical exposure to model integration, prompt engineering, API usage, and understanding how different Generative AI technologies can be used in real-world applications. I am continuing to improve my knowledge of RAG and Agentic AI."

### Question: What did you learn from this repository?

**Sample answer:**

"This repository is where I maintain my practical learning in Generative AI. Rather than only studying theory, I try to understand concepts by working with models and building small implementations.

For example, I explored different pre-trained models through Hugging Face, experimented with image generation, learned how text can be converted into speech, and explored how AI models can understand images.

I also learned about fine-tuning and model evaluation, which helped me understand that using a model is not enough; we also need to measure how well it performs."

*These are suggested interview responses. Adjust them to match the implementations you can personally demonstrate.*

---

# 21. My Learning Roadmap

| Stage | Topics | Status |
|---|---|---|
| 1 | GenAI Fundamentals | Practiced |
| 2 | Text-to-Image | Practiced |
| 3 | Text-to-Speech | Practiced |
| 4 | Image-to-Text | Practiced |
| 5 | Hugging Face Models | Practiced |
| 6 | Fine-Tuning | Explored |
| 7 | Model Evaluation | Explored |
| 8 | OpenAI Bot | Project folder |
| 9 | PathAI Coach | Project folder |
| 10 | RAG | Continue strengthening |
| 11 | AI Agents | Continue strengthening |
| 12 | Agentic AI Workflows | Continue strengthening |
| 13 | Production GenAI Applications | Future learning |

---

# 22. Useful Learning Resources

### Official Documentation

- [OpenAI Documentation](https://platform.openai.com/docs)
- [Hugging Face Documentation](https://huggingface.co/docs)
- [Hugging Face Model Hub](https://huggingface.co/models)
- [PyTorch Documentation](https://pytorch.org/docs/stable/index.html)
- [TensorFlow Documentation](https://www.tensorflow.org/learn)
- [LangChain Documentation](https://python.langchain.com/docs/introduction/)
- [LlamaIndex Documentation](https://docs.llamaindex.ai/)
- [CrewAI Documentation](https://docs.crewai.com/)
- [Google Agent Development Kit](https://google.github.io/adk-docs/)
- [FastAPI Documentation](https://fastapi.tiangolo.com/)

### Important Research Paper

- [Attention Is All You Need](https://arxiv.org/abs/1706.03762) – Transformer architecture.
- [Language Models are Few-Shot Learners](https://arxiv.org/abs/2005.14165) – GPT-3 and few-shot learning.
- [Denoising Diffusion Probabilistic Models](https://arxiv.org/abs/2006.11239) – Diffusion models.
- [LoRA: Low-Rank Adaptation of Large Language Models](https://arxiv.org/abs/2106.09685) – Parameter-efficient fine-tuning.
- [Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks](https://arxiv.org/abs/2005.11401) – RAG.

---

# 23. My Approach to Learning

I follow a practical learning approach:

1. Understand the basic concept.
2. Learn why the technology is used.
3. Explore the available models and libraries.
4. Write Python code and run experiments.
5. Understand the input and output.
6. Test different models and parameters.
7. Observe the results and limitations.
8. Document the implementation in GitHub.
9. Prepare technical interview questions.
10. Apply the concepts in practical projects.

**My goal is to move from understanding Generative AI concepts to building useful AI-powered applications.**

---

*This repository is a continuous record of my learning and practical experiments. I will keep adding new implementations, notes, projects, and improvements as I explore Generative AI, LLMs, and Agentic AI.*
