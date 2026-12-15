# Linear Algebra with Python

An interactive linear algebra textbook written as Jupyter notebooks. It starts from the geometry of linear mappings, develops the theory with full proofs, and uses Python throughout for computation, verification, and interactive figures — from vectors and matrices to the singular value decomposition, with applications in data science and quantum mechanics.

**Read online:** https://linalg.stoneware.tech/ ([English](https://linalg.stoneware.tech/en/) · [简体中文](https://linalg.stoneware.tech/sc/))

This repository contains the **English edition** (`en/`) and the **Simplified Chinese edition** (`sc/`).

## Authors

An-Sheng Jhang and Ping-Zen Ong

## Running the notebooks

Every notebook can be run in the browser without installing anything:

- **On the book site**: choose **Run on this page** on a chapter, or **Open full notebook** for JupyterLab. Start with **Run → Run All Cells**, then edit a cell and press Shift+Enter to run it again. [Try the Iris PCA notebook (EN)](https://linalg.stoneware.tech/lite/lab/index.html?path=en%2FEN_EXP13_Iris_PCA.ipynb) · [在线运行实验一（简体中文）](https://linalg.stoneware.tech/lite/lab/index.html?path=sc%2FSC_EXP1.ipynb).
- **Google Colab**: use the Colab links in the table below (a Google account is required).
- **Binder**: [![Binder](https://mybinder.org/badge_logo.svg)](https://mybinder.org/v2/gh/asj252/linear-algebra-with-python/HEAD) — starts JupyterLab with all dependencies; the first launch can take a few minutes.

To run locally:

```bash
git clone https://github.com/asj252/linear-algebra-with-python.git
cd linear-algebra-with-python
pip install -r requirements.txt jupyterlab
jupyter lab
```

The Pages edition runs Python on your device using JupyterLite and Pyodide. The first launch downloads the runtime and packages from the book site. Your edits stay in this browser. Use JupyterLab's File menu to download your edited notebook.

## Contents

### English Edition

- [Table of Common Notations](https://linalg.stoneware.tech/en/en-common-notations) · [Colab](https://colab.research.google.com/github/asj252/linear-algebra-with-python/blob/main/en/EN_Common_Notations.ipynb)
- [Chapter 1 Sets and Mappings](https://linalg.stoneware.tech/en/en-chap1-set) · [Colab](https://colab.research.google.com/github/asj252/linear-algebra-with-python/blob/main/en/EN_Chap1_Set.ipynb)
- [Chapter 2 Vectors](https://linalg.stoneware.tech/en/en-chap2-vector) · [Colab](https://colab.research.google.com/github/asj252/linear-algebra-with-python/blob/main/en/EN_Chap2_Vector.ipynb)
  - [Chapter 2 Vectors: Exercises](https://linalg.stoneware.tech/en/en-chap2-vector-exercises) · [Colab](https://colab.research.google.com/github/asj252/linear-algebra-with-python/blob/main/en/EN_Chap2_Vector_Exercises.ipynb)
- [Chapter 3 Linear Mappings and Matrices](https://linalg.stoneware.tech/en/en-chap3-linear-transformation-matrix) · [Colab](https://colab.research.google.com/github/asj252/linear-algebra-with-python/blob/main/en/EN_Chap3_Linear_Transformation_Matrix.ipynb)
  - [Chapter 3 Linear Mappings and Matrices: Exercises](https://linalg.stoneware.tech/en/en-chap3-linear-transformation-matrix-exercises) · [Colab](https://colab.research.google.com/github/asj252/linear-algebra-with-python/blob/main/en/EN_Chap3_Linear_Transformation_Matrix_Exercises.ipynb)
  - [Chapter 3 Experiment 1: Two-Dimensional Linear Transformations and Interactive Visualization](https://linalg.stoneware.tech/en/en-exp1-2d-linear) · [Colab](https://colab.research.google.com/github/asj252/linear-algebra-with-python/blob/main/en/EN_EXP1_2D_Linear.ipynb)
  - [Chapter 3 Experiment 2: Visualizing Three-Dimensional Linear Transformations](https://linalg.stoneware.tech/en/en-exp2-3d-linear) · [Colab](https://colab.research.google.com/github/asj252/linear-algebra-with-python/blob/main/en/EN_EXP2_3D_Linear.ipynb)
- [Chapter 4 Abstract Linear Spaces](https://linalg.stoneware.tech/en/en-chap4-abstract-linear-space) · [Colab](https://colab.research.google.com/github/asj252/linear-algebra-with-python/blob/main/en/EN_Chap4_Abstract_Linear_Space.ipynb)
  - [Chapter 4 Abstract Linear Spaces: Exercises](https://linalg.stoneware.tech/en/en-chap4-abstract-linear-space-exercises) · [Colab](https://colab.research.google.com/github/asj252/linear-algebra-with-python/blob/main/en/EN_Chap4_Abstract_Linear_Space_Exercises.ipynb)
  - [Chapter 4 Experiment 3: Direct Sums and Tensor Products as Data Structures](https://linalg.stoneware.tech/en/en-exp3-tensor-product) · [Colab](https://colab.research.google.com/github/asj252/linear-algebra-with-python/blob/main/en/EN_EXP3_Tensor_Product.ipynb)
- [Chapter 5 Block Matrices](https://linalg.stoneware.tech/en/en-chap5-block-matrix) · [Colab](https://colab.research.google.com/github/asj252/linear-algebra-with-python/blob/main/en/EN_Chap5_Block_Matrix.ipynb)
  - [Chapter 5 Block Matrices: Exercises](https://linalg.stoneware.tech/en/en-chap5-block-matrix-exercises) · [Colab](https://colab.research.google.com/github/asj252/linear-algebra-with-python/blob/main/en/EN_Chap5_Block_Matrix_Exercises.ipynb)
  - [Chapter 5 Experiment 4: Four Views of Matrix Multiplication](https://linalg.stoneware.tech/en/en-exp4-block) · [Colab](https://colab.research.google.com/github/asj252/linear-algebra-with-python/blob/main/en/EN_EXP4_Block.ipynb)
  - [Chapter 5 Experiment 5: Covariance Matrices and Block Matrix Operations](https://linalg.stoneware.tech/en/en-exp5-covariance) · [Colab](https://colab.research.google.com/github/asj252/linear-algebra-with-python/blob/main/en/EN_EXP5_Covariance.ipynb)
- [Chapter 6 Systems of Linear Equations](https://linalg.stoneware.tech/en/en-chap6-linear-system) · [Colab](https://colab.research.google.com/github/asj252/linear-algebra-with-python/blob/main/en/EN_Chap6_Linear_System.ipynb)
  - [Chapter 6 Systems of Linear Equations: Exercises](https://linalg.stoneware.tech/en/en-chap6-linear-system-exercises) · [Colab](https://colab.research.google.com/github/asj252/linear-algebra-with-python/blob/main/en/EN_Chap6_Linear_System_Exercises.ipynb)
  - [Chapter 6 Experiment 6: Step-by-Step Elimination in Gaussian Elimination/PLU Decomposition and the Rank-One View](https://linalg.stoneware.tech/en/en-exp6-plu) · [Colab](https://colab.research.google.com/github/asj252/linear-algebra-with-python/blob/main/en/EN_EXP6_PLU.ipynb)
- [Chapter 7 Determinants](https://linalg.stoneware.tech/en/en-chap7-determinant) · [Colab](https://colab.research.google.com/github/asj252/linear-algebra-with-python/blob/main/en/EN_Chap7_Determinant.ipynb)
  - [Chapter 7 Determinants: Exercises](https://linalg.stoneware.tech/en/en-chap7-determinant-exercises) · [Colab](https://colab.research.google.com/github/asj252/linear-algebra-with-python/blob/main/en/EN_Chap7_Determinant_Exercises.ipynb)
- [Chapter 8 The Eigenvalue Problem](https://linalg.stoneware.tech/en/en-chap8-eigenvalue-problem) · [Colab](https://colab.research.google.com/github/asj252/linear-algebra-with-python/blob/main/en/EN_Chap8_Eigenvalue_Problem.ipynb)
  - [Chapter 8 The Eigenvalue Problem: Exercises](https://linalg.stoneware.tech/en/en-chap8-eigenvalue-problem-exercises) · [Colab](https://colab.research.google.com/github/asj252/linear-algebra-with-python/blob/main/en/EN_Chap8_Eigenvalue_Problem_Exercises.ipynb)
  - [Chapter 8 Experiment 7: Eigenvalue Multiplicity and Dynamical Systems](https://linalg.stoneware.tech/en/en-exp7-eigenvalue-multiplicity) · [Colab](https://colab.research.google.com/github/asj252/linear-algebra-with-python/blob/main/en/EN_EXP7_Eigenvalue_Multiplicity.ipynb)
  - [Chapter 8 Experiment 8: Mixing Times of Markov Chains and Matrix Structure](https://linalg.stoneware.tech/en/en-exp8-markov) · [Colab](https://colab.research.google.com/github/asj252/linear-algebra-with-python/blob/main/en/EN_EXP8_Markov.ipynb)
- [Chapter 9 Inner Product Spaces and Orthogonal Structure](https://linalg.stoneware.tech/en/en-chap9-inner-product-space) · [Colab](https://colab.research.google.com/github/asj252/linear-algebra-with-python/blob/main/en/EN_Chap9_Inner_Product_Space.ipynb)
  - [Chapter 9 Inner Product Spaces and Orthogonal Structure: Exercises](https://linalg.stoneware.tech/en/en-chap9-inner-product-space-exercises) · [Colab](https://colab.research.google.com/github/asj252/linear-algebra-with-python/blob/main/en/EN_Chap9_Inner_Product_Space_Exercises.ipynb)
  - [Chapter 9 Experiment 9: Visualizing the Steps of Gram-Schmidt Orthogonalization](https://linalg.stoneware.tech/en/en-exp9-gramschmidt) · [Colab](https://colab.research.google.com/github/asj252/linear-algebra-with-python/blob/main/en/EN_EXP9_GramSchmidt.ipynb)
- [Chapter 10 ◆ Introduction to Quantum Mechanics](https://linalg.stoneware.tech/en/en-chap10-quantum-physics) · [Colab](https://colab.research.google.com/github/asj252/linear-algebra-with-python/blob/main/en/EN_Chap10_Quantum_Physics.ipynb)
  - [Chapter 10 ◆ Introduction to Quantum Mechanics: Exercises](https://linalg.stoneware.tech/en/en-chap10-quantum-physics-exercises) · [Colab](https://colab.research.google.com/github/asj252/linear-algebra-with-python/blob/main/en/EN_Chap10_Quantum_Physics_Exercises.ipynb)
  - [Chapter 10 Experiment 10: The Bloch Sphere, Quantum Gates, and the Uncertainty Principle](https://linalg.stoneware.tech/en/en-exp10-bloch-sphere) · [Colab](https://colab.research.google.com/github/asj252/linear-algebra-with-python/blob/main/en/EN_EXP10_Bloch_Sphere.ipynb)
- [Chapter 11 Singular Value Decomposition and Its Applications](https://linalg.stoneware.tech/en/en-chap11-singular-value-decomposition) · [Colab](https://colab.research.google.com/github/asj252/linear-algebra-with-python/blob/main/en/EN_Chap11_Singular_Value_Decomposition.ipynb)
  - [Chapter 11 Experiment 11: Latent Semantic Analysis (LSA) and the SVD](https://linalg.stoneware.tech/en/en-exp11-lsa) · [Colab](https://colab.research.google.com/github/asj252/linear-algebra-with-python/blob/main/en/EN_EXP11_LSA.ipynb)
  - [Chapter 11 Experiment 12: ◆ Eigenfaces—Using the SVD to "Understand" Faces](https://linalg.stoneware.tech/en/en-exp12-eigenfaces) · [Colab](https://colab.research.google.com/github/asj252/linear-algebra-with-python/blob/main/en/EN_EXP12_Eigenfaces.ipynb)
  - [Chapter 11 Experiment 13: Principal Component Analysis of the Iris Dataset (Iris PCA)](https://linalg.stoneware.tech/en/en-exp13-iris-pca) · [Colab](https://colab.research.google.com/github/asj252/linear-algebra-with-python/blob/main/en/EN_EXP13_Iris_PCA.ipynb)

### 简体中文版

- [基本符号表](https://linalg.stoneware.tech/sc/sc-common-notations)
- [第一章 集合论与映射](https://linalg.stoneware.tech/sc/sc-chap1-set) · [Colab](https://colab.research.google.com/github/asj252/linear-algebra-with-python/blob/main/sc/SC_Chap1_Set.ipynb)
- [第二章 向量](https://linalg.stoneware.tech/sc/sc-chap2-vector) · [Colab](https://colab.research.google.com/github/asj252/linear-algebra-with-python/blob/main/sc/SC_Chap2_Vector.ipynb)
  - [第二章 向量 习题](https://linalg.stoneware.tech/sc/sc-chap2-vector-exercises) · [Colab](https://colab.research.google.com/github/asj252/linear-algebra-with-python/blob/main/sc/SC_Chap2_Vector_Exercises.ipynb)
- [第三章 线性映射与矩阵](https://linalg.stoneware.tech/sc/sc-chap3-linear-transformation-matrix) · [Colab](https://colab.research.google.com/github/asj252/linear-algebra-with-python/blob/main/sc/SC_Chap3_Linear_Transformation_Matrix.ipynb)
  - [第三章 线性映射与矩阵 习题](https://linalg.stoneware.tech/sc/sc-chap3-linear-transformation-matrix-exercises) · [Colab](https://colab.research.google.com/github/asj252/linear-algebra-with-python/blob/main/sc/SC_Chap3_Linear_Transformation_Matrix_Exercises.ipynb)
  - [第三章 实验一 二维线性变换与交互可视化实验](https://linalg.stoneware.tech/sc/sc-exp1) · [Colab](https://colab.research.google.com/github/asj252/linear-algebra-with-python/blob/main/sc/SC_EXP1.ipynb)
  - [第三章 实验二 三维线性变换可视化实验](https://linalg.stoneware.tech/sc/sc-exp2) · [Colab](https://colab.research.google.com/github/asj252/linear-algebra-with-python/blob/main/sc/SC_EXP2.ipynb)
- [第四章 抽象线性空间](https://linalg.stoneware.tech/sc/sc-chap4-abstract-linear-space) · [Colab](https://colab.research.google.com/github/asj252/linear-algebra-with-python/blob/main/sc/SC_Chap4_Abstract_Linear_Space.ipynb)
  - [第四章 抽象线性空间 习题](https://linalg.stoneware.tech/sc/sc-chap4-abstract-linear-space-exercises) · [Colab](https://colab.research.google.com/github/asj252/linear-algebra-with-python/blob/main/sc/SC_Chap4_Abstract_Linear_Space_Exercises.ipynb)
  - [第四章 实验三 直和与张量积作为数据结构](https://linalg.stoneware.tech/sc/sc-exp3-tensor-product) · [Colab](https://colab.research.google.com/github/asj252/linear-algebra-with-python/blob/main/sc/SC_EXP3_Tensor_Product.ipynb)
- [第五章 分块矩阵](https://linalg.stoneware.tech/sc/sc-chap5-block-matrix) · [Colab](https://colab.research.google.com/github/asj252/linear-algebra-with-python/blob/main/sc/SC_Chap5_Block_Matrix.ipynb)
  - [第五章 分块矩阵 习题](https://linalg.stoneware.tech/sc/sc-chap5-block-matrix-exercises) · [Colab](https://colab.research.google.com/github/asj252/linear-algebra-with-python/blob/main/sc/SC_Chap5_Block_Matrix_Exercises.ipynb)
  - [第五章 实验四 矩阵乘法四视角](https://linalg.stoneware.tech/sc/sc-exp4) · [Colab](https://colab.research.google.com/github/asj252/linear-algebra-with-python/blob/main/sc/SC_EXP4.ipynb)
  - [第五章 实验五 协方差矩阵与分块矩阵运算](https://linalg.stoneware.tech/sc/sc-exp5) · [Colab](https://colab.research.google.com/github/asj252/linear-algebra-with-python/blob/main/sc/SC_EXP5.ipynb)
- [第六章 线性方程组](https://linalg.stoneware.tech/sc/sc-chap6-linear-system) · [Colab](https://colab.research.google.com/github/asj252/linear-algebra-with-python/blob/main/sc/SC_Chap6_Linear_System.ipynb)
  - [第六章 线性方程组 习题](https://linalg.stoneware.tech/sc/sc-chap6-linear-system-exercises) · [Colab](https://colab.research.google.com/github/asj252/linear-algebra-with-python/blob/main/sc/SC_Chap6_Linear_System_Exercises.ipynb)
  - [第六章 实验六：高斯消去法/PLU 分解的逐步消元与秩一视角](https://linalg.stoneware.tech/sc/sc-exp6) · [Colab](https://colab.research.google.com/github/asj252/linear-algebra-with-python/blob/main/sc/SC_EXP6.ipynb)
- [第七章 行列式](https://linalg.stoneware.tech/sc/sc-chap7-determinant) · [Colab](https://colab.research.google.com/github/asj252/linear-algebra-with-python/blob/main/sc/SC_Chap7_Determinant.ipynb)
  - [第七章 行列式 习题](https://linalg.stoneware.tech/sc/sc-chap7-determinant-exercises) · [Colab](https://colab.research.google.com/github/asj252/linear-algebra-with-python/blob/main/sc/SC_Chap7_Determinant_Exercises.ipynb)
- [第八章 特征值问题](https://linalg.stoneware.tech/sc/sc-chap8-eigenvalue-problem) · [Colab](https://colab.research.google.com/github/asj252/linear-algebra-with-python/blob/main/sc/SC_Chap8_Eigenvalue_Problem.ipynb)
  - [第八章 特征值问题 习题](https://linalg.stoneware.tech/sc/sc-chap8-eigenvalue-problem-exercises) · [Colab](https://colab.research.google.com/github/asj252/linear-algebra-with-python/blob/main/sc/SC_Chap8_Eigenvalue_Problem_Exercises.ipynb)
  - [第八章 实验七　特征值重数与动力系统](https://linalg.stoneware.tech/sc/sc-exp7-eigenvalue-multiplicity) · [Colab](https://colab.research.google.com/github/asj252/linear-algebra-with-python/blob/main/sc/SC_EXP7_Eigenvalue_Multiplicity.ipynb)
  - [第八章 实验八：Markov 链的混合时间与矩阵结构](https://linalg.stoneware.tech/sc/sc-exp8-markov) · [Colab](https://colab.research.google.com/github/asj252/linear-algebra-with-python/blob/main/sc/SC_EXP8_Markov.ipynb)
- [第九章 内积空间与正交结构](https://linalg.stoneware.tech/sc/sc-chap9-inner-product-space) · [Colab](https://colab.research.google.com/github/asj252/linear-algebra-with-python/blob/main/sc/SC_Chap9_Inner_Product_Space.ipynb)
  - [第九章 内积空间与正交结构 习题](https://linalg.stoneware.tech/sc/sc-chap9-inner-product-space-exercises) · [Colab](https://colab.research.google.com/github/asj252/linear-algebra-with-python/blob/main/sc/SC_Chap9_Inner_Product_Space_Exercises.ipynb)
  - [第九章 实验九：Gram-Schmidt 正交化步骤视觉化](https://linalg.stoneware.tech/sc/sc-exp9-gramschmidt) · [Colab](https://colab.research.google.com/github/asj252/linear-algebra-with-python/blob/main/sc/SC_EXP9_GramSchmidt.ipynb)
- [第十章 ◆ 量子力学简介](https://linalg.stoneware.tech/sc/sc-chap10-quantum-physics) · [Colab](https://colab.research.google.com/github/asj252/linear-algebra-with-python/blob/main/sc/SC_Chap10_Quantum_Physics.ipynb)
  - [第十章 ◆ 量子力学简介 习题](https://linalg.stoneware.tech/sc/sc-chap10-quantum-physics-exercises) · [Colab](https://colab.research.google.com/github/asj252/linear-algebra-with-python/blob/main/sc/SC_Chap10_Quantum_Physics_Exercises.ipynb)
  - [第十章 实验十　Bloch 球、量子门与测不准原理](https://linalg.stoneware.tech/sc/sc-exp10-bloch-sphere) · [Colab](https://colab.research.google.com/github/asj252/linear-algebra-with-python/blob/main/sc/SC_EXP10_Bloch_Sphere.ipynb)
- [第十一章 奇异值分解与应用](https://linalg.stoneware.tech/sc/sc-chap11-singular-value-decomposition) · [Colab](https://colab.research.google.com/github/asj252/linear-algebra-with-python/blob/main/sc/SC_Chap11_Singular_Value_Decomposition.ipynb)
  - [第十一章 实验十一：潜在语义分析（LSA）与 SVD](https://linalg.stoneware.tech/sc/sc-exp11-lsa) · [Colab](https://colab.research.google.com/github/asj252/linear-algebra-with-python/blob/main/sc/SC_EXP11_LSA.ipynb)
  - [第十一章 实验十二 ◆ 特征脸（Eigenfaces）：用 SVD「看懂」人脸](https://linalg.stoneware.tech/sc/sc-exp12-eigenfaces) · [Colab](https://colab.research.google.com/github/asj252/linear-algebra-with-python/blob/main/sc/SC_EXP12_Eigenfaces.ipynb)
  - [第十一章 实验十三 鸢尾花数据集的主成分分析（Iris PCA）](https://linalg.stoneware.tech/sc/sc-exp13-iris-pca) · [Colab](https://colab.research.google.com/github/asj252/linear-algebra-with-python/blob/main/sc/SC_EXP13_Iris_PCA.ipynb)

Sections marked ◇ are optional extensions; sections marked ◆ contain advanced material or proofs.

## Feedback

The book is still being revised. Corrections, suggestions, and examples of how you use it are welcome in [Issues](https://github.com/asj252/linear-algebra-with-python/issues).

## License

- The text and figures of the book are licensed under [CC BY-NC-SA 4.0](LICENSE).
- The code in the notebooks is licensed under the [MIT License](LICENSE-CODE).
