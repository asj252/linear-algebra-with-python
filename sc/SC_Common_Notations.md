# 基本符号表

本文档对本书中的关键概念、符号和理论进行了系统整理，旨在帮助读者建立线性代数的全面认识。

关于本书的结构部分，§2.1 代表了第二章第一小节；并且值得一提的是，本书在较难内容前使用◆符号提示，这代表第一次阅读可以省略；有些时候为了考虑完整性会将部分内容提前，此时使用◇符号提示。

## 逻辑

| 符号 | 含义 | 
|------|------|
| $\{x \mid P(x)\}$| 所有使叙述 $P(x)$ 成立的 $x$ 所组成的集合（竖线 $\mid$ 读作「使得」）。|
| $\forall$,$\exists$|「对所有」「存在」。例如 $\forall x \in A,\ \exists y \in B$ 读作「对 $A$ 中的每个 $x$，都存在 $B$ 中某个 $y$」。|
|$\Rightarrow$| 「蕴涵」（若⋯则⋯）|
|$\Leftrightarrow$| 「当且仅当」（双向蕴涵）|
| $\mid S\mid$ |集合 $S$ 的**基数**，即元素个数（有限集时就是计数）。  |

## 集合与空间

| 符号 | 含义 | 英文用语 |
|------|------|----------|
| $\mathbb{K}$ | 抽象数域 | Field (DE Körper) |
| $\mathbb{R}$ | 实数集 | Real numbers |
| $\mathbb{C}$ | 复数集 | Complex numbers |
| $\mathbb{R}^n$ | $n$维实向量空间, 笛卡儿座标系 | n-dimensional real vector space, Cartesian coordinate system |
| $\mathbb{C}^n$ | $n$维复向量空间 | n-dimensional complex vector space |
| $V, W$ | 一般向量空间 | General vector spaces |
| $\text{span}_{\mathbb{K}}\{\mathbf{v}_0, \mathbf{v}_1, \ldots, \mathbf{v}_{n-1}\}$ | 向量$\mathbf{v}_0, \mathbf{v}_1, \ldots, \mathbf{v}_{n-1}$ 以$\mathbb{K}$ 为数域的线性生成空间 | Linear span over field K |
| $P(A)$ | 集合$A$的幂集 | Power set of A |
| $\operatorname{card}(A)$ | 集合$A$的元素个数 | The number of elements in set A |
| $P_n(\mathbb{R})$ | 次数不超过$n$的实系数多项式空间 | Real polynomial space of degree at most n |
| $M_{m \times n}(\mathbb{R})$ | $m \times n$实矩阵空间 | m×n real matrix space |
| $S_n(\mathbb{R})$ | $n$阶实对称矩阵空间 | n×n real symmetric matrix space |

## 向量与矩阵

| 符号 | 含义 | 英文用语 |
|------|------|----------|
| $\mathbf{v}$ 或 $\mathbf{v}⟩$ 或 $\vec{v}$ | 向量(预设列向量) | Vector |
| $\overrightarrow{\mathbf{uv}}$ | 由点$\mathbf{u}$到点$\mathbf{v}$的线段 | Line segment from u to v |
| $\mathbf{v}^{\top}$ | 向量的转置 | Transpose of vector |
| $⟨\mathbf{v}$ 或 $\mathbf{v}^{*}$ | 向量的共轭转置 | Conjugate transpose of vector |
| $\|\mathbf{v}\|$ 或 $\|\|\mathbf{v}\|\|$ | 向量的$l_2$长度(模、范数) | Length / Norm of vector |
| $\|\|\mathbf{v}\|\|_{l_p}$ | 向量的$l_p$范数 | l_p norm of vector |
| $\mathbf{0}$ | 零向量、零矩阵 | Zero vector、Zero matrix |
| $\mathbf{e}_i$ | 标准基向量(第$i$个分量为1，其余为0) | Standard basis vector |
| $\mathbf{A}$ | 矩阵 | Matrix |
|  $\|\|\mathbf{A}\|\|$ | 矩阵的模(范数) | Norm of matrix |
| $a_{ij}$ 或 $[\mathbf{A}]_{ij}$ 或 $(\mathbf{A})_{ij}$ | 矩阵第$i$行$j$列元素 | Matrix element at row i, column j |
| $\mathbf{I}_n$ | $n$阶单位矩阵 | n×n identity matrix |
| $\mathbf{A}^{\top}$ | 矩阵$\mathbf{A}$的转置 | Transpose of matrix A |
| $\mathbf{A}^{*}$ | 矩阵$\mathbf{A}$的共轭转置 | Conjugate transpose of matrix A |
| $\mathbf{A}^{-1}$ | 矩阵$\mathbf{A}$的逆 | Inverse of matrix A |
| $\mathbf{A}^{+}$ | 矩阵$\mathbf{A}$的伪逆 | Pseudoinverse of matrix A |
| $\text{row}_i(\mathbf{A})$ | 矩阵$\mathbf{A}$的第$i$行 | i-th row of matrix A |
| $\text{col}_j(\mathbf{A})$ | 矩阵$\mathbf{A}$的第$j$列 | j-th column of matrix A |
| $\text{Row}(\mathbf{A})$ | 矩阵$\mathbf{A}$的行空间 | Row space of matrix A |
| $\text{Col}(\mathbf{A})$ 或 $\text{Im}(\mathbf{A})$ | 矩阵$\mathbf{A}$的列空间 | Column space / Image of matrix A |
| $\det(\mathbf{A})$ 或 $\|\mathbf{A}\|$ | 矩阵$\mathbf{A}$的行列式 | Determinant of matrix A |
| $\text{tr}(\mathbf{A})$ | 矩阵$\mathbf{A}$的迹 | Trace of matrix A |

