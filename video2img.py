import cv2
import os
import os.path as osp

# 入力動画ファイル
video_path = r"E:/venv_Python/labelImg/data/videos/DSCF0040.AVI"
# 出力フォルダ
output_dir = r"E:/venv_Python/labelImg/data/frames"

# 出力先フォルダが無ければ作成
os.makedirs(output_dir, exist_ok=True)

# 動画のファイル名（拡張子なし）を取得
base_name = osp.splitext(osp.basename(video_path))[0]

# 動画を読み込む
cap = cv2.VideoCapture(video_path)

# 動画のフレームレート（fps）を取得
fps = cap.get(cv2.CAP_PROP_FPS)

frame_count = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
duration = frame_count / fps
print(f"動画の長さ: {duration:.2f} 秒, FPS: {fps}")

count = 0
sec = 0

while True:
    # 1秒ごとのフレーム位置を計算
    frame_id = int(sec * fps)
    cap.set(cv2.CAP_PROP_POS_FRAMES, frame_id)

    ret, frame = cap.read()
    if not ret:
        break

    # ファイル名を動画名＋3桁連番にする
    filename = osp.join(output_dir, f"{base_name}_{count:03d}.jpg")
    cv2.imwrite(filename, frame)
    print(f"保存: {filename}")

    count += 1
    sec += 1  # 1秒ずつ進める

cap.release()
print("完了しました！")