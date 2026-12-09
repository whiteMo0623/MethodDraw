# 匿名方法说明 03

## 任务与计算流程

从稀疏且不规则的训练观测中学习多维物理场的生成先验，并用新轨迹的少量带噪观测恢复完整演化。输入是连续坐标与观测值 \((\mathbf i,t,y_{\mathbf i,t})\)，其中 \(\mathbf i=(i_1,\ldots,i_K)\) 对应 \(K\) 个非时间模，采样位置和数量可随时间变化。推理给定目标时刻集合 \(\mathcal T_{\rm tar}\) 和其子集 \(\mathcal T_{\rm obs}\) 上的观测 \(\mathcal O_\ell\)。先在目标时刻生成潜在核心，再在所请求的空间坐标查询场值。

## 训练一 · 函数 Tucker 表示

- 对第 \(k\) 个坐标模，学习共享的坐标网络 \(f_k:\mathbb R\to\mathbb R^{R_k}\)，将一个坐标映射为长度 \(R_k\) 的因子向量。实现用带正弦激活的三层 MLP，每层宽度 1024。各条轨迹及各时刻共用这些函数，每条轨迹的每个观测时刻有自己的可优化 Tucker 核心 \(W_t\in\mathbb R^{R_1\times\cdots\times R_K}\)。
- 在任意坐标查询，将因子以 Kronecker 积组合，与向量化核心做内积

  \[
  \phi(\mathbf i)=f_1(i_1)\otimes\cdots\otimes f_K(i_K),\qquad
  \hat y_{\mathbf i,t}=\phi(\mathbf i)^\top\operatorname{vec}(W_t).
  \]

  核心表示模间交互及随时间变化的轨迹状态。拟合观测值与查询值的平方误差，在核心序列上加时间总变差项

  \[
  \mathcal L_{\rm fit}=\mathbb E_{(\mathbf i,t,y)\sim\mathcal D}
    \big[(y-\phi(\mathbf i)^\top\operatorname{vec}(W_t))^2\big]
    +\beta\sum_{j>1}\|W_{t_j}-W_{t_{j-1}}\|_2^2 .
  \]

  时间正则按各轨迹计算。训练交替优化共享坐标网络与逐轨迹核心，直接在观测坐标计算，无需规则全场网格。拟合过程承担编码功能。训练完成后固定坐标网络，其张量收缩式在后验引导与最终解码中复用。
- 对紧致空间域上的 \(L^2\) 场，在秩 \(R_1,\ldots,R_K\) 足够时，这类可分离因子与核心的组合可将 \(L^2\) 近似误差降至任意给定正容差。

## 训练二 · 高斯过程噪声驱动的序列扩散

- 学习各条训练轨迹的潜在核心随时间的分布。在不等距物理时刻 \(t_1,\ldots,t_M\) 上平方指数核定义协方差 \(K_{ij}=\exp[-\gamma(t_i-t_j)^2]\)。每个核心元素各自对应一个独立的标量高斯过程，同一元素跨时间的噪声由 \(K\) 耦合。物理时间 \(t\) 与扩散步 \(s\) 是不同变量，后者决定噪声幅度 \(\sigma(s)\)。
- 对干净核心序列加上相应噪声水平的相关扰动 \(E_t\)。以 EDM 预条件降噪器 \(D_\theta\) 从带噪核心估计干净核心，训练为加权平方误差

  \[
  \mathcal L_{\rm diff}
  =\mathbb E_{s,t,W,E}\!\left[\lambda(\sigma(s))
     \|D_\theta(W_t+E_t;\sigma(s),t)-W_t\|_2^2\right].
  \]

  模型以单核心的重建为训练目标，时序增强 U-Net 在邻近核心之间交换时序特征，可处理灵活的序列长度。以三维核心为例，常规二维卷积处理折入批次的各时刻特征，重排后让时间维成为一维卷积的序列轴，在各空间位置提取时间相关性。恢复原维度后将时序增强特征残差加回二维卷积的输出。去噪器训练完成后固定。

## 推理 · 向所有目标核心传播观测引导

在 \(\mathcal T_{\rm tar}\) 上重新构造核矩阵，从相关高斯噪声初始化全段核心。每个反向扩散步对全部目标核心得到干净估计 \(\widehat W_t^0=D_\theta(W_t^s;\sigma(s),t)\)。针对每个有观测时刻 \(t_\ell\)，令 \(y_\ell\) 为观测值向量，\(A_\ell\) 的每一行是该观测位置的 \(\phi(\mathbf i)^\top\)。固定的坐标网络使观测预测对核心线性，且

\[
p(y_\ell\mid w_\ell^0)=\mathcal N(y_\ell;A_\ell w_\ell^0,\varepsilon^2 I),\qquad
w_\ell^0=\operatorname{vec}(W^0_{t_\ell}).
\]

每组观测产生两类梯度。

1. **同一时刻的直接引导。** 用 \(A_\ell\operatorname{vec}(\widehat W_{t_\ell}^0)\) 预测该时刻的传感器读数，将观测似然的梯度经降噪器传回 \(W^s_{t_\ell}\)。
2. **传给其他时刻的消息。** 临时排除 \(t_\ell\) 自己的干净估计，把其他所有目标时刻的干净核心向量堆成矩阵 \(\widehat{\mathbf W}_{-\ell}^0\)。以同样的时间核做逐元素高斯过程回归，在 \(t_\ell\) 得到代理核心的均值和协方差

   \[
   \mu_\ell=k_{\ell,-\ell}K_{-\ell,-\ell}^{-1}\widehat{\mathbf W}_{-\ell}^0,\qquad
   \Sigma_\ell=(k_{\ell\ell}-k_{\ell,-\ell}K_{-\ell,-\ell}^{-1}k_{-\ell,\ell})I .
   \]

   对这个代理核心积分，将观测似然近似为均值 \(A_\ell\mu_\ell^\top\)、协方差 \(\tilde\Sigma_\ell=\varepsilon^2 I+A_\ell\Sigma_\ell A_\ell^\top\) 的高斯分布。令 \(r_\ell=y_\ell-A_\ell\mu_\ell^\top\)。对每个其他时刻 \(t_j\) 把二次型的梯度经回归与降噪器传回其带噪核心

   \[
   g_{\ell\to j}=\nabla_{W^s_{t_j}}\!\left[-\tfrac12\,r_\ell^\top\tilde\Sigma_\ell^{-1}r_\ell\right],
   \qquad j\ne\ell .
   \]

对每个目标 \(t_j\) 累加全部其他观测源的消息。有本地观测时再加直接似然梯度。一个无观测的目标时刻也可收到多个观测源的引导。

\[
g_j=\mathbf 1_{\mathcal T_{\rm obs}}(t_j)\,g_j^{\rm direct}
    +\sum_{\ell:\ t_\ell\in\mathcal T_{\rm obs},\,\ell\ne j}g_{\ell\to j}.
\]

反向采样用 EDM 先验方向 \((W_{t_j}^s-\widehat W^0_{t_j})/\sigma(s)\) 做 Euler 更新，下一噪声水平非零时用二阶梯形修正，并将加权引导梯度累积到相应目标核心。循环降低噪声直至得到干净核心序列。最后使用共享坐标网络与 Tucker 收缩，在任意请求的 \((\mathbf i,t_j)\) 输出完整场。选择目标时间点时可直接使用实值坐标。
