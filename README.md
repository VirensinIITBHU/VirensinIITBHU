<p align="center">
  <picture>
    <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="assets/hero-mobile-dark.svg">
    <source media="(max-width: 600px) and (prefers-color-scheme: light)" srcset="assets/hero-mobile-light.svg">
    <source media="(prefers-color-scheme: dark)" srcset="assets/hero-dark.svg">
    <img src="assets/hero-light.svg" width="100%" alt="Virendra Singh. I build RAG that shows its sources, agents that call real tools, streaming APIs, databases you can question, vision models and full-stack apps, with tests for all of it.">
  </picture>
</p>

<p align="center">
  <a href="#hiring"><picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/go-hiring-dark.svg">
    <img src="assets/go-hiring-light.svg" width="260" alt="Hiring? The 30-second version">
  </picture></a>
  <a href="#work"><picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/go-code-dark.svg">
    <img src="assets/go-code-light.svg" width="260" alt="Here for the code? Six projects, explained">
  </picture></a>
  <a href="#build"><picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/go-build-dark.svg">
    <img src="assets/go-build-light.svg" width="260" alt="Got an idea? Build it with me">
  </picture></a>
</p>

<p align="center">
  <a href="https://virendrasingh-ai-ml.vercel.app">Portfolio</a> ·
  <a href="https://virendrasingh-ai-ml.vercel.app/resume.pdf">Résumé</a> ·
  <a href="https://huggingface.co/virennsinggh">Hugging Face</a> ·
  <a href="mailto:virendra.singh.met24@itbhu.ac.in">Email</a> ·
  <a href="https://www.linkedin.com/in/virendra-singh-08b0532b4/">LinkedIn</a>
</p>

<p align="center">
  <a href="https://github.com/VirensinIITBHU?achievement=pull-shark&tab=achievements"><img src="assets/badge-pull-shark.svg" width="96" alt="GitHub achievement: Pull Shark"></a>
  <br>
  <sub><b>Pull Shark</b> · GitHub achievement for merged pull requests</sub>
</p>

<a id="hiring"></a>
## The 30-second version

- **Who:** Integrated Dual Degree student in Metallurgical Engineering at IIT (BHU) Varanasi, class of 2029.
- **How I got here:** segmenting steel microstructures. That is the banner above: grains in polished steel, coloured in one by one.
- **What I build:** RAG, tool-using agents and vision models, plus the APIs, databases and front ends that ship them.
- **Proof:** third place through round two of the Tredence Hackathon, solo. Three live apps below.
- **Looking for:** AI, ML and agent engineering roles.

## May to December 2026

<p align="center">
  <picture>
    <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="assets/journey-mobile-dark.svg">
    <source media="(max-width: 600px) and (prefers-color-scheme: light)" srcset="assets/journey-mobile-light.svg">
    <source media="(prefers-color-scheme: dark)" srcset="assets/journey-dark.svg">
    <img src="assets/journey-light.svg" width="100%" alt="May: first live chatbot. June: hybrid RAG, 97.83% Recall@10. September: two vision studies for the Inter IIT Prepathon. October: CareFlow AI, third through round two, and an RLVR agent. December: Inter IIT Tech Meet 15.0, with reinforcement learning, PPO and MuJoCo, and a supply chain context graph on Neo4j and LangGraph.">
  </picture>
</p>

Steel changes colour as it heats: straw, bronze, purple, blue. Same idea here, one stage per project.

<a id="work"></a>
## Six projects

### [Supply Chain Context Graph](https://github.com/VirensinIITBHU/Graph-Query-Engine)

<a href="https://github.com/VirensinIITBHU/Graph-Query-Engine"><picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/orders-dark.svg">
    <img src="assets/orders-light.svg" align="right" width="380" alt="Of 100 orders, 86 were delivered, 83 were invoiced and 3 invoices are still valid">
  </picture></a>

Ask what happened to any order, in English, Hindi or Hinglish. An LLM picks a tested query or writes a read-only one against a Neo4j graph. Every ID and number in the answer must appear in the rows that came back. If one doesn't, the answer is rewritten or the rows are shown instead.

**What it found:** of 100 orders in the sample data, only 3 still have a valid invoice.

`Neo4j` `LangGraph` `FastAPI` `Next.js`

