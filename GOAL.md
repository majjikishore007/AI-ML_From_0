# The Goal: Reach Green Code's Level

My inspiration is **Green Code** and his series building **Anton**, his own LLM, from scratch.
This page breaks down one episode (training Anton on 1.1M YouTube transcripts for $100) into the
skills it shows, so I know exactly what "his level" means and where I am on the way.

## The episode in short

He trains three models with the **same architecture** on different data: YouTube transcripts,
Wikipedia, and Stack Exchange. Then he tests which is best, on a $100 budget.

### 1. Data
- YouTube and Stack Exchange text from the **Common Pile**, an ~8 TB collection of openly licensed text.
- Wikipedia: full dump → WikiExtractor → his own script to strip XML. It took him a whole day.

### 2. Speed
- Anton v1 was **pure NumPy** on the CPU, at ~500 tokens/sec. That's great for learning the maths, but too slow:
  5B tokens ÷ 500 tokens/sec ≈ 10M seconds ≈ **4 months**. The 80× bigger v2 would take ~20 years.
- He ported everything to **PyTorch** for GPUs, with strict rules:
  - his own layers, his own **AdamW** optimizer (60 lines instead of 1), his own attention;
  - only **autograd** is left to PyTorch.
- ~300 lines, about a day of work. A basic GPU gives ~10k tokens/sec, which cuts training to about a week.

### 3. A modern architecture (v1 was close to the original GPT)
| Old | New | Why |
|---|---|---|
| Sine/cosine position embeddings | **RoPE** (rotary) | Encodes the *relative* distance between tokens; handles longer contexts better |
| ReLU feed-forward layer | **SwiGLU** | Adds a gate and works better in practice ("we offer no explanation") |
| LayerNorm | **RMSNorm** | Faster, fewer parameters |
| Standard attention | **Flash attention** in **Triton** | Saves GPU memory. His was ~600 lines and took 2 weeks: profiling, mixed precision |

### 4. Training
- **Anton v2:** 230M parameters · 1,024 embedding size · 12 transformer blocks · 1,024-token context.
- Training on an A100 took ~8 hours per 5B tokens. Cost: YouTube $27, Stack Exchange $29, Wikipedia $31.
- **Anton 2.1:** the same architecture on 15B tokens of mixed data (books, science papers, Common Crawl too).
  15 hours on an H100, $60. Performs at about **GPT-2 small** level, on openly licensed data only.

### 5. Testing
- Small models can't answer "what is 2+2?" directly. For multiple-choice tests he scores how
  likely the model thinks each answer is, and picks the most likely one.
- Tests: **SciQ** (science), **Social IQa** (social common sense), **SWAG** (everyday common sense).
  Mixed data wins at science; the YouTube model beats Wikipedia and Stack Overflow at everyday speech.
- **His lesson:** the architecture was identical, so the data made all the difference.

## Steps to his level

| # | Skill | How I'll learn it | Status |
|---|---|---|---|
| 1 | Vectors, matrices, gradients | [Linear algebra](Maths/linear-algebra/) + [ML course 1](ml-specialization/) | 🟡 in progress |
| 2 | A neural network with hand-written backprop in NumPy (Anton v1 level) | ML course 2 + Karpathy's micrograd | ⬜ |
| 3 | A GPT from scratch: tokens, attention, transformer blocks | Karpathy's "Let's build GPT" / nanoGPT | ⬜ |
| 4 | PyTorch with only autograd: my own layers + AdamW | Port step 3 under his rules | ⬜ |
| 5 | RoPE (rotation matrices!), SwiGLU, RMSNorm | Papers + reimplementing them | ⬜ |
| 6 | GPUs, mixed precision, memory profiling, Triton, flash attention | The hardest part, so it comes last | ⬜ |
| 7 | Data: getting, cleaning, and counting billions of tokens | Common Pile, Wikipedia dump | ⬜ |
| 8 | Testing: scoring answers by likelihood on SciQ / Social IQa / SWAG | A small eval script | ⬜ |
| 9 | Compute and cost maths (tokens ÷ tokens/sec → time → $) | Practise on paper from day one | ⬜ |

**The main point:** almost every step is something I build, not a library I call.
