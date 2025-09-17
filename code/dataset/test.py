from code.dataset.segmentation_dataset import SegmentationDataset
import os
from setup import get_env
ENV = get_env()



def test_segmentation_dataset():
    data_path = os.path.join(ENV['DATA_PATH'], 'videos_mp4')
    target_path = os.path.join(ENV['DATA_PATH'], 'MU3D Codebook.xlsx')
    dataset = SegmentationDataset(data_path, target_path)
    
    assert len(dataset) > 0, "Dataset should not be empty"
    
    sample = dataset[0]
    assert 'video' in sample, "Sample should contain 'video'"
    assert 'target' in sample, "Sample should contain 'target'"
    assert 'meta' in sample, "Sample should contain 'meta'"
    
    print('Sample', sample)

test_segmentation_dataset()
