import torch
from glob import glob
import shutil  # 파일 이동과 관련한 라이브러리
import os   # os와 관련된 라이브러리
import sys

복사만하기 = False   # True 로 바꾸면 사진을 옮기지 않고 복사만 합니다. (원본이미지 폴더의 사진이 그대로 남아요)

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
model = torch.hub.load('ultralytics/yolov5', 'yolov5s', trust_repo=True)

img_move_path = os.path.join(base_path, '사람만분류')
os.makedirs(img_move_path, exist_ok=True)   # 사람만분류 폴더가 없으면 새로 만듭니다.

for img_path in img_list:
    results = model(img_path)
    print(img_path)
    for pred in results.pred[0]:
        tag = results.names[int(pred[-1])]
        print(tag)
        if tag == "person":
            new_path = os.path.join(img_move_path, os.path.basename(img_path))
            if os.path.exists(new_path):   # 같은 이름의 사진이 이미 있으면 덮어쓰지 않고 건너뜁니다.
                print("skip (사람만분류 폴더에 같은 이름의 사진이 이미 있습니다)")
            elif 복사만하기:
                print("copy")
                shutil.copy2(img_path, new_path)  # 원본은 그대로 두고 사람만 분류 폴더로 인물사진 복사하기
            else:
                print("move")
                shutil.move(img_path, new_path)  # 원본이미지 폴더에서 사람만 분류 폴더로 인물사진 이동시키기
            break