## 运算与操作

| 符号 | 含义 | 英文用语 |
|------|------|----------|
|$:= , =:  $|定义|Definition|
| $\mathbf{u} \cdot \mathbf{v}$ 或 $\mathbf{u}^{\top} \mathbf{v}$ | 实向量内积(点积) | Inner product / Dot product of real vectors |
| $⟨\mathbf{u}\|\mathbf{v}⟩$ 或 $\mathbf{u}^{*} \mathbf{v}$ | (复)向量内积 | Inner product of (complex) vectors |
| $\mathbf{u} \times \mathbf{v}$ | 向量叉积,仅对(二)三维向量有效 | Cross product / Vector product |
| $\mathbf{A} \circ \mathbf{B}$ | Hadamard积(对应元素相乘) | Hadamard product / Element-wise product |
| $\mathbf{A} \otimes \mathbf{B}$ | 克罗内克积 | Kronecker product |
| $\mathbf{u}\mathbf{v}^*$ 或 $\|\mathbf{u}\rangle\langle\mathbf{v}\|$ | 外积(秩 1 矩阵) | Outer product |
| $\text{Proj}_{\mathbf{v}}(\mathbf{u})$ 或 $\frac{\|\mathbf{v}\rangle\langle\mathbf{v}\|\mathbf{u}\rangle}{\langle\mathbf{v}\|\mathbf{v}\rangle}$ | 向量$\mathbf{u}$在向量$\mathbf{v}$上的投影 | Projection of u onto v |

## 映射与子空间

| 符号 | 含义 | 英文用语 |
|------|------|----------|
| $f: X \rightarrow Y$ | 从集合$X$到集合$Y$的映射 | Function / Mapping from X to Y |
| $T: V \rightarrow W$ | 从向量空间$V$到$W$的线性变换 | Linear transformation from V to W |
| $T_{\mathbf{A}}: V \rightarrow W$ | 以矩阵$\mathbf{A}$表示的从向量空间$V$到$W$的线性变换 | Linear transformation represented by matrix A |
| $\ker(T)$ | 线性变换$T$的核(零空间) | Kernel / Null space of T |
| $\text{Im}(T)$ | 线性变换$T$的像空间 | Image / Range of T |
| $f[A]$ | 集合$A$在映射$f$下的像集 | Image of set A under f |
| $f^{-1}[B]$ | 集合$B$在映射$f$下的原像集 | Preimage of set B under f |
| $\text{rank}(\mathbf{A})$ 或 $\dim \text{Im}(T_{\mathbf{A}})$ 或 $\dim \text{Im}(\mathbf{A})$ | 矩阵$\mathbf{A}$的秩(像空间的维数) | Rank of matrix A |
| $\text{nullity}(\mathbf{A})$ 或 $\dim \ker(T_{\mathbf{A}})$ 或 $\dim \ker(\mathbf{A})$ | 矩阵$\mathbf{A}$的零度(核空间的维数) | Nullity of matrix A |

## 特征值与特征向量

| 符号 | 含义 | 英文用语 |
|------|------|----------|
| $\lambda$ | 特征值 | Eigenvalue |
| $\mathbf{v}_\lambda$ | 对应特征值$\lambda$的特征向量 | Eigenvector corresponding to eigenvalue λ |
| $\mathbf{A}\mathbf{v} = \lambda\mathbf{v}$ | 特征值方程 | Eigenvalue equation |
| $\det(\mathbf{A}-\lambda\mathbf{I})=0$ | 特征多项式方程 | Characteristic polynomial equation |



