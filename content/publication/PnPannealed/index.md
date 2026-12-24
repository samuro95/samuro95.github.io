---
title: 'Convergent Plug-and-Play Image Restoration with Annealed Noise Levels'
authors:
  - admin
date: '2026-09-26T00:00:00Z'
publishDate: '2026-09-26T00:00:00Z'
publication_types: ['1']
publication: In *International Conference on Learning Representations (2027)*
publication_short: In *ICLR 2027*
abstract: "Plug-and-Play (PnP) methods solve imaging inverse problems by incorporating deep denoisers into iterative optimization algorithms. Although practical implementations often decrease the denoiser noise level σ along iterations, most existing convergence analyses assume a fixed denoiser. In this work, we establish convergence guarantees for a broad family of Plug-and-Play algorithms with annealed noise level, spanning deterministic methods (RED-GD and PnP-PGD) and stochastic methods (SNORE, equivariant RED, and a variant of PnP-Flow). For each method, we identify an explicit, nonconvex objective associated with the terminal denoising level and prove asymptotic stationarity of the iterates with respect to this objective. Our analysis does not prescribe any decay rate for the noise schedule, and our assumptions cover both learned gradient-step denoisers and exact MMSE denoisers. Overall, our theoretical results bridge the gap between existing PnP convergence theory and the decreasing-denoising practices used by state-of-the-art image restoration methods. We empirically demonstrate the benefits of such schedules and illustrate the predicted convergence behavior on several imaging inverse problems, including inpainting, super-resolution, demosaicing and tomography."
featured: true
url_pdf: 'https://arxiv.org/pdf/2609.32393'
url_code: ''
---
