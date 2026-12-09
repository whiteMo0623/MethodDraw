# SparQT 方法说明

## 1. 任务与输入输出

给定未知偏微分方程所支配的物理场 $u(x,t)$，SparQT 从少量初始传感器观测预测此后的全域物理场。输入 $a_0$ 是初始时刻固定传感器位置上的「物理值、空间位置」对，预测目标是在请求的时空坐标 $(x,t)$ 处估计状态。

$$
a_0=\{(u_0(p_i),p_i)\}_{i=1}^{N_s},
\qquad
\widehat u(x,t)=\mathcal G_\theta(a_0,x,t).
$$

$N_s$ 是稀疏传感器数量，$p_i\in\Omega$ 是它们的位置。训练数据包含多条不同初始条件的轨迹，每条轨迹的完整物理场提供监督。模型将任务拆为**空间重建**和**时序外推**两阶段，阶段间传递的是向量量化得到的**码本索引序列**。

## 2. 第一阶段 · 空间重建与离散表示

### 2.1 两路采样与 Perceiver IO 编码

对同一条训练轨迹的同一时刻，构造极稀疏观测和较密的半稀疏观测。对每个传感器，用固定的正弦–余弦位置编码表示其坐标，并与观测物理值拼接。

$$
Z_i=\operatorname{concat}(s_i,\mathrm{PE}(p_i)).
$$

两路使用**同结构、独立权重**的 Perceiver IO 编码器。每一路从一个可学习、固定尺寸的隐变量阵列出发，以该阵列作 Query、观测 token 作 Key 和 Value 进行交叉注意力，再通过自注意力块整合信息。

$$
L=\operatorname{SelfAttentionBlock}\!\left(
\operatorname{CrossAttention}(Q=L_{\mathrm{init}},K=Z,V=Z)
\right),
\qquad L\in\mathbb R^{M\times D}.
$$

$M$ 是隐向量个数，$D$ 是每个隐向量的维数。稀疏分支输出 $L_s$，半稀疏分支输出连续隐表示 $L_d$。$L_d$ 是训练中的隐空间参照，来自同一物理场的较密观测。

输入采用式（4）定义的物理值 $s_i$。式（5）前的集合记法将这一项写作 $p_i$。

### 2.2 向量量化与两种解码

1. **VQ 编码。** 将稀疏隐表示送入 VQ-VAE 编码器 $E_{\mathrm{vq}}$，得到 $z_s=E_{\mathrm{vq}}(L_s)$。
2. **最近邻量化。** 可学习码本包含 $V$ 个码向量 $\{e_v\}_{v=1}^{V}$，每个 $e_v\in\mathbb R^C$。对第 $i$ 个 VQ 向量 $z_s^{(i)}$，取距离最小的码向量并记录其索引。

   $$
   k_i=\arg\min_{1\le v\le V}\left\|z_s^{(i)}-e_v\right\|_2,
   \qquad z_{q,s}^{(i)}=e_{k_i},
   \qquad I=(k_i)_i.
   $$

   $z_s$、$z_{q,s}$ 和 $I$ 的位置一一对应。其长度由 VQ 侧表示决定，论文区分了它与 Perceiver 隐阵列 $L_s$ 的长度。

3. **VQ 解码。** 码本查表得到的 $z_{q,s}$ 经 VQ 解码器 $D_{\mathrm{vq}}$ 还原为连续隐阵列，记作 $\widetilde L_s=D_{\mathrm{vq}}(z_{q,s})$。
4. **物理场解码。** Perceiver IO 解码器以带位置编码的空间查询坐标作 Query，以连续隐阵列作 Key 和 Value，输出各查询点的物理值。稀疏分支的 $\widetilde L_s$ 与半稀疏分支的 $L_d$ 都使用这一个共享解码器。第二阶段生成的未来隐阵列也用它还原物理场。

### 2.3 训练监督

