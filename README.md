<!-- Generated from templates/README.md. -->
<div align="center">

# Levels of Embodied Intelligence

**A Vision and Roadmap toward Self-Evolving Robots**

[English](README.md) · [简体中文](README.zh-CN.md)

[![arXiv](assets/badges/paper.svg)](https://arxiv.org/abs/2612.05701)
[![Project](assets/badges/project.svg)](https://roban-ai.github.io/blog/levels-of-embodied-intelligence/)
[![Papers](assets/badges/catalog.svg)](#paper-list)
[![Contribute](assets/badges/contribute.svg)](CONTRIBUTING.md)

[**arXiv Paper**](https://arxiv.org/abs/2612.05701) · [**PDF**](https://arxiv.org/pdf/2612.05701) · [**Project Page**](https://roban-ai.github.io/blog/levels-of-embodied-intelligence/) · [News](#news) · [Video](#video) · [Paper List](#paper-list) · [Citation](#citation)

</div>

In many robot systems, people still decide what experience to collect, when to learn, and which updates to retain. **Levels of Embodied Intelligence (LoEI)** treats a robot's ability to manage its own learning as part of embodied intelligence, alongside the breadth of tasks it can perform.

We take the **complete deployed system** as the unit of analysis. Lasting improvements can reside in policy weights, persistent memory, executable skills, tools, and code; the robot's body and hardware also shape what it can learn and do.

![Six levels of learning autonomy, from engineered control to improving the learning system.](assets/research-landscape.png)

<a id="news"></a>

## News

- **2026-12-08** — **[Media]** LoEI is featured in a [report by 具身智能之心 (WeChat)](https://mp.weixin.qq.com/s/NhvtDVSUPFZMxqPmLCmfew).
- **2026-12-04** — **[arXiv Release]** Our paper *Levels of Embodied Intelligence: A Vision and Roadmap toward Self-Evolving Robots* is now live on [arXiv (2612.05701)](https://arxiv.org/abs/2612.05701), alongside the [interactive project page](https://roban-ai.github.io/blog/levels-of-embodied-intelligence/) and this companion repository.

<a id="video"></a>

## Overview video

https://github.com/user-attachments/assets/7b2e1d39-8644-4716-8516-3560e3b30ac4

<a id="six-levels"></a>

## Six levels of embodied intelligence

| Level | Name | Central distinction |
| :---: | --- | --- |
| **L0** | Scripted | Execute behavior specified by a fixed program or control law without a learned component. |
| **L1** | Specialist | Learn a bounded task family, including bounded online adaptation within that scope. |
| **L2** | Generalist | Generalize across tasks with a fixed pretraining repertoire; replanning and transient context do not establish lasting learning. |
| **L3** | Self-Practice | Turn operating experience into persistent, attributable capability gains against a matched control with bounded human help. |
| **L4** | Lifelong Intelligence | Self-initiate learning cycles to accumulate new skill families while independently verifying retention of earlier skills. |
| **L5** | Embodied AGI | Improve how future learning works (methods, models, data, evaluation, and hardware setup) with validation on the physical system. |

Our roadmap moves from **reliable improvement through operating experience**, to **long-term skill accumulation with retention**, and further toward **improving the learning system itself**—its methods, models, data, and hardware. L3–L5 describe research goals; placing a system requires evidence from its deployed learning process.

<a id="paper-list"></a>

## Related papers and code

The following papers and official resources support the technical directions discussed in the paper.

- [Intelligence and learning foundations](#foundations)
- [Data and robot experience](#data)
- [World models and simulation](#world-models)
- [Policies and agent harnesses](#policies)
- [Grounding, grasping and motion](#grounding-motion)
- [Navigation and complete robot systems](#robot-systems)
- [Memory, context and skills](#memory)
- [Feedback and self-improvement](#improvement)
- [Multimodal interaction and dexterity](#interaction)
- [Evaluation and benchmarks](#evaluation)
- [Safe learning and deployment](#safety)
- [Related surveys and perspectives](#related-surveys)

<a id="foundations"></a>

### Intelligence and learning foundations

- **Position: Levels of AGI for Operationalizing Progress on the Path to AGI**. *ICML 2024*. [[Paper]](https://proceedings.mlr.press/v235/morris24b.html)
- **Adaptive Control**. *2008*. [[Book]](https://portal.research.lu.se/en/publications/adaptive-control-2-rev-dover-ed/)
- **What Is Intrinsic Motivation? A Typology of Computational Approaches**. *Frontiers in Neurorobotics, 2007*. [[Paper]](https://doi.org/10.3389/neuro.12.006.2007)
- **Curious Model-Building Control Systems**. *IEEE International Joint Conference on Neural Networks, 1991*. [[Paper]](https://doi.org/10.1109/IJCNN.1991.170605)

<a id="data"></a>

### Data and robot experience

- **EmbodiedSmith: Scaling Embodied Data through Recursive Self-Improvement Flywheel in Simulation**. *arXiv, 2026*. [[Paper]](https://arxiv.org/abs/2610.07969)
- **RaC: Robot Learning for Long-Horizon Tasks by Scaling Recovery and Correction**. *IEEE Transactions on Robotics, 2026*. [[Paper]](https://doi.org/10.1109/TRO.2026.3706552)
- **SUGAR: A Scalable Human-Video-Driven Generalizable Humanoid Loco-Manipulation Learning Framework**. *arXiv, 2026*. [[Paper]](https://arxiv.org/abs/2605.20373)
- **DexFlyWheel: A Scalable and Self-Improving Data Generation Framework for Dexterous Manipulation**. *NeurIPS 2025*. [[Paper]](https://doi.org/10.52202/085713-0150)
- **EgoMimic: Scaling Imitation Learning via Egocentric Video**. *ICRA 2025*. [[Paper]](https://doi.org/10.1109/ICRA55743.2025.11127989)
- **Self-Improving Embodied Foundation Models**. *NeurIPS 2025*. [[Paper]](https://proceedings.neurips.cc/paper_files/paper/2025/hash/a3ac59dc0bf607fa35535f546110fc34-Abstract-Conference.html)
- **AdaDemo: Data-Efficient Demonstration Expansion for Generalist Robotic Agent**. *International Symposium of Robotics Research, 2024*. [[Paper]](https://research.nvidia.com/labs/srl/publication/mu-2024-ada-demo/)
- **AutoRT: Embodied Foundation Models for Large Scale Orchestration of Robotic Agents**. *arXiv, 2024*. [[Paper]](https://arxiv.org/abs/2401.12963) [[Project]](https://deepmind.google/research/publications/48151/)
- **DROID: A Large-Scale In-The-Wild Robot Manipulation Dataset**. *RSS 2024*. [[Paper]](https://roboticsproceedings.org/rss20/p120.html) [[Code]](https://github.com/droid-dataset/droid) [[Project]](https://droid-dataset.github.io/) [[Data]](https://droid-dataset.github.io/droid/the-droid-dataset.html)
- **GenSim: Generating Robotic Simulation Tasks via Large Language Models**. *ICLR 2024*. [[Paper]](https://proceedings.iclr.cc/paper_files/paper/2024/hash/143ea4a156ef64f32d4d905206cf32e1-Abstract-Conference.html)
- **Open X-Embodiment: Robotic Learning Datasets and RT-X Models**. *ICRA 2024*. [[Paper]](https://ieeexplore.ieee.org/document/10611477) [[Code]](https://github.com/google-deepmind/open_x_embodiment) [[Project]](https://robotics-transformer-x.github.io/) [[Data]](https://docs.google.com/spreadsheets/d/1rPBD77tk60AEIGZrGSODwyyzs5FgCU9Uz3h-3_t2A9g/edit#gid=0) [[Model (RT-1-X)]](https://github.com/google-deepmind/open_x_embodiment#rt-1-x-model-checkpoint)
- **Fleet-DAgger: Interactive Robot Fleet Learning with Scalable Human Supervision**. *CoRL 2023*. [[Paper]](https://proceedings.mlr.press/v205/hoque23a.html)
- **MimicGen: A Data Generation System for Scalable Robot Learning using Human Demonstrations**. *CoRL 2023*. [[Paper]](https://proceedings.mlr.press/v229/mandlekar23a.html) [[Code]](https://github.com/NVlabs/mimicgen) [[Project]](https://mimicgen.github.io/) [[Data]](https://huggingface.co/datasets/amandlek/mimicgen_datasets)
- **Learning to Walk in the Real World with Minimal Human Effort**. *CoRL 2020*. [[Paper]](https://proceedings.mlr.press/v155/ha21c.html)
- **A Reduction of Imitation Learning and Structured Prediction to No-Regret Online Learning**. *Proceedings of the Fourteenth International Conference on Artificial Intelligence and Statistics, 2011*. [[Paper]](https://proceedings.mlr.press/v15/ross11a.html)

<a id="world-models"></a>

### World models and simulation

- **AffordanceWAM: Affordance-Aware Joint World-Action Modeling for Robot Manipulation**. *arXiv, 2026*. [[Paper]](https://arxiv.org/abs/2609.22332)
- **AgentGarten: Code Worlds for Evolving Agents**. *arXiv, 2026*. [[Paper]](https://arxiv.org/abs/2610.12374)
- **CLAP: Cross-Embodiment Video World Models are Zero-Shot Physical Simulators**. *arXiv, 2026*. [[Paper]](https://arxiv.org/abs/2608.27406)
- **Ctrl-World: A Controllable Generative World Model for Robot Manipulation**. *ICLR 2026*. [[Paper]](https://openreview.net/forum?id=748bHL2BAv)
- **DeformSmith: Physics Harness-Guided Hierarchical Generation of Deformable Assets for Robot Manipulation**. *arXiv, 2026*. [[Paper]](https://arxiv.org/abs/2609.18620)
- **DexSim2Real: Foundation Model-Guided Sim-to-Real Transfer for Generalizable Dexterous Manipulation**. *arXiv, 2026*. [[Paper]](https://arxiv.org/abs/2605.05241)
- **DSWAM: A Dual-System World Action Foundation Model for Fine-Grained Robot Manipulation**. *arXiv, 2026*. [[Paper]](https://arxiv.org/abs/2607.04927) [[Project]](https://ds-wam.github.io/)
- **Elastra: A Simulation Framework for Elastic Bodies**. *arXiv, 2026*. [[Paper]](https://arxiv.org/abs/2611.15112) [[Code]](https://github.com/WhymustIhaveaname/elastra) [[Project]](https://github.com/yichg/elastra) [[Model]](https://huggingface.co/chugangyi/elastra-host-residual)
- **Openwam: An open, modular exploration towards systematic world-action model pretraining**. *arXiv, 2026*. [[Paper]](https://arxiv.org/abs/2609.07398)
- **Effective Parameters, Real Behavior: Renormalization for Robotics -- From Infinite Electron Mass to Sim-to-Real Gap**. *arXiv, 2026*. [[Paper]](https://arxiv.org/abs/2607.24079) [[Code]](https://github.com/WhymustIhaveaname/R4R)
- **SuperMimic: Scaling Humanoid Whole-Body Control with One Differentiable World Model**. *CoRL 2026 (accepted)*. [[Paper]](https://arxiv.org/abs/2610.28480) [[Project]](https://supermimic.github.io/)
- **Tacchi 2.0: A Low Computational Cost and Comprehensive Dynamic Contact Simulator for Vision-Based Tactile Sensors**. *Sensors and Actuators A: Physical, 2026*. [[Paper]](https://doi.org/10.1016/j.sna.2026.117856)
- **Video Prediction Policy 2: Predict Better, Act Better**. *arXiv, 2026*. [[Paper]](https://arxiv.org/abs/2610.10270) [[Code]](https://github.com/roboterax/video-prediction-policy-2) [[Project]](https://robert-gyj.github.io/video-prediction-policy-2/) [[Data (post-training)]](https://huggingface.co/datasets/RoboDojo-Benchmark/RoboDojo/tree/cefcfbbf2497103fe46b99039dbd381976fe4a42/data/RoboDojo_ee_lerobot_v30_video) [[Model]](https://huggingface.co/Haodong082399/VPP2)
- **WALL-WM: Carving World Action Modeling at the Event Joints**. *arXiv, 2026*. [[Paper]](https://arxiv.org/abs/2606.01955)
- **COSMOS World Foundation Model Platform for Physical AI**. *arXiv, 2025*. [[Paper]](https://arxiv.org/abs/2501.03575)
- **Mastering Diverse Control Tasks through World Models**. *Nature, 2025*. [[Paper]](https://doi.org/10.1038/s41586-025-08744-2)
- **V-JEPA 2: Self-Supervised Video Models Enable Understanding, Prediction and Planning**. *arXiv, 2025*. [[Paper]](https://arxiv.org/abs/2506.09985)
- **Learning Interactive Real-World Simulators**. *ICLR 2024*. [[Paper]](https://proceedings.iclr.cc/paper_files/paper/2024/hash/c4d66eae503694424123b93ac0fbaf17-Abstract-Conference.html)
- **Revisiting Feature Prediction for Learning Visual Representations from Video**. *TMLR, 2024*. [[Paper]](https://openreview.net/forum?id=QaCCuDfBk2)
- **DayDreamer: World Models for Physical Robot Learning**. *CoRL 2022*. [[Paper]](https://proceedings.mlr.press/v205/wu23c.html) [[Code]](https://github.com/danijar/daydreamer) [[Project]](https://danijar.com/project/daydreamer/)
- **Self-Supervised Learning from Images with a Joint-Embedding Predictive Architecture**. *CVPR 2023*. [[Paper]](https://openaccess.thecvf.com/content/CVPR2023/html/Assran_Self-Supervised_Learning_From_Images_With_a_Joint-Embedding_Predictive_Architecture_CVPR_2023_paper.html)
- **Tacchi: A Pluggable and Low Computational Cost Elastomer Deformation Simulator for Optical Tactile Sensors**. *IEEE Robotics and Automation Letters, 2023*. [[Paper]](https://doi.org/10.1109/LRA.2023.3237042)
- **Learning to Walk in Minutes Using Massively Parallel Deep Reinforcement Learning**. *CoRL 2022*. [[Paper]](https://proceedings.mlr.press/v164/rudin22a.html)
- **Deep Reinforcement Learning in a Handful of Trials Using Probabilistic Dynamics Models**. *NeurIPS 2018*. [[Paper]](https://proceedings.neurips.cc/paper/2018/hash/352feb18797c3705f2bdf0ef3c8a9a40-Abstract.html)
- **Domain Randomization for Transferring Deep Neural Networks from Simulation to the Real World**. *IROS 2017*. [[Paper]](https://doi.org/10.1109/IROS.2017.8202133)

<a id="policies"></a>

### Policies and agent harnesses

- **ABot-M0.5: Unified Mobility-and-Manipulation World Action Model**. *arXiv, 2026*. [[Paper]](https://arxiv.org/abs/2607.00678)
- **G0.5: One Autoregressive Stream for Robot Reasoning and Action**. *arXiv, 2026*. [[Paper]](https://arxiv.org/abs/2608.11739)
- **GigaBrain-0.5M&#42;: A VLA That Learns From World Model-Based Reinforcement Learning**. *arXiv, 2026*. [[Paper]](https://arxiv.org/abs/2602.12099)
- **Harness VLA: Steering Frozen VLAs into Reliable Manipulation Primitives via Memory-Guided Agents**. *arXiv, 2026*. [[Paper]](https://arxiv.org/abs/2607.08448)
- **HexaShell: A Thin Harness for Exploring the Limits of VLM Agents as Robot Coding Agents**. *arXiv, 2026*. [[Paper]](https://arxiv.org/abs/2610.23479v1)
- **LAW: Unifying Language, Action, and World Modeling for Agentic Physical Intelligence**. *arXiv, 2026*. [[Paper]](https://arxiv.org/abs/2610.23334)
- **LLMs are General Asynchronous Agents**. *arXiv, 2026*. [[Paper]](https://arxiv.org/abs/2609.35427)
- **ReconVLA: Reconstructive vision-language-action model as effective robot perceiver**. *AAAI 2026*. [[Paper]](https://doi.org/10.1609/aaai.v40i22.38921)
- **RoboHarness: A Simple Harness Outperforms VLA and World Action Models**. *arXiv, 2026*. [[Paper]](https://arxiv.org/abs/2610.14018v2) [[Code]](https://github.com/BinceQu/RoboHarness) [[Project]](https://bincequ.github.io/RoboHarness/) [[Data (eval assets)]](https://huggingface.co/datasets/BinceQu/RoboHarness-assets)
- **RT-VLA: Real-Time Vision-Language-Action Models via Knowledge Distillation**. *arXiv, 2026*. [[Paper]](https://arxiv.org/abs/2606.14010)
- **TIC-VLA: A Think-in-Control Vision-Language-Action Model for Robot Navigation in Dynamic Environments**. *ICML 2026*. [[Paper]](https://proceedings.mlr.press/v306/huang26cd.html)
- **UniWAM: Unified World-Action Model**. *arXiv, 2026*. [[Paper]](https://arxiv.org/abs/2610.02054v1)
- **World Action Agent: Harnessing VLMs for Robot Manipulation via World Action Rehearsal**. *arXiv, 2026*. [[Paper]](https://arxiv.org/abs/2609.29964)
- **π0.7: A Steerable Generalist Robotic Foundation Model with Emergent Capabilities**. *arXiv, 2026*. [[Paper]](https://arxiv.org/abs/2604.15483)
- **ALOHA Unleashed: A Simple Recipe for Robot Dexterity**. *CoRL 2025*. [[Paper]](https://proceedings.mlr.press/v270/zhao25b.html)
- **Gemini Robotics: Bringing AI into the Physical World**. *arXiv, 2025*. [[Paper]](https://arxiv.org/abs/2503.20020)
- **GR00T N1: An Open Foundation Model for Generalist Humanoid Robots**. *arXiv, 2025*. [[Paper]](https://arxiv.org/abs/2503.14734)
- **OpenVLA: An Open-Source Vision-Language-Action Model**. *CoRL 2024*. [[Paper]](https://proceedings.mlr.press/v270/kim25c.html) [[Code]](https://github.com/openvla/openvla) [[Project]](https://openvla.github.io/) [[Data (upstream)]](https://github.com/google-deepmind/open_x_embodiment) [[Model]](https://huggingface.co/openvla/openvla-7b)
- **RDT-1B: A Diffusion Foundation Model for Bimanual Manipulation**. *ICLR 2025*. [[Paper]](https://proceedings.iclr.cc/paper_files/paper/2025/hash/49f80e4d2471ad4f2edf4f5f1ab62339-Abstract-Conference.html)
- **SHADOW: Leveraging Segmentation Masks for Cross-Embodiment Policy Transfer**. *CoRL 2025*. [[Paper]](https://proceedings.mlr.press/v270/lepert25a.html)
- **SmolVLA: A Vision-Language-Action Model for Affordable and Efficient Robotics**. *arXiv, 2025*. [[Paper]](https://arxiv.org/abs/2506.01844)
- **VLA-RAIL: A Real-Time Asynchronous Inference Linker for VLA Models and Robots**. *arXiv, 2025*. [[Paper]](https://arxiv.org/abs/2512.24673)
- **VLASH: Real-Time VLAs via Future-State-Aware Asynchronous Inference**. *arXiv, 2025*. [[Paper]](https://arxiv.org/abs/2512.01031)
- **π0: A Vision-Language-Action Flow Model for General Robot Control**. *RSS 2025*. [[Paper]](https://roboticsproceedings.org/rss21/p010.html)
- **Gorilla: Large Language Model Connected with Massive APIs**. *NeurIPS 2024*. [[Paper]](https://proceedings.neurips.cc/paper_files/paper/2024/file/e4c61f578ff07830f5c37378dd3ecb0d-Paper-Conference.pdf)
- **GR-2: A Generative Video-Language-Action Model with Web-Scale Knowledge for Robot Manipulation**. *arXiv, 2024*. [[Paper]](https://arxiv.org/abs/2410.06158)
- **Large Language Models as Tool Makers**. *ICLR 2024*. [[Paper]](https://proceedings.iclr.cc/paper_files/paper/2024/hash/ed91353f700d113e5d848c7e04a858b0-Abstract-Conference.html)
- **Octo: An Open-Source Generalist Robot Policy**. *RSS 2024*. [[Paper]](https://roboticsproceedings.org/rss20/p090.html) [[Code]](https://github.com/octo-models/octo) [[Project]](https://octo-models.github.io/) [[Data (Open X)]](https://robotics-transformer-x.github.io/) [[Model]](https://huggingface.co/rail-berkeley/octo-base)
- **Scaling Proprioceptive-Visual Learning with Heterogeneous Pre-trained Transformers**. *NeurIPS 2024*. [[Paper]](https://doi.org/10.52202/079017-3952)
- **Code as Policies: Language Model Programs for Embodied Control**. *ICRA 2023*. [[Paper]](https://ieeexplore.ieee.org/document/10160591) [[Code]](https://github.com/google-research/google-research/tree/master/code_as_policies) [[Project]](https://code-as-policies.github.io/)
- **Diffusion Policy: Visuomotor Policy Learning via Action Diffusion**. *RSS 2023*. [[Paper]](https://roboticsproceedings.org/rss19/p026.html) [[Code]](https://github.com/columbia-ai-robotics/diffusion_policy) [[Project]](https://diffusion-policy.cs.columbia.edu/) [[Data]](https://diffusion-policy.cs.columbia.edu/data/training/) [[Model]](https://diffusion-policy.cs.columbia.edu/data/experiments/)
- **Learning Fine-Grained Bimanual Manipulation with Low-Cost Hardware**. *RSS 2023*. [[Paper]](https://doi.org/10.15607/RSS.2023.XIX.016) [[Code]](https://github.com/tonyzhaozh/act) [[Project]](https://tonyzhaozh.github.io/aloha/)
- **ReAct: Synergizing Reasoning and Acting in Language Models**. *ICLR 2023*. [[Paper]](https://openreview.net/forum?id=WE_vluYUL-X)
- **RT-1: Robotics Transformer for Real-World Control at Scale**. *RSS 2023*. [[Paper]](https://roboticsproceedings.org/rss19/p025.html) [[Code]](https://github.com/google-research/robotics_transformer) [[Project]](https://robotics-transformer1.github.io/) [[Data]](https://console.cloud.google.com/storage/browser/gresearch/rt-1-data-release) [[Model]](https://github.com/google-research/robotics_transformer/tree/master/trained_checkpoints)
- **RT-2: Vision-Language-Action Models Transfer Web Knowledge to Robotic Control**. *CoRL 2023*. [[Paper]](https://proceedings.mlr.press/v229/zitkovich23a.html) [[Project]](https://robotics-transformer2.github.io/)
- **Toolformer: Language Models Can Teach Themselves to Use Tools**. *NeurIPS 2023*. [[Paper]](https://proceedings.neurips.cc/paper_files/paper/2023/hash/d842425e4bf79ba039352da0f658a906-Abstract-Conference.html)
- **BC-Z: Zero-Shot Task Generalization with Robotic Imitation Learning**. *CoRL 2022*. [[Paper]](https://proceedings.mlr.press/v164/jang22a.html)
- **Scalable Deep Reinforcement Learning for Vision-Based Robotic Manipulation**. *CoRL 2018*. [[Paper]](https://proceedings.mlr.press/v87/kalashnikov18a.html)
- **End-to-End Training of Deep Visuomotor Policies**. *Journal of Machine Learning Research, 2016*. [[Paper]](https://www.jmlr.org/papers/v17/15-522.html)

<a id="grounding-motion"></a>

### Grounding, grasping and motion

- **A3D: Adaptive affordance assembly with dual-arm manipulation**. *AAAI 2026*. [[Paper]](https://doi.org/10.1609/aaai.v40i22.38907)
- **AffordanceVLA: A vision-language-action model empowering action generation through affordance-aware understanding**. *arXiv, 2026*. [[Paper]](https://arxiv.org/abs/2606.06155)
- **AFUN: Towards an Affordance Foundation Model for Functionality Understanding**. *arXiv, 2026*. [[Paper]](https://arxiv.org/abs/2606.02551)
- **cuRoboV2: Dynamics-Aware Motion Generation with Depth-Fused Distance Fields for High-DoF Robots**. *arXiv, 2026*. [[Paper]](https://arxiv.org/abs/2603.05493)
- **GraspGen: A Diffusion-based Framework for 6-DOF Grasping with On-Generator Training**. *ICRA 2026*. [[Paper]](https://research.nvidia.com/labs/lpr/publication/murali2026graspgen/) [[Code]](https://github.com/NVlabs/GraspGen) [[Project]](https://graspgen.github.io/) [[Data]](https://huggingface.co/datasets/nvidia/PhysicalAI-Robotics-GraspGen) [[Model]](https://huggingface.co/adithyamurali/GraspGenModels)
- **GroundAnything: Reconciling Parallel Decoding with Precise Visual Grounding at Flash Speed**. *arXiv, 2026*. [[Paper]](https://arxiv.org/abs/2609.39600)
- **GroundingPI: A Grounding Foundation Model towards Physical Intelligence with Visual Primitives**. *arXiv, 2026*. [[Paper]](https://arxiv.org/abs/2609.39601) [[Code]](https://github.com/groundingpi/GroundingPI) [[Project]](https://groundingpi.github.io/) [[Model]](https://huggingface.co/GroundingPI/GroundingPI)
- **RynnBrain 1.1: Towards More Capable and Generalizable Embodied Foundation Model**. *arXiv, 2026*. [[Paper]](https://arxiv.org/abs/2607.17977)
- **ReKep: Spatio-Temporal Reasoning of Relational Keypoint Constraints for Robotic Manipulation**. *CoRL 2024*. [[Paper]](https://proceedings.mlr.press/v270/huang25g.html) [[Code]](https://github.com/huangwl18/ReKep) [[Project]](https://rekep-robot.github.io/)
- **RT-Affordance: Affordances are Versatile Intermediate Representations for Robot Manipulation**. *ICRA 2025*. [[Paper]](https://ieeexplore.ieee.org/document/11127525)
- **Affordances from Human Videos as a Versatile Representation for Robotics**. *CVPR 2023*. [[Paper]](https://openaccess.thecvf.com/content/CVPR2023/html/Bahl_Affordances_From_Human_Videos_as_a_Versatile_Representation_for_Robotics_CVPR_2023_paper.html)
- **cuRobo: Parallelized Collision-Free Minimum-Jerk Robot Motion Generation**. *arXiv, 2023*. [[Paper]](https://arxiv.org/abs/2310.17274) [[Code (v1)]](https://github.com/NVlabs/curobo/tree/v0.7.8) [[Project]](https://curobo.org/)
- **Do As I Can, Not As I Say: Grounding Language in Robotic Affordances**. *CoRL 2023*. [[Paper]](https://proceedings.mlr.press/v205/ichter23a.html)
- **VoxPoser: Composable 3D Value Maps for Robotic Manipulation with Language Models**. *CoRL 2023*. [[Paper]](https://proceedings.mlr.press/v229/huang23b.html) [[Code]](https://github.com/huangwl18/VoxPoser) [[Project]](https://voxposer.github.io/)
- **Learning Affordance Grounding from Exocentric Images**. *CVPR 2022*. [[Paper]](https://openaccess.thecvf.com/content/CVPR2022/html/Luo_Learning_Affordance_Grounding_From_Exocentric_Images_CVPR_2022_paper.html)
- **3D AffordanceNet: A Benchmark for Visual Object Affordance Understanding**. *CVPR 2021*. [[Paper]](https://openaccess.thecvf.com/content/CVPR2021/html/Deng_3D_AffordanceNet_A_Benchmark_for_Visual_Object_Affordance_Understanding_CVPR_2021_paper.html)
- **Where2Act: From Pixels to Actions for Articulated 3D Objects**. *ICCV 2021*. [[Paper]](https://openaccess.thecvf.com/content/ICCV2021/html/Mo_Where2Act_From_Pixels_to_Actions_for_Articulated_3D_Objects_ICCV_2021_paper.html)
- **Dex-Net 2.0: Deep Learning to Plan Robust Grasps with Synthetic Point Clouds and Analytic Grasp Metrics**. *RSS 2017*. [[Paper]](https://doi.org/10.15607/RSS.2017.XIII.058)
- **Interactive Perception: Leveraging Action in Perception and Perception in Action**. *IEEE Transactions on Robotics, 2017*. [[Paper]](https://doi.org/10.1109/TRO.2017.2721939)
- **Sampling-based Algorithms for Optimal Motion Planning**. *The International Journal of Robotics Research, 2011*. [[Paper]](https://doi.org/10.1177/0278364911406761)
- **Anytime point-based approximations for large POMDPs**. *Journal of Artificial Intelligence Research, 2006*. [[Paper]](https://doi.org/10.1613/jair.2078)
- **The Ecological Approach to Visual Perception**. *1979*. [[Book]](https://doi.org/10.4324/9781315740218)

<a id="robot-systems"></a>

### Navigation and complete robot systems

- **AcrossDEX 1.0: From Human Motion Pretraining to Bimanual Dexterous Manipulation across Hand Embodiments**. *arXiv, 2026*. [[Paper]](https://arxiv.org/abs/2610.40210)
- **An Augmented Reality Brain-Robot Interface for Generalist Robot Arm Manipulation**. *IEEE 35th International Conference on Robot and Human Interactive Communication (RO-MAN), 2026*. [[Paper]](https://doi.org/10.1109/RO-MAN72286.2026.11714645)
- **Learning Cross-Coupled and Regime Dependent Dynamics for Aerial Manipulation**. *arXiv, 2026*. [[Paper]](https://arxiv.org/abs/2605.14805)
- **PlayPolicy: Dexterity from Supervised Play**. *arXiv, 2026*. [[Paper]](https://arxiv.org/abs/2610.22340)
- **SuperNav: An Agentic Navigation System for Any Task in Any Scene**. *arXiv, 2026*. [[Paper]](https://arxiv.org/abs/2610.12126)
- **Lifelong Autonomous Improvement of Navigation Foundation Models in the Wild**. *CoRL 2024*. [[Paper]](https://proceedings.mlr.press/v270/stachowicz25a.html) [[Code]](https://github.com/kylestach/lifelong-nav-rl) [[Project]](https://kylestach.github.io/lifelong-nav-rl/)
- **Continuously Improving Mobile Manipulation with Autonomous Real-World RL**. *CoRL 2024*. [[Paper]](https://proceedings.mlr.press/v270/mendonca25a.html) [[Project]](https://continual-mobile-manip.github.io/)
- **General-purpose Foundation Models for Increased Autonomy in Robot-Assisted Surgery**. *Nature Machine Intelligence, 2024*. [[Paper]](https://www.nature.com/articles/s42256-024-00917-4)
- **RoCo: Dialectic Multi-Robot Collaboration with Large Language Models**. *ICRA 2024*. [[Paper]](https://doi.org/10.1109/ICRA57147.2024.10610855)
- **LEAP Hand: Low-Cost, Efficient, and Anthropomorphic Hand for Robot Learning**. *RSS 2023*. [[Paper]](https://roboticsproceedings.org/rss19/p089.html)
- **LM-Nav: Robotic Navigation with Large Pre-Trained Models of Language, Vision, and Action**. *CoRL 2022*. [[Paper]](https://proceedings.mlr.press/v205/shah23b.html) [[Code]](https://github.com/blazejosinski/lm_nav) [[Project]](https://sites.google.com/view/lmnav)
- **NOIR: Neural Signal Operated Intelligent Robots for Everyday Activities**. *CoRL 2023*. [[Paper]](https://proceedings.mlr.press/v229/zhang23f.html)
- **Robot Operating System 2: Design, architecture, and uses in the wild**. *Science Robotics, 2022*. [[Paper]](https://doi.org/10.1126/scirobotics.abm6074)
- **Soft Robots Learn to Crawl: Jointly Optimizing Design and Control with Sim-to-Real Transfer**. *RSS 2022*. [[Paper]](https://www.roboticsproceedings.org/rss18/p062.html)
- **Migratable AI: Effect of Identity and Information Migration on Users' Perception of Conversational AI Agents**. *29th IEEE International Conference on Robot and Human Interactive Communication (RO-MAN), 2020*. [[Paper]](https://doi.org/10.1109/RO-MAN47096.2020.9223436)
- **Scalable Co-optimization of Morphology and Control in Embodied Machines**. *Journal of the Royal Society Interface, 2018*. [[Paper]](https://doi.org/10.1098/rsif.2017.0937)
- **Multi-Destination Beaming: Apparently Being in Three Places at Once through Robotic and Virtual Embodiment**. *Frontiers in Robotics and AI, 2016*. [[Paper]](https://doi.org/10.3389/frobt.2016.00065)
- **Humanlike Robot Hands Controlled by Brain Activity Arouse Illusion of Ownership in Operators**. *Scientific Reports, 2013*. [[Paper]](https://doi.org/10.1038/srep02396)
- **Reach and Grasp by People with Tetraplegia Using a Neurally Controlled Robotic Arm**. *Nature, 2012*. [[Paper]](https://doi.org/10.1038/nature11076)
- **RoboEarth: A World Wide Web for Robots**. *IEEE Robotics &amp; Automation Magazine, 2011*. [[Paper]](https://doi.org/10.1109/MRA.2011.941632)
- **Robots Meet IVAs: A Mind-Body Interface for Migrating Artificial Intelligent Agents**. *Intelligent Virtual Agents, 2011*. [[Paper]](https://doi.org/10.1007/978-3-642-23974-8_31)
- **Resilient Machines through Continuous Self-Modeling**. *Science, 2006*. [[Paper]](https://doi.org/10.1126/science.1133687)

<a id="memory"></a>

### Memory, context and skills

- **Can Vision-Language-Action Models Learn from Real-World Data Continually without Forgetting?**. *arXiv, 2026*. [[Paper]](https://arxiv.org/abs/2605.26820)
- **CLARE: Continual Learning for Vision-Language-Action Models via Autonomous Adapter Routing and Expansion**. *IEEE Robotics and Automation Letters, 2026*. [[Paper]](https://doi.org/10.1109/LRA.2026.3693992)
- **ECHO: Continuous Hierarchical Memory for Vision-Language-Action Models**. *arXiv, 2026*. [[Paper]](https://arxiv.org/abs/2605.10993)
- **HiMe: Hierarchical Embodied Memory for Long-Horizon Vision-Language-Action Control**. *ICML 2026*. [[Paper]](https://proceedings.mlr.press/v306/ji26k.html)
- **Learning What to Say to Your VLA: Mostly Harmless Vision Language Action Model Steering**. *CoRL 2026*. [[Paper]](https://openreview.net/forum?id=z47bcul4Zk)
- **Memory Anchors for Continual Robot Learning**. *CoRL 2026*. [[Paper]](https://openreview.net/forum?id=dSbtHPqFj9)
- **NestedVLA: Learning to Consolidate and Generate Skills for Vision-Language-Action Models**. *arXiv, 2026*. [[Paper]](https://arxiv.org/abs/2610.23271)
- **World In-Context Learning for Agentic Robot Manipulation**. *arXiv, 2026*. [[Paper]](https://arxiv.org/abs/2611.12885) [[Code]](https://github.com/ArcheOne-AI/RoboScript) [[Project]](https://archeone-ai.github.io/RoboScript/)
- **Robotic Ultra-Long-Horizon Manipulation Skills via Human-guided Lifelong Code Generation**. *IEEE Robotics and Automation Letters, 2026*. [[Paper]](https://arxiv.org/abs/2509.18597v3)
- **Self-Shot In-Context Learning for Robot-Use Agents**. *arXiv, 2026*. [[Paper]](https://arxiv.org/abs/2612.20074) [[Code]](https://github.com/ai-nuts/self-shot-code) [[Project]](https://ai-nuts.github.io/self-shot/)
- **SynthICL: Scalable In-context Imitation Learning with Synthetic Data**. *arXiv, 2026*. [[Paper]](https://arxiv.org/abs/2606.08154)
- **TARSphere: A Robot-Oriented Full-Stack Framework for Long-Horizon Embodied Agents in Evolving Physical and Social Environments**. *arXiv, 2026*. [[Paper]](https://arxiv.org/abs/2610.30043)
- **When Plans Change, Remember: Replanning-Guided Visual Memory for Vision-Language-Action Models**. *arXiv, 2026*. [[Paper]](https://arxiv.org/abs/2610.22556)
- **C-NAV: Towards Self-Evolving Continual Object Navigation in Open World**. *NeurIPS 2025*. [[Paper]](https://proceedings.neurips.cc/paper_files/paper/2025/hash/b78fef5ae6944767b9c1a5a2ae392cde-Abstract-Conference.html)
- **DynaMem: Online Dynamic Spatio-Semantic Memory for Open World Mobile Manipulation**. *ICRA 2025*. [[Paper]](https://doi.org/10.1109/ICRA55743.2025.11127619) [[Code (Stretch AI)]](https://github.com/hello-robot/stretch_ai) [[Project]](https://dynamem.github.io/)
- **Ella: Embodied Social Agents with Lifelong Memory**. *arXiv, 2025*. [[Paper]](https://arxiv.org/abs/2506.24019)
- **Instant Policy: In-Context Imitation Learning via Graph Diffusion**. *ICLR 2025*. [[Paper]](https://proceedings.iclr.cc/paper_files/paper/2025/hash/5692c7dbc4abcaa50f9ce609819212e5-Abstract-Conference.html)
- **OmniVIC: A Self-Improving Variable Impedance Controller with Vision-Language In-Context Learning for Safe Robotic Manipulation**. *arXiv, 2025*. [[Paper]](https://arxiv.org/abs/2510.17150)
- **ExpeL: LLM Agents Are Experiential Learners**. *AAAI 2024*. [[Paper]](https://doi.org/10.1609/aaai.v38i17.29936)
- **Voyager: An Open-Ended Embodied Agent with Large Language Models**. *TMLR, 2024*. [[Paper]](https://openreview.net/forum?id=ehfRiF0R3a) [[Code]](https://github.com/MineDojo/Voyager) [[Project]](https://voyager.minedojo.org/)
- **Reflexion: Language Agents with Verbal Reinforcement Learning**. *NeurIPS 2023*. [[Paper]](https://proceedings.neurips.cc/paper_files/paper/2023/hash/1b44b878bb782e6954cd888628510e90-Abstract-Conference.html) [[Code]](https://github.com/noahshinn024/reflexion)
- **Never Stop Learning: The Effectiveness of Fine-Tuning in Robotic Reinforcement Learning**. *CoRL 2020*. [[Paper]](https://proceedings.mlr.press/v155/julian21a.html)
- **Gradient Episodic Memory for Continual Learning**. *NeurIPS 2017*. [[Paper]](https://proceedings.neurips.cc/paper/2017/hash/f8369335ef00d235f51084b4cb4659f4-Abstract.html)
- **Overcoming Catastrophic Forgetting in Neural Networks**. *PNAS, 2017*. [[Paper]](https://doi.org/10.1073/pnas.1611835114)
- **Sim-to-Real Robot Learning from Pixels with Progressive Nets**. *CoRL 2017*. [[Paper]](https://proceedings.mlr.press/v78/rusu17a.html)
- **Catastrophic Interference in Connectionist Networks: The Sequential Learning Problem**. *Psychology of Learning and Motivation, 1989*. [[Paper]](https://doi.org/10.1016/S0079-7421%2808%2960536-8)

<a id="improvement"></a>

### Feedback and self-improvement

- **CoEvolve: Self-Evolving Code Policies from Skills to Strategies for Humanoid Robots**. *arXiv, 2026*. [[Paper]](https://arxiv.org/abs/2610.23288)
- **Darwin Gödel Machine: Open-Ended Evolution of Self-Improving Agents**. *ICLR 2026*. [[Paper]](https://openreview.net/forum?id=pUpzQZTvGY)
- **Embodied Turing Machines: Stateful Code for Robot Recursive Self-Improvement**. *arXiv, 2026*. [[Paper]](https://arxiv.org/abs/2610.12369)
- **EmbodiedEvo: Self-Evolving Coding Agent for Physical Intelligence**. *arXiv, 2026*. [[Paper]](https://arxiv.org/abs/2610.18867)
- **ENPIRE: Agentic Robot Policy Self-Improvement in the Real World**. *CoRL 2026 (accepted)*. [[Paper]](https://arxiv.org/abs/2606.19980) [[Code]](https://github.com/NVlabs/ENPIRE) [[Project]](https://research.nvidia.com/labs/gear/enpire/)
- **Find Something You Can't Do: Agentic Real-World Reinforcement Learning for Self-Improving VLA Models**. *arXiv, 2026*. [[Paper]](https://arxiv.org/abs/2609.32069)
- **GaP: A Graph-as-Policy Multi-Agent Self-Learning Harness for Variational Automation Tasks**. *CoRL 2026*. [[Paper]](https://openreview.net/forum?id=C96z0RnFh8)
- **Why Stop at Software? Recursive Self-Improvement Reaches Robot Hardware**. *arXiv, 2026*. [[Paper]](https://arxiv.org/abs/2611.39816)
- **InstAgent: A Recursively Self-Improving Agent Operating System for Heterogeneous Robot Collaboration**. *arXiv, 2026*. [[Paper]](https://arxiv.org/abs/2610.23098)
- **Learning While Deploying: Fleet-Scale Reinforcement Learning for Generalist Robot Policies**. *arXiv, 2026*. [[Paper]](https://arxiv.org/abs/2605.00416)
- **RACaP: Agentic Reasoning, Acting, and Coding as Policies for Evolvable Robot Learning**. *arXiv, 2026*. [[Paper]](https://arxiv.org/abs/2609.29394)
- **RL Token: Bootstrapping Online RL with Vision-Language-Action Models**. *CoRL 2026*. [[Paper]](https://openreview.net/forum?id=RYXo2ktK1M)
- **RoboAware: Learning to Coordinate Embodied Skills from Counterfactual Outcomes**. *arXiv, 2026*. [[Paper]](https://arxiv.org/abs/2610.11480)
- **Scaling Online Exploration for Robot Agents**. *arXiv, 2026*. [[Paper]](https://arxiv.org/abs/2610.22496)
- **Self-Evolving Embodied Agents via Skill-Harness Evolution**. *arXiv, 2026*. [[Paper]](https://arxiv.org/abs/2608.11350)
- **What Stops Recursive Self-Improvement in Robotics? Lessons from 123 Rounds of Agentic Skill Discovery**. *arXiv, 2026*. [[Paper]](https://arxiv.org/abs/2609.31760)
- **Zero2Skill: Bootstrapping Robot Skills through Autonomous Data Collection, Training, and Deployment**. *arXiv, 2026*. [[Paper]](https://arxiv.org/abs/2607.14047)
- **Zetta: An Efficient Closed-Loop Embodied Harness for Self-Evolving Physical Intelligence**. *arXiv, 2026*. [[Paper]](https://arxiv.org/abs/2608.16590)
- **π&#42;0.6: A VLA That Learns from Experience**. *RSS 2026*. [[Paper]](https://roboticsproceedings.org/rss22/p087.html)
- **AlphaEvolve: A Coding Agent for Scientific and Algorithmic Discovery**. *arXiv, 2025*. [[Paper]](https://arxiv.org/abs/2506.13131)
- **Autonomous Improvement of Instruction Following Skills via Foundation Models**. *CoRL 2025*. [[Paper]](https://proceedings.mlr.press/v270/zhou25b.html)
- **Precise and dexterous robotic manipulation via human-in-the-loop reinforcement learning**. *Science Robotics, 2025*. [[Paper]](https://doi.org/10.1126/scirobotics.ads5033) [[Code]](https://github.com/rail-berkeley/hil-serl) [[Project]](https://hil-serl.github.io/)
- **VLA-RFT: Vision-Language-Action Reinforcement Fine-tuning with Verified Rewards in World Simulators**. *arXiv, 2025*. [[Paper]](https://arxiv.org/abs/2510.00406)
- **Eureka: Human-Level Reward Design via Coding Large Language Models**. *ICLR 2024*. [[Paper]](https://proceedings.iclr.cc/paper_files/paper/2024/hash/70c26937fbf3d4600b69a129031b66ec-Abstract-Conference.html) [[Code]](https://github.com/eureka-research/Eureka) [[Project]](https://eureka-research.github.io/) [[Model (pen policy)]](https://github.com/eureka-research/Eureka/blob/main/isaacgymenvs/isaacgymenvs/checkpoints/EurekaPenSpinning.pth)
- **Promptbreeder: Self-Referential Self-Improvement via Prompt Evolution**. *ICML 2024*. [[Paper]](https://proceedings.mlr.press/v235/fernando24a.html)
- **Self-Rewarding Language Models**. *ICML 2024*. [[Paper]](https://proceedings.mlr.press/v235/yuan24d.html)
- **Self-Taught Optimizer (STOP): Recursively Self-Improving Code Generation**. *Conference on Language Modeling, 2024*. [[Paper]](https://proceedings.colm.cc/paper_files/paper/2024/hash/52eb24c316c78cc144dfa54f1f4bb4ec-Abstract-Conference.html)
- **RoboCat: A Self-Improving Generalist Agent for Robotic Manipulation**. *TMLR, 2023*. [[Paper]](https://openreview.net/forum?id=vsCpILiWHu)
- **Self-Improving Robots: End-to-End Autonomous Visuomotor Reinforcement Learning**. *CoRL 2023*. [[Paper]](https://proceedings.mlr.press/v229/sharma23b.html)
- **Teacher Algorithms for Curriculum Learning of Deep RL in Continuously Parameterized Environments**. *CoRL 2020*. [[Paper]](https://proceedings.mlr.press/v100/portelas20a.html)
- **POET: Open-Ended Coevolution of Environments and Their Optimized Solutions**. *Proceedings of the Genetic and Evolutionary Computation Conference, 2019*. [[Paper]](https://doi.org/10.1145/3321707.3321799)
- **Residual Reinforcement Learning for Robot Control**. *ICRA 2019*. [[Paper]](https://doi.org/10.1109/ICRA.2019.8794127)
- **Learning by Playing—Solving Sparse Reward Tasks from Scratch**. *ICML 2018*. [[Paper]](https://proceedings.mlr.press/v80/riedmiller18a.html)
- **Hindsight Experience Replay**. *NeurIPS 2017*. [[Paper]](https://proceedings.neurips.cc/paper/2017/hash/453fadbd8a1a3af50a9df4df899537b5-Abstract.html)
- **Model-Agnostic Meta-Learning for Fast Adaptation of Deep Networks**. *ICML 2017*. [[Paper]](https://proceedings.mlr.press/v70/finn17a.html)
- **Learning to learn by gradient descent by gradient descent**. *NeurIPS 2016*. [[Paper]](https://proceedings.neurips.cc/paper/2016/hash/fb87582825f9d28a3d42f5a5e5d9b233-Abstract.html)
- **Gödel Machines: Self-Referential Universal Problem Solvers Making Provably Optimal Self-Improvements**. *arXiv, 2006*. [[Paper]](https://arxiv.org/abs/cs/0309048)

<a id="interaction"></a>

### Multimodal interaction and dexterity

- **FACT: A Multimodal Force-Action-Track Foundation Model for Human-to-Robot Dexterity**. *arXiv, 2026*. [[Paper]](https://arxiv.org/abs/2610.19155) [[Project]](https://fact-1-0.github.io/) [[Data]](https://huggingface.co/datasets/zhicao/EgoForce)
- **Learning Physical Interaction: A Survey of Tactile- and Force-aware Robot Learning**. *arXiv, 2026*. [[Paper]](https://arxiv.org/abs/2608.07558)
- **Qwen3.5-Omni Technical Report**. *arXiv, 2026*. [[Paper]](https://arxiv.org/abs/2604.15804)
- **RadarTwin: Scene-Specific mmWave Radar Simulation and Learning for Mobile Indoor Perception**. *arXiv, 2026*. [[Paper]](https://arxiv.org/abs/2606.28396)
- **SniffySquad: Patchiness-Aware Gas Source Localization with Multi-Robot Collaboration**. *ACM Transactions on Sensor Networks, 2026*. [[Paper]](https://doi.org/10.1145/3786599)
- **Tactile-based Multimodal Fusion in Embodied Intelligence: A Survey of Vision, Language, and Contact-Driven Paradigms**. *arXiv, 2026*. [[Paper]](https://arxiv.org/abs/2605.17336)
- **TouchBridge: Tactile-Conditioned Human-to-Robot Transfer for Dexterous Manipulation**. *arXiv, 2026*. [[Paper]](https://arxiv.org/abs/2610.40349)
- **Machine Olfaction and Embedded AI Are Shaping the New Global Sensing Industry**. *arXiv, 2025*. [[Paper]](https://arxiv.org/abs/2510.19660)
- **Qwen3-Omni Technical Report**. *arXiv, 2025*. [[Paper]](https://arxiv.org/abs/2509.17765)
- **Demonstration of Real-Time Event Camera to Collaborative Robot Communication**. *Advances in Italian Mechanism Science, 2024*. [[Paper]](https://link.springer.com/chapter/10.1007/978-3-031-64553-2_41)
- **Mini-Omni: Language Models Can Hear, Talk While Thinking in Streaming**. *arXiv, 2024*. [[Paper]](https://arxiv.org/abs/2408.16725)
- **Moshi: A Speech-Text Foundation Model for Real-Time Dialogue**. *arXiv, 2024*. [[Paper]](https://arxiv.org/abs/2410.00037)
- **VITA: Towards Open-Source Interactive Omni Multimodal LLM**. *arXiv, 2024*. [[Paper]](https://arxiv.org/abs/2408.05211) [[Code]](https://github.com/VITA-MLLM/VITA) [[Project]](https://vita-home.github.io/) [[Model]](https://huggingface.co/VITA-MLLM/VITA)
- **AVA Active Speaker: An Audio-Visual Dataset for Active Speaker Detection**. *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP), 2020*. [[Paper]](https://doi.org/10.1109/ICASSP40776.2020.9053900)
- **Learning Dexterous In-Hand Manipulation**. *The International Journal of Robotics Research, 2020*. [[Paper]](https://doi.org/10.1177/0278364919887447)
- **Interactively Picking Real-World Objects with Unconstrained Spoken Language Instructions**. *ICRA 2018*. [[Paper]](https://doi.org/10.1109/ICRA.2018.8460699)
- **More Than a Feeling: Learning to Grasp and Regrasp Using Vision and Touch**. *IEEE Robotics and Automation Letters, 2018*. [[Paper]](https://doi.org/10.1109/LRA.2018.2852779)
- **Improved GelSight Tactile Sensor for Measuring Geometry and Slip**. *IROS 2017*. [[Paper]](https://doi.org/10.1109/IROS.2017.8202149)
- **Cognitive Principles in Robust Multimodal Interpretation**. *Journal of Artificial Intelligence Research, 2006*. [[Paper]](https://doi.org/10.1613/jair.1936)

<a id="evaluation"></a>

### Evaluation and benchmarks

- **Active Real-World Factor-Based Evaluation for Generalist Robot Policies**. *arXiv, 2026*. [[Paper]](https://arxiv.org/abs/2607.14439)
- **An Unexpected Robot Policy: Early Evaluations of GPT-6 Astra on RoboDojo and Beyond**. *arXiv, 2026*. [[Paper]](https://arxiv.org/abs/2609.24170)
- **Are Frontier VLM Agents Ready to Be Robot Generalists? An Empirical Study with the Embodied Agent Arena**. *arXiv, 2026*. [[Paper]](https://arxiv.org/abs/2610.00854)
- **Can a Frontier VLM Serve as a Robot Policy for Memory-Dependent Manipulation Tasks?**. *arXiv, 2026*. [[Paper]](https://arxiv.org/abs/2610.17350)
- **Embodied First Exam**. *arXiv, 2026*. [[Paper]](https://arxiv.org/abs/2611.12177) [[Code]](https://github.com/mll-lab-nu/embodied-first-exam) [[Project]](https://www.embodied-first-exam.ai/) [[Data]](https://huggingface.co/datasets/MLL-Lab/embodied-exam-runs)
- **EmbodiedMemory-Bench: Benchmarking Embodied Memory for Long-Horizon Embodied Tasks**. *arXiv, 2026*. [[Paper]](https://arxiv.org/abs/2609.28236)
- **Has GPT-6-Astra Achieved Embodied Intelligence?**. *arXiv, 2026*. [[Paper]](https://arxiv.org/abs/2610.22471)
- **How Fast Can I Run My VLA? Demystifying VLA Inference Performance with VLA-Perf**. *arXiv, 2026*. [[Paper]](https://arxiv.org/abs/2602.18397)
- **No Free Checker: A Survey of Verifiers for Robot Policies**. *arXiv, 2026*. [[Paper]](https://arxiv.org/abs/2609.09250)
- **RoboColosseum: Evaluating Physical Intelligence at Scale In-The-Wild**. *arXiv, 2026*. [[Paper]](https://arxiv.org/abs/2611.02497) [[Code]](https://github.com/RoboColosseum/robocolosseum-client) [[Project]](https://robocolosseum.ai/) [[Data]](https://huggingface.co/collections/RoboColosseum/robocolosseum-datasets) [[Model]](https://huggingface.co/collections/RoboColosseum/robocolosseum-models)
- **RoboMemArena: A Comprehensive and Challenging Robotic Memory Benchmark**. *arXiv, 2026*. [[Paper]](https://arxiv.org/abs/2605.10921)
- **RoboScope Kit: Unified Interfaces for Fast and Scalable Embodied-AI Evaluation**. *arXiv, 2026*. [[Paper]](https://arxiv.org/abs/2611.03850) [[Code]](https://github.com/MINT-SJTU/RoboScope-Kit) [[Project]](https://roboscope.pages.dev/)
- **Robot Daily Exam: Benchmarking Self-Improving Robot-Use Agents in Daily Work**. *arXiv, 2026*. [[Paper]](https://arxiv.org/abs/2612.15352) [[Code]](https://github.com/tapeo-ai/robot-daily-exam) [[Project]](https://www.robot-daily-exam.com/) [[Data]](https://huggingface.co/datasets/robot-daily-exam/robot-daily-exam)
- **vla-eval: A Unified Evaluation Harness for Vision-Language-Action Models**. *arXiv, 2026*. [[Paper]](https://arxiv.org/abs/2603.13966) [[Code]](https://github.com/allenai/vla-evaluation-harness) [[Project]](https://allenai.github.io/vla-evaluation-harness/)
- **Where is Physical RSI Capability from? An Observational Scaling Law of LLM-as-policy**. *arXiv, 2026*. [[Paper]](https://arxiv.org/abs/2610.26848)
- **WorldLines: Benchmarking and Modeling Long-Horizon Stateful Embodied Agents**. *EMNLP 2026*. [[Paper]](https://doi.org/10.18653/2026.emnlp-main.1023)
- **AutoEval: Autonomous Evaluation of Generalist Robot Manipulation Policies in the Real World**. *CoRL 2025*. [[Paper]](https://proceedings.mlr.press/v305/zhou25a.html)
- **RoboArena: Distributed Real-World Evaluation of Generalist Robot Policies**. *CoRL 2025*. [[Paper]](https://proceedings.mlr.press/v305/atreya25a.html)
- **Robot Learning as an Empirical Science: Best Practices for Policy Evaluation**. *arXiv, 2024*. [[Paper]](https://arxiv.org/abs/2409.09491)
- **LIBERO: Benchmarking Knowledge Transfer for Lifelong Robot Learning**. *NeurIPS 2023*. [[Paper]](https://proceedings.neurips.cc/paper_files/paper/2023/hash/8c3c666820ea055a77726d66fc7d447f-Abstract-Datasets_and_Benchmarks.html) [[Code]](https://github.com/Lifelong-Robot-Learning/LIBERO) [[Project]](https://libero-project.github.io/) [[Data]](https://huggingface.co/datasets/yifengzhu-hf/LIBERO-datasets)
- **Deep Reinforcement Learning at the Edge of the Statistical Precipice**. *NeurIPS 2021*. [[Paper]](https://arxiv.org/abs/2108.13264)
- **Deep Reinforcement Learning That Matters**. *AAAI 2018*. [[Paper]](https://doi.org/10.1609/aaai.v32i1.11694)
- **The Robotarium: A Remotely Accessible Swarm Robotics Research Testbed**. *ICRA 2017*. [[Paper]](https://doi.org/10.1109/ICRA.2017.7989200)
- **Generalization in Adaptive Data Analysis and Holdout Reuse**. *NeurIPS 2015*. [[Paper]](https://proceedings.neurips.cc/paper_files/paper/2015/hash/bad5f33780c42f2588878a9d07405083-Abstract.html)

<a id="safety"></a>

### Safe learning and deployment

- **AsyncShield: A Plug-and-Play Edge Adapter for Asynchronous Cloud-Based VLA Navigation**. *arXiv, 2026*. [[Paper]](https://arxiv.org/abs/2604.24086)
- **Safe Embodied AI for Long-horizon Tasks: A Cross-layer Analysis of Robotic Manipulation**. *arXiv, 2026*. [[Paper]](https://arxiv.org/abs/2606.05660)
- **Towards Trustworthy Embodied Intelligence: A Systems Framework and Graded Trustworthiness Levels**. *arXiv, 2026*. [[Paper]](https://arxiv.org/abs/2607.26121)
- **Jailbreaking LLM-Controlled Robots**. *ICRA 2025*. [[Paper]](https://doi.org/10.1109/ICRA55743.2025.11128119)
- **Mechanistic Interpretability for Steering Vision-Language-Action Models**. *CoRL 2025*. [[Paper]](https://proceedings.mlr.press/v305/haon25a.html)
- **SAFE: Multitask Failure Detection for Vision-Language-Action Models**. *NeurIPS 2025*. [[Paper]](https://doi.org/10.52202/085713-1337)
- **SafeVLA: Towards Safety Alignment of Vision-Language-Action Model via Constrained Learning**. *NeurIPS 2025*. [[Paper]](https://doi.org/10.52202/085713-5128)
- **A General Safety Framework for Learning-Based Control in Uncertain Robotic Systems**. *IEEE Transactions on Automatic Control, 2019*. [[Paper]](https://doi.org/10.1109/TAC.2018.2876389)
- **Safe Policy Improvement with Baseline Bootstrapping**. *ICML 2019*. [[Paper]](https://proceedings.mlr.press/v97/laroche19a.html) [[Code]](https://github.com/RomainLaroche/SPIBB)
- **Control Barrier Function Based Quadratic Programs for Safety Critical Systems**. *IEEE Transactions on Automatic Control, 2017*. [[Paper]](https://doi.org/10.1109/TAC.2016.2638961)
- **Medical Robotics—Regulatory, Ethical, and Legal Considerations for Increasing Levels of Autonomy**. *Science Robotics, 2017*. [[Paper]](https://doi.org/10.1126/scirobotics.aam8638)
- **The Off-Switch Game**. *IJCAI 2017*. [[Paper]](https://www.ijcai.org/proceedings/2017/32)
- **Safe Controller Optimization for Quadrotors with Gaussian Processes**. *ICRA 2016*. [[Paper]](https://doi.org/10.1109/ICRA.2016.7487170)
- **Safely Interruptible Agents**. *Proceedings of the Thirty-Second Conference on Uncertainty in Artificial Intelligence, 2016*. [[Paper]](https://www.auai.org/uai2016/proceedings/papers/68.pdf)

<a id="related-surveys"></a>

### Related surveys and perspectives

- **A Survey of Self-Evolving Agents: What, When, How, and Where to Evolve on the Path to Artificial Super Intelligence**. *TMLR, 2026*. [[Paper]](https://openreview.net/forum?id=CTr3bovS5F)
- **Embodied Foundation Models at the Edge: A Survey of Deployment Constraints and Mitigation Strategies**. *arXiv, 2026*. [[Paper]](https://arxiv.org/abs/2603.16952)
- **Envisioning Agentic Robotics: A New Era of Robotic Systems**. *arXiv, 2026*. [[Paper]](https://arxiv.org/abs/2611.18359)
- **Physical AI: Concepts, Techniques, and Challenges**. *arXiv, 2026*. [[Paper]](https://arxiv.org/abs/2610.27045)
- **Seeing, Maintaining, and Learning: The Evolution of Multimodal Agent Memory**. *arXiv, 2026*. [[Paper]](https://arxiv.org/abs/2610.19366)
- **Self-Improving Embodied Agents: Making the Leap from Virtual to Real Worlds**. *arXiv, 2026*. [[Paper]](https://arxiv.org/abs/2611.39809)
- **Toward Recursive Self-Improvement in Physical AI**. *arXiv, 2026*. [[Paper]](https://arxiv.org/abs/2610.29677)
- **Towards Agentic Embodied Intelligence**. *arXiv, 2026*. [[Paper]](https://arxiv.org/abs/2611.40518)
- **Towards Agentic Robots: Model, Data, Environment, and Harness**. *arXiv, 2026*. [[Paper]](https://arxiv.org/abs/2610.20442)
- **Understanding AI from the Inside: The State of Mechanistic Interpretability for AI Safety**. *arXiv, 2026*. [[Paper]](https://arxiv.org/abs/2611.08438)
- **Who Improves the Robot? Toward Physical Recursive Self-Improvement**. *arXiv, 2026*. [[Paper]](https://arxiv.org/abs/2610.18842)
- **A Survey: Learning Embodied Intelligence from Physical Simulators and World Models**. *arXiv, 2025*. [[Paper]](https://arxiv.org/abs/2507.00917)
- **Toward Embodied AGI: A Review of Embodied AI and the Road Ahead**. *arXiv, 2025*. [[Paper]](https://arxiv.org/abs/2505.14235)

## Contributing

Missing a paper or an official implementation? [Open an issue](https://github.com/Roban-AI/levels-of-embodied-intelligence/issues/new?template=new_resource.yml) or send a pull request. Please read the original work and include its primary source and official links; see [CONTRIBUTING.md](CONTRIBUTING.md).

<a id="citation"></a>

## Citation

If our paper, taxonomy, or companion resources help your research, please cite **Levels of Embodied Intelligence: A Vision and Roadmap toward Self-Evolving Robots** ([arXiv:2612.05701](https://arxiv.org/abs/2612.05701)):

```bibtex
@misc{huang2026levelsembodiedintelligencevision,
  title         = {Levels of Embodied Intelligence: A Vision and Roadmap toward Self-Evolving Robots},
  author        = {Shiyu Huang and Junjie He and Lianrui Fan and Qize Yu and Zetian Song and Wenxuan Song and Ieng Hou U and Peiyan Li and Yifan Xie and Jinkun Liu and Wen-Tse Chen and Ji Xie and Yue Chen and Yuran Wang and Kaixuan Wang and Hongming Chen and Jiadi You and Yiming Qin and Bowen Ping and Qiao Sun and Weijie Wang and Wenbo Zhang and Feng Chen and Akide Liu and Biao Wu and Haoxiao Wang and Chenyangguang Zhang and Feng Tian and Huichi Zhou and Yuxuan Huang and Lihui Niu and Jiangyou Zhu and Junjia Xu and Shuai Chen and Hanwu Liu and Jiaqi Zhang and Zeyu Zhang and Chang Liu and Zexi Li and Yifei Sun and Zizhe Xu and Jie Hu and Donny Y. Chen and Jiawang Bian and Chenjia Bai and Mengdi Xu and Yan Huang and Bin Fang and Yao Mu and Zhongyu Li and Xinhu Zheng and Haoang Li and Hongsheng Li and Jeff Schneider and Wenbo Ding and Ping Luo and Baoqiu Cui},
  year          = {2026},
  eprint        = {2612.05701},
  archivePrefix = {arXiv},
  primaryClass  = {cs.RO},
  url           = {https://arxiv.org/abs/2612.05701}
}
```

Also available as [citation.bib](citation.bib) and [CITATION.cff](CITATION.cff).

## License

Original code and documentation: [MIT](LICENSE). Paper, artwork and linked resources: [NOTICE](NOTICE).
