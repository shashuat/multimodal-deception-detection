import torch
import os
from torch.utils.data import Dataset
from code.dataset.video_handler import VideoHandler
import pandas as pd

class SegmentationDataset(Dataset):
    """
    A custom dataset class for video segmentation tasks.
    """
    def __init__(self, data_path, target_path, transform=None):
        self.data_path = data_path
        self.target_path = target_path 
        self.transform = transform
        self.data_definition = pd.read_excel(target_path, sheet_name=0)
        self.target = pd.read_excel(target_path, sheet_name=1)
        self.meta_data = pd.read_excel(target_path, sheet_name=2)

    def __len__(self):
        return len(os.listdir(self.data_path))

    def __getitem__(self, idx):
        video_name = os.listdir(self.data_path)[idx]
        video_path = os.path.join(self.data_path, video_name)
        video = VideoHandler(video_path, video_name)
        return {
            'video': video,
            'target': {
                col: self.target.iloc[idx][col] 
                for col in self.target.columns
            }, 
            'meta': {
                col: self.meta_data.iloc[idx][col] 
                for col in self.meta_data.columns
            }
        }


