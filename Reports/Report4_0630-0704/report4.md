# 第4次报告


1. 区分
```
PyTorch
│
├── torch
│   └── tensor（基础数据类型）
│   └── utils.tensorboard（可视化工具）
│
├── torchvision（图像处理扩展库）
    └── transforms（图像预处理工具）
```
```
神经网络（Neural Network）
│
├── 前馈神经网络（Feedforward Neural Network）
│   ├── 卷积神经网络 CNN（Convolutional Neural Network）
│   │   └── 残差神经网络 ResNet（Residual Neural Network）
│   └── 多层感知机 MLP（最基础的形式）
│
├── 正向传播（Forward Propagation） ← 所有网络的“推理”过程
└── 反向传播（Backward Propagation）← 所有网络的“训练”过程
```