[Code](https://github.com/VirensinIITBHU/Graph-Query-Engine) · [Architecture](https://github.com/VirensinIITBHU/Graph-Query-Engine/blob/HEAD/ARCHITECTURE.md)

<br clear="both">

### [CareFlow AI](https://github.com/VirensinIITBHU/careflow-ai)

<a href="https://github.com/VirensinIITBHU/careflow-ai"><picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/careflow-dark.svg">
    <img src="assets/careflow-light.svg" align="right" width="380" alt="The spoken words do din se tez bukhar hai, linked to the extracted facts: 2 days, high fever">
  </picture></a>

Patient intake for busy clinics. It suggests the next question while the patient is still talking, then links every extracted fact to the exact words it came from. Fixed rules set the risk tier. Models can add a warning but never remove one.

**Result:** built solo, third place through round two of the Tredence Hackathon. All 116 offline rule-benchmark cases pass. Synthetic data only, not for clinical use.

`React` `TypeScript` `FastAPI` `WebSockets`

[Live app](https://careflow-ai-zeta.vercel.app) · [Code](https://github.com/VirensinIITBHU/careflow-ai)

<br clear="both">

### [VirenRAGLab](https://github.com/VirensinIITBHU/Viren_RAG_LAB)

<a href="https://github.com/VirensinIITBHU/Viren_RAG_LAB"><picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/rag-dark.svg">
    <img src="assets/rag-light.svg" align="right" width="380" alt="BM25 and dense search results merged into one re-ranked list">
  </picture></a>

Question answering over your own PDFs that shows its work: what each search step returned, how long it took, what it cost and the prompt the model received. Includes a lab for comparing six chunking strategies.

**Result:** 91.78% Recall@10 and 82.93% faithfulness. Context precision is the weak spot at 53.88%.

`Qdrant` `BM25` `Cross-encoder` `FastAPI` `Next.js`

[Live app](https://virenraglab-frontend.vercel.app) · [Code](https://github.com/VirensinIITBHU/Viren_RAG_LAB)

<br clear="both">

### [RLVR To-Do Agent](https://github.com/VirensinIITBHU/RLVR-To-Do-Agent)

<a href="https://github.com/VirensinIITBHU/RLVR-To-Do-Agent"><picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/rlvr-dark.svg">
    <img src="assets/rlvr-light.svg" align="right" width="380" alt="A to-do list whose final state earns a reward of 1.0">
  </picture></a>

Teaching a 1.5B model to use tools on a 6 GB laptop GPU. A 120B teacher solves tasks, only perfect runs are kept, and the small model learns from those before GRPO training. The reward is a Python function that checks the final list, so there is no LLM judge.

`Qwen2.5-1.5B` `LoRA` `GRPO` `TRL`

[Code](https://github.com/VirensinIITBHU/RLVR-To-Do-Agent)

<br clear="both">

### [Thin-structure segmentation](https://github.com/VirensinIITBHU/thin-structure-segmentation-demo)

<a href="https://thin-structure-segmentation-demo.vercel.app"><picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/solar-dark.svg">
    <img src="assets/solar-light.svg" align="right" width="380" alt="The same solar filaments drawn at 2048 pixels, crisp, and at 512 pixels, blurred into blocks">
  </picture></a>

Does shrinking an image lose the details that matter? I trained on solar images at 2048 px and at 512 px, then repeated the test on retinal vessels.

**Result:** native resolution recovered 18.3 points more thin-vessel recall with EdgeAttNet. On solar filaments, overall IoU came out level. Preliminary, one training seed.

`PyTorch` `U-Net` `ResNet34` `EdgeAttNet`

[Live demo](https://thin-structure-segmentation-demo.vercel.app) · [Code](https://github.com/VirensinIITBHU/thin-structure-segmentation-demo) · [First version, Inter IIT Prepathon](https://github.com/VirensinIITBHU/Automated-Segmentation-of-Solar-Filaments)

<br clear="both">

### [VLM hallucination](https://github.com/VirensinIITBHU/fine-tuning-VLM)

<a href="https://github.com/VirensinIITBHU/fine-tuning-VLM"><picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/vlm-dark.svg">
    <img src="assets/vlm-light.svg" align="right" width="380" alt="Illustration: a plate and a knife. Asked whether there is a fork, the answer changes from yes to no">
  </picture></a>

Vision models tend to say yes to things that aren't in the picture. See a knife, claim a fork. I fine-tuned SmolVLM-500M with LoRA to trust the image more.

**Result:** false positives on adversarial POPE fell from 0.20 to 0.16 at 0.81 accuracy, training 0.44% of the parameters.

`SmolVLM` `LoRA` `PEFT` `POPE`

[Try it in Colab](https://colab.research.google.com/github/VirensinIITBHU/fine-tuning-VLM/blob/main/colab_demo.ipynb) · [Results](https://huggingface.co/spaces/virennsinggh/vlm-hallucination-lora) · [Code](https://github.com/VirensinIITBHU/fine-tuning-VLM)

<br clear="both">

<details>
<summary><b>More from the workshop</b></summary>
<br>

- [Reliable video integrity](https://github.com/VirensinIITBHU/reliable-video-integrity): uploads that survive a bad network, then a frame-by-frame check for drops and duplicates. 25 of 25 test scenarios pass.
- [Hybrid Parent-Child RAG](https://github.com/VirensinIITBHU/Hybrid-ParentChild-RAG): where VirenRAGLab began. Hybrid search reached 97.83% Recall@10 on 46 questions.
- [ResumeEvalBench](https://github.com/VirensinIITBHU/ResumeEvalBench-LLM-Extraction-Evaluation-Pipeline): measures whether a prompt change really improves extraction.
- [Sung Jinwoo chatbot](https://github.com/VirensinIITBHU/sung-jinwoo-chatbot): my first deployed AI app.

</details>

## Toolbox

- **Models:** PyTorch, Transformers, PEFT / LoRA, TRL, scikit-learn
- **Retrieval and agents:** Qdrant, Neo4j, BM25, cross-encoders, LangGraph, Pydantic
- **Apps:** FastAPI, React, Next.js, TypeScript, Postgres, Docker
- **Languages:** Python, C++, JavaScript, TypeScript, SQL

<a id="build"></a>
## Build with me

I'm going deeper into reinforcement learning and agents, and working toward my first open-source contribution. If you have a problem where the answer has to be checkable, [email me](mailto:virendra.singh.met24@itbhu.ac.in).
