from glob import glob
import os   # 파일 경로와 관련된 라이브러리

base_path = os.path.dirname(os.path.abspath(__file__))   # 이 파이썬 파일이 있는 폴더 (어느 폴더에서 실행해도 같은 곳을 가리킵니다)
img_path = os.path.join(base_path, '원본이미지')  # 원본 이미지가 저장된 경로

img_list = []
for file_path in sorted(glob(os.path.join(img_path, '*'))):   # 원본 이미지 폴더의 파일을 이름순으로 하나씩 확인
    if file_path.lower().endswith(('.jpg', '.jpeg', '.png')):   # .jpg, .jpeg, .png 파일만 (대문자 .JPG 도 포함)
        img_list.append(file_path)   # 찾은 파일의 경로를 리스트에 추가

if len(img_list) == 0:
    print('원본이미지 폴더에 사진이 없습니다. (이미 사람만분류 폴더로 옮겼는지 확인하세요)')
else:
    print(img_list)
