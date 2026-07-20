import torch
from torch import nn

class HelloWorld(nn.Module):
    def __init__(self):
        super().__init__()
        
    def forward(self,input):
        output=input+1
        return output
    
helloworld=HelloWorld()
x=torch.tensor(1.0)
output=helloworld(x)
print(output)    
