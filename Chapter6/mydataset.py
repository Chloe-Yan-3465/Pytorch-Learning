import os
from torch.utils.data import Dataset
from PIL import Image

class MyDataset(Dataset):
    def __init__(self,root_dir,label_dir):
        self.root_dir=root_dir
        self.label_dir=label_dir
        self.path=os.path.join(self.root_dir,self.label_dir)
        self.img_path=os.listdir(self.path) # 某个目录下的所有文件名，转成列表
    
    def __getitem__(self,idx):
        img_name=self.img_path[idx]
        img_item_path=os.path.join(self.root_dir,self.label_dir,img_name)
        img=Image.open(img_item_path)
        label=self.label_dir
        return img,label
    
    def __len__(self):
        return len(self.img_path)

def main():
    root_dir="../dataset/lfw-deepfunneled"
    a_label_dir="Aaron_Eckhart"
    b_label_dir="Aaron_Guiel"
    a_dataset=MyDataset(root_dir,a_label_dir)
    b_dataset=MyDataset(root_dir,b_label_dir)

    train_dataset=a_dataset+b_dataset
    
    
