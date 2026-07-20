import torch
from torch import nn
from torch.nn import MaxPool2d
from torch.utils.data import DataLoader
from torch.utils.tensorboard import SummaryWriter


input = torch.tensor([[1,2,0,3,1],
                      [0,1,2,3,1],
                      [1,2,1,0,0],
                      [5,2,3,1,1],
                      [2,1,0,1,1]],dtype=torch.float32)

input = torch.reshape(input,(-1,1,5,5))
print(input.shape)

class Hello(nn.Module):
    def __init__(self):
        super(Hello,self).__init__()
        self.maxpool1=MaxPool2d(kernel_size=3,ceil_mode=True)
    
    def forward(self,input):
        output=self.maxpool1(input)
        return output
    
hello=Hello()
output=hello(input) # 其实是hello.forward(input)
'''
PyTorch 重载了 __call__() 方法，当你写 hello(input) 时，它其实执行的是：
def __call__(self, *input, **kwargs):
    # 包括一些前置处理，如 hooks、自动梯度
    return self.forward(*input, **kwargs)
'''


print(output)    