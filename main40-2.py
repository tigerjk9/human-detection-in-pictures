import torch
from glob import glob
import os
import sys

base_path = os.path.dirname(os.path.abspath(__file__))   # 이 파이썬 파일이 있는 폴더
img_path = os.path.join(base_path, '원본이미지')

img_list = []
for file_path in sorted(glob(os.path.join(img_path, '*'))):
    if file_path.lower().endswith(('.jpg', '.jpeg', '.png')):
        img_list.append(file_path)

if len(img_list) == 0:
    print('원본이미지 폴더에 사진이 없습니다. (이미 사람만분류 폴더로 옮겼는지 확인하세요)')
    sys.exit()

print(img_list)

os.chdir(base_path)   # 모델 가중치 파일(yolov5s.pt)이 이 폴더에 저장되도록 작업 폴더를 옮깁니다.
model = torch.hub.load('ultralytics/yolov5', 'yolov5s', trust_repo=True)  # yolov5모델을 torch.hub에서 불러옵니다.

check_path = os.path.join(base_path, '이미지확인용')   # 결과 사진을 저장할 폴더

for img_path in img_list:   #원본 이미지 폴더에 이미지 수만큼 반복합니다.
    results = model(img_path)     #이미지에서 사람, 물건을 찾아 반환합니다.
    print(img_path)
    results.save(save_dir=check_path, exist_ok=True)   #이미지 확인용 폴더에 결과 사진을 저장합니다.
    for pred in results.pred[0]:
        tag = results.names[int(pred[-1])]
        print(tag)
