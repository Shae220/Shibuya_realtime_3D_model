Shibuya Live Video Person/Car Detection
渋谷ライブ映像人物・車両検出プロジェク

Project Overview / プロジェクト概要

This project is designed to detect people and cars from live Shibuya intersection videos using YOLOv8.
The workflow includes: downloading live video, detecting objects, and saving results to CSV and output video.
本プロジェクトは、渋谷交差点のライブ映像から人物と車を YOLOv8 を用いて検出することを目的としています。
ワークフローは、ライブ動画の取得、オブジェクト検出、結果の CSV 及び出力動画への保存を含みます。

Project Structure / プロジェクト構成
SHIBUYA_PROJECT/
├── shibuya_record/      # Core scripts
│   ├── yolo_detect.py
│   ├── yolo.py
│   ├── record_youtube.py
│   └── .gitignore        # Ignore videos, venv, outputs
├── README.md
├── requirements.txt      # Required Python packages

Installation / インストール

Clone this repository / リポジトリをクローン

git clone
cd SHIBUYA_PROJECT


Create and activate virtual environment / 仮想環境を作成・有効化

python -m venv .venv
# Windows PowerShell
.venv\Scripts\Activate.ps1
# Mac/Linux
source .venv/bin/activate


Install dependencies / 依存パッケージをインストール

pip install -r requirements.txt

Usage / 使い方

Download live Shibuya video / 渋谷ライブ映像の取得

python shibuya_record/record_youtube.py


Detect people and cars / 人物・車両の検出

python shibuya_record/yolo_detect.py


Results will be saved to:

CSV: shibuya_detect.csv

Video: shibuya_output.mp4

結果は以下に保存されます：

CSV：shibuya_detect.csv

動画：shibuya_output.mp4

Notes / 注意点

Videos and large models are not included in this repository. / 動画や大きなモデルファイルはリポジトリに含まれていません。

Make sure to have YOLOv8 model weights in the project folder before running detection. / 検出実行前に、YOLOv8 のモデルファイルをプロジェクトフォルダに置いてください。