- **物理场监督。** 将空间解码得到的预测值与同一时刻、同一查询坐标的稠密真值对照。
- **VQ 重建，式（8）。** 比较稀疏编码器的连续隐阵列和经过量化、VQ 解码后的隐阵列。

  $$
  \mathcal L_{\mathrm{rec}}
  =\left\|L_s-D_{\mathrm{vq}}(z_{q,s})\right\|_2^2.
  $$

- **码本与承诺损失，式（9）。** 第一项将选中的码向量拉向编码器输出，第二项让编码器输出靠近选中的码向量。$\operatorname{sg}$ 表示停止梯度，$\beta$ 控制承诺项的权重。

  $$
  \mathcal L_{\mathrm{vq}}=
  \sum_i\left(
  \left\|\operatorname{sg}[z_s^{(i)}]-e_{k_i}\right\|_2^2+
  \beta\left\|z_s^{(i)}-\operatorname{sg}[e_{k_i}]\right\|_2^2
  \right).
  $$

- **半稀疏隐对齐，式（10）和图 1。** 用同一时刻的半稀疏隐表示 $L_d$ 指导稀疏分支的量化重建。图 1 的距离比较连接半稀疏隐阵列与稀疏分支查表后还原的隐阵列。式（10）将比较的稀疏侧写作 $L_{\mathrm{sparse}}$，与编码器段复用了同一个符号。本文依据图 1 和紧邻的文字描述，将比较写为 $\|\widetilde L_s-L_d\|_2^2$，其中 $\widetilde L_s$ 明确表示量化重建后的隐阵列。

## 3. 第二阶段 · 离散索引的时序外推

空间阶段训练完成后，用得到的离散表示学习时序演化。每个时刻的索引阵列经过 reshape 得到 token 序列，将各时刻的 token 按时间顺序组织起来。阶段二的训练目标是预测训练轨迹中的真实下一个码本索引。

**Decoder-only Transformer** 先嵌入输入索引，再经过多层 Transformer block。每层包含带因果掩码的多头自注意力、逐位置前馈网络、层归一化和残差连接。Token projection 与 softmax 为每个位置产生对 $V$ 个码本条目的下一个 token 概率。

$$
\begin{aligned}
\operatorname{Attention}(Q,K,\mathbf V)
&=\operatorname{softmax}\!\left(\frac{QK^\top}{\sqrt{d_k}}+\mathbf M\right)\mathbf V,\\
\mathcal L_{\mathrm{ce}}&=-\sum_{v=1}^{V}y_v\log \widehat y_v .
\end{aligned}
$$

$\mathbf M$ 将指向未来位置的注意力分数置为 $-\infty$。$y_v$ 是真实下一个索引的 one-hot 标签，$\widehat y_v$ 是预测概率。

训练使用 **Scheduled Sampling**。作为下一次自回归输入的前一 token，按一定概率在真实 token 和模型上一步采样得到的 token 之间选择。真实下一个索引仍是交叉熵监督目标。

## 4. 推理 · 从初始观测到未来物理场

1. 取初始时刻的稀疏观测 $a_0$，经固定位置编码、稀疏 Perceiver IO 编码、VQ 编码和最近邻量化得到初始索引 $I_0$。
2. 以 $I_0$ 的 token 序列为起点，Transformer 逐个生成未来索引。刚生成的索引回到 Transformer 输入，直至得到所需预测时域的索引序列。
3. 按时间步将预测索引还原为阵列，根据第一阶段学习的码本查表取出向量，再经 VQ 解码器得到各未来时刻的连续隐阵列。
4. 将各未来隐阵列和用户所需的空间查询点送入共享 Perceiver IO 解码器，得到相应时刻的全分辨率物理场。时间演化由离散 token 序列给出，空间输出由查询坐标确定。

半稀疏隐对齐、物理场真值监督和 Scheduled Sampling 的真实 token 分支属于训练时的数据依赖。
