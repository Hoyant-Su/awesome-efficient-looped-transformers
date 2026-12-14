# Contributing

Additions, corrections and scope challenges are welcome. Open a pull request, or an issue with the paper link if you would rather not edit the data file.

## Inclusion rule

A paper belongs here when both hold:

1. **It is about a looped model.** A learned layer, block or operator is reused across depth within one forward pass (looped, recurrent-depth, weight-tied, recursive or fixed-point models).
2. **Its main contribution is about efficiency.** It measures or reduces a cost of that model: parameters, FLOPs, latency, memory, energy, training compute or data.

A paper that only mentions efficiency in passing does not qualify. Negative results do: "this loop does not pay for its compute" is an efficiency finding.

## Adding a paper

1. Append an entry to `data/papers.json`:

   ```json
   {
     "id": "2510.24824",
     "title": "Parallel Loop Transformer for Efficient Test-Time Computation Scaling",
     "authors": ["First Author", "Second Author"],
     "date": "2025-10-28",
     "venue": null,
     "category": "decoding",
     "tags": ["Parallel loops", "KV cache"],
     "note": "PLT: cross-loop parallelism and shared-loop KV cut latency and memory.",
     "links": {
       "arxiv": "https://arxiv.org/abs/2510.24824",
       "github": "https://github.com/owner/repo"
     }
   }
   ```

2. Run `python3 scripts/build.py`. It validates the file and rewrites the list in `README.md`. Commit both files.

## Fields

| Field | Rule |
|:--|:--|
| `id` | arXiv ID without version. For papers not on arXiv, a short lowercase slug. |
| `title` | The current title on arXiv or the publisher page. |
| `date` | First submission date, `YYYY-MM-DD`, not the date of a later revision. |
| `venue` | `"ICLR 2025"` once accepted, otherwise `null`. |
| `category` | One of the keys below. Pick the section a reader would look in first. |
| `tags` | One to three short efficiency tags. Reuse existing tags where one fits. |
| `note` | Kept in the data file, not shown in the README. One sentence on the efficiency contribution, in your own words. Numbers only if they are in the paper. |
| `links` | `arxiv`, `paper` or `openreview` is required. Optional: `github`, `project`, `hf`. Only add a `github` link that resolves to public code. |

## Categories

| Key | Section |
|:--|:--|
| `foundations` | Foundations and Backbone Models |
| `scaling` | Scaling Laws and Cost Analysis |
| `param` | Parameter-Efficient Looped Architectures |
| `retrofit` | Retrofitting and Compressing Pretrained Models |
| `training` | Efficient Training |
| `adaptive` | Adaptive Depth and Early Exit |
| `decoding` | Parallel Loops and Speculative Decoding |
| `kv` | KV Cache and Memory |
| `quant` | Quantization, Pruning and Edge Deployment |
| `serving` | Serving Systems |
| `beyond` | Beyond Language: Vision, Diffusion, Speech and Embodied |

To propose a new category, open an issue first; the list is defined in `scripts/build.py`.
