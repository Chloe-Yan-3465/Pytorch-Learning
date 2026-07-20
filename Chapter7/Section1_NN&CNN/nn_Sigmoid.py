import torch
import torchvision
from torch import nn
from torch.nn import Sigmoid
from torch.utils.data import DataLoader
from torch.utils.tensorboard import SummaryWriter

dataset=torchvision.datasets.CIFAR10("data_sigmoid",train=False,download=True,
                                     transform=torchvision.transforms.ToTensor())
dataloader=DataLoader(dataset,batch_size=64)

class Hello(nn.Module):
    def __init__(self):
        super(Hello,self).__init__()
        self.sigmoid1= Sigmoid()
    
    def forward(self,input):
        output=self.sigmoid1(input)
        return output

hello=Hello()
writer=SummaryWriter("logs_sigmoid")

step=0
for data in dataloader:
    imgs,targets=data
    writer.add_images("input",imgs,global_step=step)
    output=hello(imgs)
    writer.add_images("output",output,step)
    step+=1

writer.close()