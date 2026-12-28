<!-- AUTO-GENERATED from data/models.yaml and data/libraries.yaml by scripts/build.py — do not edit by hand. -->
<!-- To change the text around the list, edit templates/README.md.tmpl. -->

# Awesome Hand Model [![Awesome](https://awesome.re/badge.svg)](https://awesome.re)

A curated list of **3D hand models**: parametric meshes, anatomical (bone / muscle) models, texture and appearance models, and neural / implicit hand representations — including arm, body and face models that can be used together with them.

**Searchable version (filter by category, part, component, year, venue, tag): https://ryhara.github.io/awesome-hand-model/**

21 models · [Parametric mesh models](#parametric-mesh-models) (16) · [Neural mesh models](#neural-mesh-models) (2) · [Neural implicit models](#neural-implicit-models) (3) · [Libraries](#libraries) (4)

## Models

### Parametric mesh models

- **VEPHand** · `arXiv 2026` · VEPHand: View-Efficient Photometric Hand Performance Capture at Scale  
  Zhengyang Shen, Kai-Hung Chang, Erroll Wood, Deying Kong, Bo Peng, Timo Bolkart, Jinlong Yang, Bowen Zhao, Danhang Tang, Sasa Petrovic, Emre Aksan, Jérémy Riviere, Vassilis Choutas, Delio Vicini, Jay Busch, Shichen Liu, Zhe Cao, Hugh Liu, JingJing Shen, Jonathan Taylor, Mingsong Dou  
  [[Project]](https://vephand.github.io/) [[arXiv]](https://arxiv.org/abs/2606.15966) · Parts: `hand` `arm` · Components: `joint` `mesh`

- **FARM (EgoForce)** · `SIGGRAPH 2026` · EgoForce: Forearm-Guided Camera-Space 3D Hand Pose from a Monocular Egocentric Camera  
  Christen Millerdurai, Shaoxiang Wang, Yaxu Xie, Vladislav Golyanik, Didier Stricker, Alain Pagani  
  [[DOI]](https://doi.org/10.1145/3799902.3811047) [[Project]](https://dfki-av.github.io/EgoForce) [[arXiv]](https://arxiv.org/abs/2605.12498) [[Code]](https://github.com/dfki-av/EgoForce) · Parts: `arm` · Components: `joint` `mesh`

- **SOMA-X / SOMA-Hand** · `arXiv 2026` · SOMA: Unifying Parametric Human Body Models  
  Jun Saito, Jiefeng Li, Michael de Ruyter, Miguel Guerrero, Edy Lim, Ehsan Hassani, Roger Blanco Ribera, Hyejin Moon, Magdalena Dadela, Marco Di Lucca, Qiao Wang, Xueting Li, Jan Kautz, Simon Yuen, Umar Iqbal  
  [[Project]](https://nvlabs.github.io/SOMA-X/stable/) [[arXiv]](https://arxiv.org/abs/2603.16858) [[Code]](https://github.com/NVlabs/SOMA-X) · Parts: `hand` `arm` `body` · Components: `joint` `mesh`

- **Anny** · `ECCV 2026` · Human Mesh Modeling for Anny Body  
  Romain Brégier, Guénolé Fiche, Laura Bravo-Sánchez, Thomas Lucas, Matthieu Armando, Philippe Weinzaepfel, Grégory Rogez, Fabien Baradel  
  [[DOI]](https://doi.org/10.1007/978-3-032-37314-4_10) [[Project]](http://anny-demo.europe.naverlabs.com/) [[arXiv]](https://arxiv.org/abs/2511.03589) [[Code]](https://github.com/naver/anny) · Parts: `hand` `arm` `body` `face` · Components: `joint` `mesh`

- **GNM Body** · `arXiv 2026` · GNM Head: A Generative aNthropometric Model of the human head  
  Stylianos Ploumpis, Jan Bednarik, Gaspard Zoss, Ruslan Guseinov, Luca Prasso, Prashanth Chandran, Oliver Boyne, Vasileios Choutas, Timo Bolkart, Daoye Wang, Menglei Chai, Di Qiu, Sebastian Winberg, Gilles Rainer, Lewis Bridgeman, Leonhard Helminger, Edo Collins, Delio Vicini, Jérémy Riviere, Yannick Boetzel, Alexander Koumis, Stylianos Moschoglou, Jay Busch, Cynthia Herrera, Jacob Still, Scott Ysebert, Peter Lincoln, Sergio Orts Escolano, Christoph Rhemann, Erroll Wood, Thabo Beeler, Stefanos Zafeiriou  
  [[Project]](https://google.github.io/GNM/body/index.html) [[arXiv]](https://arxiv.org/abs/2607.23687) [[Code]](https://github.com/google/GNM) · Parts: `hand` `arm` `body` `face` · Components: `joint` `mesh`

- **MHR** · `arXiv 2025` · MHR: Momentum Human Rig  
  Aaron Ferguson, Ahmed A. A. Osman, Berta Bescos, Carsten Stoll, Chris Twigg, Christoph Lassner, David Otte, Eric Vignola, Fabian Prada, Federica Bogo, Igor Santesteban, Javier Romero, Jenna Zarate, Jeongseok Lee, Jinhyung Park, Jinlong Yang, John Doublestein, Kishore Venkateshan, Kris Kitani, Ladislav Kavan, Marco Dal Farra, Matthew Hu, Matthew Cioffi, Michael Fabris, Michael Ranieri, Mohammad Modarres, Petr Kadlecek, Rawal Khirodkar, Rinat Abdrashitov, Romain Prévost, Roman Rajbhandari, Ronald Mallet, Russell Pearsall, Sandy Kao, Sanjeev Kumar, Scott Parrish, Shoou-I Yu, Shunsuke Saito, Takaaki Shiratori, Te-Li Wang, Tony Tung, Yichen Xu, Yuan Dong, Yuhua Chen, Yuanlu Xu, Yuting Ye, Zhongshi Jiang  
  [[Project]](https://facebookresearch.github.io/MHR) [[arXiv]](https://arxiv.org/abs/2511.15586) [[Code]](https://github.com/facebookresearch/MHR) · Parts: `hand` `arm` `body` `face` · Components: `joint` `mesh`

- **Handy** · `CVPR 2023` · Handy: Towards a High Fidelity 3D Hand Shape and Appearance Model  
  Rolandos Alexandros Potamias, Stylianos Ploumpis, Stylianos Moschoglou, Vasileios Triantafyllou, Stefanos Zafeiriou  
  [[DOI]](https://doi.org/10.1109/CVPR52729.2023.00453) [[Project]](https://rolpotamias.github.io/Handy) [[Code]](https://github.com/rolpotamias/handy) · Parts: `hand` · Components: `joint` `mesh` `texture`

- **DART** · `NeurIPS D&B 2022` · DART: Articulated Hand Model with Diverse Accessories and Rich Textures  
  Daiheng Gao, Yuliang Xiu, Kailin Li, Lixin Yang, Feng Wang, Peng Zhang, Bang Zhang, Cewu Lu, Ping Tan  
  [[DOI]](https://doi.org/10.52202/068431-2685) [[Project]](https://dart2022.github.io/) [[arXiv]](https://arxiv.org/abs/2210.07650) [[Code]](https://github.com/DART2022/DART) · Parts: `hand` · Components: `joint` `mesh` `texture`

- **NIMBLE** · `SIGGRAPH 2022` · NIMBLE: A Non-rigid Hand Model with Bones and Muscles  
  Yuwei Li, Longwen Zhang, Zesong Qiu, Yingwenqi Jiang, Nianyi Li, Yuexin Ma, Yuyao Zhang, Lan Xu, Jingyi Yu  
  [[DOI]](https://doi.org/10.1145/3528223.3530079) [[Project]](https://liyuwei.cc/proj/nimble) [[arXiv]](https://arxiv.org/abs/2202.04533) [[Code]](https://github.com/reyuwei/NIMBLE_model) · Parts: `hand` · Components: `joint` `mesh` `bone` `muscle` `texture`

- **UmeTrack** · `SIGGRAPH Asia 2022` · UmeTrack: Unified multi-view end-to-end hand tracking for VR  
  Shangchen Han, Po-Chen Wu, Yubo Zhang, Beibei Liu, Linguang Zhang, Zheng Wang, Weiguang Si, Peizhao Zhang, Yujun Cai, Tomas Hodan, Randi Cabezas, Luan Tran, Muzaffer Akbay, Tsz-Ho Yu, Cem Keskin, Robert Wang  
  [[DOI]](https://doi.org/10.1145/3550469.3555378) [[arXiv]](https://arxiv.org/abs/2211.00099) [[Code]](https://github.com/facebookresearch/UmeTrack) · Parts: `hand` · Components: `joint` `mesh`

- **PIANO** · `IJCAI 2021` · PIANO: A Parametric Hand Bone Model from Magnetic Resonance Imaging  
  Yuwei Li, Minye Wu, Yuyao Zhang, Lan Xu, Jingyi Yu  
  [[DOI]](https://doi.org/10.24963/ijcai.2021/113) [[Project]](https://liyuwei.cc/proj/piano) [[Code]](https://github.com/reyuwei/PIANO_model) · Parts: `hand` · Components: `joint` `bone`

- **HTML** · `ECCV 2020` · HTML: A Parametric Hand Texture Model for 3D Hand Reconstruction and Personalization  
  Neng Qian, Jiayi Wang, Franziska Mueller, Florian Bernard, Vladislav Golyanik, Christian Theobalt  
  [[DOI]](https://doi.org/10.1007/978-3-030-58621-8_4) [[Project]](https://handtracker.mpi-inf.mpg.de/projects/HandTextureModel/) [[Code]](https://gvv-assets.mpi-inf.mpg.de/HandTextureModel/) · Parts: `hand` · Components: `texture`

- **GHUM & GHUML** · `CVPR 2020` · GHUM & GHUML: Generative 3D Human Shape and Articulated Pose Models  
  Hongyi Xu, Eduard Gabriel Bazavan, Andrei Zanfir, William T. Freeman, Rahul Sukthankar, Cristian Sminchisescu  
  [[DOI]](https://doi.org/10.1109/CVPR42600.2020.00622) [[Code]](https://github.com/google-research/google-research/tree/master/ghum) · Parts: `hand` `arm` `body` `face` · Components: `joint` `mesh`

- **SMPL-X** · `CVPR 2019` · Expressive Body Capture: 3D Hands, Face, and Body from a Single Image  
  Georgios Pavlakos, Vasileios Choutas, Nima Ghorbani, Timo Bolkart, Ahmed A. A. Osman, Dimitrios Tzionas, Michael J. Black  
  [[DOI]](https://doi.org/10.1109/CVPR.2019.01123) [[Project]](https://smpl-x.is.tue.mpg.de/) [[arXiv]](https://arxiv.org/abs/1904.05866) [[Code]](https://github.com/vchoutas/smplx) · Parts: `hand` `arm` `body` `face` · Components: `joint` `mesh`

- **MANO** · `SIGGRAPH Asia 2017` · Embodied Hands: Modeling and Capturing Hands and Bodies Together  
  Javier Romero, Dimitrios Tzionas, Michael J. Black  
  [[DOI]](https://doi.org/10.1145/3130800.3130883) [[Project]](https://mano.is.tue.mpg.de/) [[arXiv]](https://arxiv.org/abs/2201.02610) [[Code]](https://github.com/vchoutas/smplx) · Parts: `hand` · Components: `joint` `mesh`

- **SMPL+H** · `SIGGRAPH Asia 2017` · Embodied Hands: Modeling and Capturing Hands and Bodies Together  
  Javier Romero, Dimitrios Tzionas, Michael J. Black  
  [[DOI]](https://doi.org/10.1145/3130800.3130883) [[Project]](https://mano.is.tue.mpg.de/) [[arXiv]](https://arxiv.org/abs/2201.02610) [[Code]](https://github.com/vchoutas/smplx) · Parts: `hand` `arm` `body` · Components: `joint` `mesh`

### Neural mesh models

- **UHM** · `CVPR 2024` · Authentic Hand Avatar from a Phone Scan via Universal Hand Model  
  Gyeongsik Moon, Weipeng Xu, Rohan Joshi, Chenglei Wu, Takaaki Shiratori  
  [[DOI]](https://doi.org/10.1109/CVPR52733.2024.00198) [[arXiv]](https://arxiv.org/abs/2405.07933) [[Code]](https://github.com/facebookresearch/UHM) · Parts: `hand` `arm` · Components: `joint` `mesh` `texture`

- **DeepHandMesh** · `ECCV 2020` · DeepHandMesh: A Weakly-Supervised Deep Encoder-Decoder Framework for High-Fidelity Hand Mesh Modeling  
  Gyeongsik Moon, Takaaki Shiratori, Kyoung Mu Lee  
  [[DOI]](https://doi.org/10.1007/978-3-030-58536-5_26) [[Project]](https://mks0601.github.io/DeepHandMesh/) [[arXiv]](https://arxiv.org/abs/2008.08213) [[Code]](https://github.com/facebookresearch/DeepHandMesh) · Parts: `hand` · Components: `joint` `mesh`

### Neural implicit models

- **PHRIT** · `ICCV 2023` · PHRIT: Parametric Hand Representation with Implicit Template  
  Zhisheng Huang, Yujin Chen, Di Kang, Jinlu Zhang, Zhigang Tu  
  [[DOI]](https://doi.org/10.1109/ICCV51070.2023.01375) [[arXiv]](https://arxiv.org/abs/2309.14916) · Parts: `hand` · Components: `joint` `mesh`

- **LISA** · `CVPR 2022` · LISA: Learning Implicit Shape and Appearance of Hands  
  Enric Corona, Tomas Hodan, Minh Vo, Francesc Moreno-Noguer, Chris Sweeney, Richard Newcombe, Lingni Ma  
  [[DOI]](https://doi.org/10.1109/CVPR52688.2022.01988) [[Project]](https://enriccorona.github.io/lisa/) [[arXiv]](https://arxiv.org/abs/2204.01695) · Parts: `hand` · Components: `joint` `mesh` `texture`

- **HALO** · `3DV 2021` · A Skeleton-Driven Neural Occupancy Representation for Articulated Hands  
  Korrawe Karunratanakul, Adrian Spurr, Zicong Fan, Otmar Hilliges, Siyu Tang  
  [[DOI]](https://doi.org/10.1109/3DV53792.2021.00012) [[Project]](https://korrawe.github.io/HALO/HALO.html) [[arXiv]](https://arxiv.org/abs/2109.11399) [[Code]](https://github.com/korrawe/halo) · Parts: `hand` · Components: `joint` `mesh`

## Libraries

Software for working with the models above: loaders, differentiable layers, converters and viewers. The license shown is that of the code; the model files have their own licenses.

- **hand2hand** · `2026` · A unified toolkit for loading, visualizing and converting parametric hand models (including body and face models): one interface for every model, a viewer, and conversion between any two models that share a part.  
  [[Code]](https://github.com/ryhara/hand2hand) · Models: `MANO` `HTML` `DART` `UmeTrack` `NIMBLE` `PIANO` `UHM` `FARM` `SOMA-X` `Anny` `GNM` `SMPL` `SMPL+H` `SMPL-X` `MHR` · Frameworks: `NumPy` `PyTorch` · License: `Apache-2.0`

- **manotorch** · `2021` · A MANO layer for PyTorch, modified from manopth and compatible with it, that adds an anatomically consistent basis, an anatomy loss, hand composition and anchor interpolation.  
  [[Code]](https://github.com/lixiny/manotorch) · Models: `MANO` · Frameworks: `PyTorch` · License: `Apache-2.0`

- **smplx** · `2019` · The official PyTorch loader for the SMPL family: SMPL, SMPL+H, SMPL-X, MANO and FLAME as differentiable layers, with code to transfer parameters between the body models.  
  [[Code]](https://github.com/vchoutas/smplx) [[PyPI]](https://pypi.org/project/smplx/) · Models: `SMPL` `SMPL+H` `SMPL-X` `MANO` `FLAME` · Frameworks: `PyTorch` · License: `Non-commercial research`

- **manopth** · `2019` · MANO as a differentiable PyTorch layer that maps batched pose and shape parameters to hand joints and vertices; a port of the original chumpy implementation.  
  [[Code]](https://github.com/hassony2/manopth) · Models: `MANO` · Frameworks: `PyTorch` · License: `GPL-3.0`

## Disclaimer

The entries in this list (titles, authors, venues, years, links and specs) are maintained by hand and may contain errors or be out of date. **Before citing a paper or using a model, always verify the details against the official source** (the publisher's DOI page, the arXiv page, and the model's own license). The maintainers accept no responsibility for any mistakes in this repository or for any consequences of relying on it.

The images on the [web page](https://ryhara.github.io/awesome-hand-model/) are figures taken from the papers of the respective models and remain the property of their authors / publishers. If you would like one removed, please open an issue.

## Contributing

Additions and corrections are welcome — open an issue or a pull request.

All models live in [`data/models.yaml`](https://github.com/ryhara/awesome-hand-model/blob/main/data/models.yaml) and all libraries in [`data/libraries.yaml`](https://github.com/ryhara/awesome-hand-model/blob/main/data/libraries.yaml). `README.md` and the [web page](https://ryhara.github.io/awesome-hand-model/) are generated from them by GitHub Actions, so **edit only the YAML files**.

A model:

```yaml
- name: MANO                  # short model name
  title: Paper Title
  authors: [First Author, Second Author]
  venue: SIGGRAPH Asia        # short name; use "arXiv" for preprints
  year: 2017
  type: journal               # conference | journal | workshop | preprint | tech report
  category: mesh              # mesh | neural | implicit
  parts: [hand]               # one or more of: hand | arm | body | face
  components: [joint, mesh]   # one or more of: joint | mesh | bone | muscle | texture
  specs: {vertices: 778, faces: 1538, joints: 16, shape: 10, pose: 45}   # optional, any subset
  doi: 10.1145/xxxx           # optional (DOI or URL)
  project: https://...        # optional
  arxiv: 1201.02610           # optional (arXiv ID or URL)
  code: https://...           # optional
  tags: [MANO-compatible]     # optional free-form keywords
  image: assets/mano.jpg      # optional card image for the web page
```

A library (software for working with the models: a loader, differentiable layer, converter or viewer):

```yaml
- name: manopth               # library name
  year: 2019                  # year it was first published
  description: One sentence on what it does.
  code: https://github.com/...   # repository URL
  models: [MANO]              # models it can load
  frameworks: [PyTorch]       # PyTorch, NumPy, JAX, ...
  license: GPL-3.0            # license of the code (SPDX id or a short description)
  docs: https://...           # optional
  pypi: package-name          # optional (PyPI package name or URL)
  tags: [differentiable layer]   # optional search keywords (not displayed)
```

To preview locally:

```bash
pip install -r requirements.txt
python scripts/build.py      # writes README.md and site/index.html
open site/index.html
```
