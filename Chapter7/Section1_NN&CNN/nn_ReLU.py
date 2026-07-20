import torch
from torch import nn
from torch.nn import ReLU

input  = torch.tensor([[1,-0.5],
                       [-1,3]])

output = torch.reshape(input,(-1,1,2,2))
print(output.shape)

class Hello(nn.Module):
    def __init__(self):
        super(Hello,self).__init__()
        self.relu1=ReLU()
        
    def forward(self,input):
        output=self.relu1(input)
        return output
    
hello=Hello()
output=hello(input)
print(output)