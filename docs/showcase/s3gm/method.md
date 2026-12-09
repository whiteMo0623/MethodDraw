# 匿名方法说明 02

## 任务与计算流程

目标是从带噪测量 \(y=\mathcal H(X)+\varepsilon\) 恢复物理场轨迹 \(X=(x_1,\ldots,x_T)\)。每帧 \(x_t\) 可包含多个空间变量以及系统参数。\(\mathcal H\) 是给定的线性或非线性测量算子，支持不规则时空采样、部分变量、频域测量或时均统计量。训练时用完整的短时空数据块学习无条件先验。推理时复用同一个分数网络，将测量算子和观测代入反向采样，获得满足观测的长时空场。

## 无条件预训练

- 从完整轨迹中取长度为 \(T\) 的连续帧块 \(X\)。物理时间用 \(t\) 表示，噪声时间另记为 \(\tau\in[0,1]\)。
- 在随机噪声水平 \(\sigma_\tau\) 扰动整个帧块，\(X_\tau=X+\sigma_\tau\epsilon\)，其中 \(\epsilon\sim\mathcal N(0,I)\)。采用 Video U-Net，输入扰动帧块和噪声时间 \(\tau\)，输出关于同一时空张量的分数 \(s_\theta(X_\tau,\tau)\approx\nabla_{X_\tau}\log p_\tau(X_\tau)\)。对序列中的时间相关性和帧内空间结构联合建模。
- 去噪分数匹配目标为

  \[
  \mathcal J(\theta)=
  \mathbb E_{\tau,X,X_\tau|X}\Big[
  \|s_\theta(X_\tau,\tau)-\nabla_{X_\tau}\log\mathcal N(X_\tau;X,\sigma_\tau^2 I)\|_2^2\Big].
  \]

  按上式的加噪定义，条件高斯分数为 \((X-X_\tau)/\sigma_\tau^2=-\epsilon/\sigma_\tau\)。推理时固定 \(s_\theta\)，可直接换用新传感配置和测量算子。

## 逆向去噪与可微引导

帧块从高噪声高斯分布 \(\mathcal N(0,\sigma_1^2 I)\) 初始化。每个反向步骤都向预训练网络查询当前分数，同时由 Tweedie 公式估计干净块

\[
\tilde X^{(i)}_\tau=X^{(i)}_\tau+\sigma_\tau^2 s_\theta(X^{(i)}_\tau,\tau).
\]

将估计的干净块用于计算约束损失，再沿计算图把梯度传回当前带噪样本。噪声水平逐步从 \(\tau=1\) 下降到 \(\tau=0\)。先验分数项和独立 Wiener 扰动提供反向随机采样，观测及跨块约束改变每步的样本更新。

## 依赖观测的长序列 · 并行重建

1. 对长度超过网络输入长度的观测覆盖区间，建立 \(B\) 个长度 \(T\) 的连续物理时间块。相邻块重叠 \(m<T\) 帧，起点相差 \(T-m\)。各块分别初始化噪声，在同一反向步骤使用共享网络并行产生干净估计。
2. 将各块按实际时间组合为当前整段估计 \(\tilde X_\tau\) 后，用 \(\mathcal H\) 得到预测测量。观测一致性损失为 \(\mathcal L_{\rm obs}=\|y-\mathcal H(\tilde X_\tau)\|_2^2\)。同一个测量可关联多个物理时间块。
3. 相邻块的重叠帧还需一致。设 \(\mathcal O_i\) 表示块 \(i\) 与 \(i+1\) 的重叠时刻，序列一致性损失为

   \[
   \mathcal L_{\rm overlap}=\sum_{i=1}^{B-1}\sum_{t\in\mathcal O_i}
   \|\tilde x_t^{(i+1)}-\operatorname{sg}(\tilde x_t^{(i)})\|_2^2.
   \]

   \(\operatorname{sg}\) 在重叠损失中固定前块的对应状态，后块向它靠拢。观测一致性和序列一致性分别以 \(\alpha_\tau,\beta_\tau\) 加权。
4. 以 \(\mathbf X_\tau\) 表示全部带噪块，\(\mathbf s_\theta\) 表示逐块分数堆叠。按方法所列的反向积分形式，耦合更新由

   \[
   d\mathbf X_\tau=
   -\tfrac12\tfrac{d\sigma_\tau^2}{d\tau}\mathbf s_\theta\,d\tau+
   \sqrt{\tfrac{d\sigma_\tau^2}{d\tau}}\,d\mathbf w
   -\alpha_\tau\nabla_{\mathbf X_\tau}\mathcal L_{\rm obs}\,d\tau
   -\beta_\tau\nabla_{\mathbf X_\tau}\mathcal L_{\rm overlap}\,d\tau
   \]

   描述，其中 \(\mathbf w\) 由每块的独立 Wiener 过程组成。所有块去噪至 \(\tau=0\) 后形成观测约束下的完整轨迹片段。

## 无直接观测的后续区间 · 自回归外推

从前一段输出取连续的末尾 \(T_{\rm init}<T\) 帧，将它们作为新块的起始帧锚点 \(x_{1:T_{\rm init}}^{\rm given}\)。新块仍整块从高噪声开始，用同一个分数网络产生干净估计。此路径以起始帧一致性

\[
\mathcal L_{\rm init}=\sum_{t=1}^{T_{\rm init}}
\|\tilde x_t-x_t^{\rm given}\|_2^2
\]

的梯度作为引导，权重为 \(\gamma_\tau\)。锚点之后生成 \(T-T_{\rm init}\) 个新帧，追加到轨迹。再从新结果取末尾帧作为下一块的初始条件，反复进行直至达到所需时间长度。观测区间的恢复和无观测区间的外推共享同一数据先验，使用不同约束。
