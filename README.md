# AI / ML from Zero

I'm a software engineer learning AI and machine learning from scratch, in public.

## Why: my inspiration

The person who made me want to do this is **[Green Code](https://www.youtube.com/results?search_query=Green+Code+train+LLM+from+scratch)**.
In one video he trains three language models from scratch on a $100 budget: one on 1.1 million
YouTube transcripts, one on Wikipedia, one on Stack Exchange. He builds almost everything himself
(only PyTorch's autograd is borrowed): the data pipeline, the model, his own optimizer and
flash-attention GPU code, and the benchmarks to test it.

**My goal is to reach his level:** to understand every layer of a modern LLM well enough to build
one, train it on my own data, make it fast, and measure whether it's any good. This repo is the
record of getting there from zero.

👉 **[GOAL.md](GOAL.md)**: the episode broken down into the skills it takes, and where I am on each.

## How

I'm working on two tracks at once:

1. **Machine learning:** the [DeepLearning.AI Machine Learning Specialization](https://www.deeplearning.ai/specializations/machine-learning) (Andrew Ng)
2. **Maths:** linear algebra first, with calculus and probability later, learned by hand and in code

Everything I learn goes here: notes, code, mistakes, and a daily log. Some of it will become blog posts.

## Progress

| Track | Current | Status |
|---|---|---|
| ML Specialization | Course 1, Week 1: Introduction to ML | 🟡 in progress |
| Linear algebra | M1: Vectors, span, basis | 🟡 in progress |

Daily log: **[LOG.md](LOG.md)**

## Repo layout

```
.
├── LOG.md                    # dated daily log: what I did, what clicked, what didn't
├── ml-specialization/        # Andrew Ng's ML Specialization: notes + my own code, by course/week
├── Maths/
│   ├── linear-algebra/       # hand-built linear algebra (pure Python + tests), problems, journal
│   └── resources/            # roadmaps and reference notes
└── blog/drafts/              # rough blog posts written from the notes
```

## Setup

```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
pytest Maths/linear-algebra     # run the linear algebra tests
jupyter lab                     # for notebooks
```

## Resources

- [Machine Learning Specialization](https://www.deeplearning.ai/specializations/machine-learning), DeepLearning.AI / Stanford
- [3Blue1Brown: Essence of Linear Algebra](https://www.youtube.com/playlist?list=PLZHQObOWTQDPD3MizzM2xVFitgF8hE_ab)
- Gilbert Strang, *Linear Algebra and Its Applications*
- Deisenroth, Faisal, Ong, [*Mathematics for Machine Learning*](https://mml-book.github.io/) (free PDF)
